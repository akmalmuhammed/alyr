"""The family checks through the real path (Discovery 2.0, plan item 1.4): what they need is read
from PostgreSQL in the business's own connection and is nothing of another shop; the sample shows
them for appointments and food; a check-up, `/checks`, `/packs` and a finding carry them for every
role that may see them; and a read that fails leaves them not measured."""

import asyncio
import json
from dataclasses import replace

import pytest

from alyr.db import Database
from alyr.modules.discovery import connectors, engine, firstparty, packs
from alyr.modules.discovery.connectors import Listing, PlaceSnapshot, SampleConnector, Snapshot
from alyr.modules.discovery.packs import data, family_rules
from alyr.modules.discovery.packs.family_rules import FamilyFacts
from alyr.modules.discovery.site_pages import SitePages
from conftest import APP_DSN
from discovery_support import by_rule, discovery_shop, findings, run_check_up, turn_on_sample
from test_consent import owner_sql
from test_discovery_firstparty_facts import NOW, WEB, new_tenant

BASE = "/api/discovery"


def stock(tenant, *, bookings=True, orders=True):
    """A shop's own things: two services, an item, two delivery areas, with one of each that must
    not count (off, hidden, archived)."""
    def add(sql, *args):
        owner_sql(sql, tenant, *args)

    if bookings:
        for name, ar, active in (("Classic haircut", "قص شعر", True), ("Beard trim", "", True),
                                 ("Old service", "", False)):
            add("insert into services (tenant_id, name, name_ar, duration_minutes, active) "
                "values ($1, $2, $3, 30, $4)", name, ar, active)
    if orders:
        add("insert into items (tenant_id, name, price, status) values ($1, 'Karak', 500, 'live')")
        add("insert into items (tenant_id, name, price, status) values ($1, 'Old', 500, 'hidden')")
        add("insert into delivery_settings (tenant_id, delivery_enabled) values ($1, true)")
        add("insert into shop_features (tenant_id, key, enabled) "
            "values ($1, 'delivery_fees', true) on conflict (tenant_id, key) do update "
            "set enabled = true")
        for name, ar, archived in (("West Bay", "الخليج الغربي", False), ("Lusail", "لوسيل", False),
                                   ("Old area", "قديم", True)):
            add("insert into delivery_zones (tenant_id, name, name_ar, fee, archived_at) "
                "values ($1, $2, $3, 0, case when $4 then now() end)", name, ar, archived)


def read(tenant, *, scope=None) -> FamilyFacts | None:
    async def go():
        db = Database(APP_DSN)
        await db.connect()
        try:
            async with db.tenant(scope or tenant, readonly=True) as conn:
                fp = await firstparty.first_party_facts(conn, tenant, NOW, web_url=WEB)
                return (await family_rules.with_family(conn, fp)).family
        finally:
            await db.close()

    return asyncio.run(go())


# ── the shop's own records ────────────────────────────────────────────────────────────────


def test_the_family_facts_are_the_shop_s_own_and_only_what_is_on():
    tenant, slug = new_tenant()
    stock(tenant)
    got = read(tenant)
    assert got.booking_page == f"{WEB}/b/{slug}" and got.order_page == f"{WEB}/s/{slug}"
    assert set(got.services) == {("Classic haircut", "قص شعر"), ("Beard trim", "")}
    assert {n for n, _ in got.areas} == {"West Bay", "Lusail"}


def test_a_page_with_nothing_on_it_and_a_module_that_is_off_are_not_things_the_shop_has():
    empty, _ = new_tenant()
    assert read(empty) == FamilyFacts()
    off, _ = new_tenant(modules=())
    stock(off)
    assert read(off) == FamilyFacts()
    no_delivery, _ = new_tenant()
    stock(no_delivery)
    owner_sql("update delivery_settings set delivery_enabled = false where tenant_id = $1",
              no_delivery)
    assert read(no_delivery).areas is None
    feature_off, _ = new_tenant()
    stock(feature_off)
    owner_sql("update shop_features set enabled = false where tenant_id = $1 "
              "and key = 'delivery_fees'", feature_off)
    assert read(feature_off).areas is None


def test_nothing_of_another_shop_is_in_them():
    mine, _ = new_tenant()
    other, _ = new_tenant()
    stock(other)
    assert read(mine) == FamilyFacts()
    with pytest.raises(firstparty.FirstPartyError):
        read(other, scope=mine)  # another shop's connection is refused, never read


def test_a_read_that_fails_leaves_the_family_unmeasured_and_the_rest_as_it_was(monkeypatch):
    tenant, _ = new_tenant()

    async def broken(conn, fp):
        await conn.fetch("select no_such_column from services")

    monkeypatch.setattr(family_rules, "family_facts", broken)
    assert read(tenant) is None  # the first-party facts still came back


# ── the sample ────────────────────────────────────────────────────────────────────────────


@pytest.fixture
def shop(client_factory, monkeypatch):
    s = discovery_shop(client_factory, monkeypatch, roles=("owner", "admin", "agent"))
    for module in ("bookings", "orders"):
        owner_sql("insert into tenant_modules (tenant_id, module_key) values ($1, $2)",
                  s.tenant_id, module)
    owner_sql("update tenants set slug = $2 where id = $1", s.tenant_id,
              f"family-{str(s.tenant_id)[:8]}")
    stock(s.tenant_id)
    turn_on_sample(s)
    return s


def pack(shop, family, trade):
    answer = shop.owner.put(f"{BASE}/pack", json={"family": family, "trade": trade})
    assert answer.status_code == 200, answer.text


def states(shop) -> dict:
    """rule id -> the states of its places, in the branches' order, of the last check-up."""
    kept = json.loads(owner_sql(
        "select checks::text as c from discovery_runs where tenant_id = $1 and status = 'done' "
        "order by created_at desc limit 1", shop.tenant_id)[0]["c"])
    found: dict = {}
    for entry in kept:
        if entry["rule"] in family_rules.RULE_BY_ID:
            found.setdefault(entry["rule"], []).append(entry["state"])
    return found


def last_checks(shop) -> list[tuple[str, str]]:
    kept = json.loads(owner_sql(
        "select checks::text as c from discovery_runs where tenant_id = $1 and status = 'done' "
        "order by created_at desc limit 1", shop.tenant_id)[0]["c"])
    return [(e["rule"], e["state"]) for e in kept]


P, F, N = "pass", "fail", "not_measured"


def test_the_sample_shows_the_appointments_checks_and_they_are_fixed_by_the_last_stage(shop):
    """West Bay, Al Wakra, Lusail, Al Sadd, Industrial Area."""
    pack(shop, "appointments", "car_care")
    run_check_up(shop.owner)
    assert states(shop) == {"booking_link": [P, P, P, F, P], "services_shown": [P, P, P, P, F]}
    block = shop.owner.get(f"{BASE}/overview").json()["checks"]["by_pack"][1]
    assert block == {"id": "appointments", "kind": "family", "matched": 8, "measured": 10,
                     "total": 10, "not_measured": 0}
    for _ in range(3):
        run_check_up(shop.owner)
    assert {s for each in states(shop).values() for s in each} == {P}
    assert not set(by_rule(findings(shop.owner))) & set(family_rules.RULE_BY_ID)


def test_the_sample_shows_the_food_checks(shop):
    pack(shop, "food", "restaurant")
    run_check_up(shop.owner)
    # Al Sadd's site shows a menu of its own and not the order page; Al Wakra's the order page
    assert states(shop) == {"menu_link": [P, P, P, P, P], "order_link": [P, P, P, F, P]}


def test_the_food_checks_of_a_shop_with_no_page_on_alyr(shop):
    owner_sql("delete from tenant_modules where tenant_id = $1 and module_key = 'orders'",
              shop.tenant_id)
    pack(shop, "food", "cafe")
    run_check_up(shop.owner)
    assert states(shop) == {"menu_link": [P, F, P, P, P], "order_link": [N] * 5}


@pytest.mark.parametrize("family,trade,expected", [
    ("home_services", "ac_repair", {"areas_shown": [P, P, F, P, P],
                                    "callout_hours": [P, P, P, P, N]}),
    ("retail", "shop", {"catalogue_link": [P, P, P, F, P]}),
    ("stays_schools", "hotel", {"enquiry_route": [P] * 5}),
    ("online_only", "wholesale", {"enquiry_route": [P] * 5, "delivery_page": [P, F, P, P, P]}),
])
def test_the_sample_in_the_other_families(shop, family, trade, expected):
    pack(shop, family, trade)
    run_check_up(shop.owner)
    assert states(shop) == expected


def test_a_clinic_is_checked_for_its_booking_link_and_never_for_its_services_text(shop):
    pack(shop, "appointments", "clinic")
    run_check_up(shop.owner)
    assert states(shop) == {"booking_link": [P, P, P, F, P]}
    made = owner_sql("select distinct type from discovery_proposals where tenant_id = $1",
                     shop.tenant_id)
    assert made and not any("service" in m["type"] or "offer" in m["type"] for m in made)


def test_the_core_of_a_sample_business_is_what_it_was_before_the_families(
        client_factory, monkeypatch, shop):
    """The same business with no family and as car care: the core's outcomes are equal, and only
    the website part counts the family's checks."""
    owner_sql("update tenants set business_type = '' where id = $1", shop.tenant_id)
    first = run_check_up(shop.owner)
    core = {p: first["score_parts"][p] for p in ("presence", "reviews", "whatsapp")}
    # website: 5 places listed, one with no page (Al Sadd): 8 of 10
    assert first["score_parts"]["website"]["value"] == 80 and states(shop) == {}
    plain = [w for w in last_checks(shop) if w[0] not in family_rules.RULE_BY_ID]
    other = discovery_shop(client_factory, monkeypatch)
    for module in ("bookings", "orders"):
        owner_sql("insert into tenant_modules (tenant_id, module_key) values ($1, $2)",
                  other.tenant_id, module)
    owner_sql("update tenants set slug = $2 where id = $1", other.tenant_id,
              f"family-{str(other.tenant_id)[:8]}")
    stock(other.tenant_id)
    turn_on_sample(other)
    pack(other, "appointments", "car_care")
    again = run_check_up(other.owner)
    assert {p: again["score_parts"][p] for p in core} == core
    assert sorted(w for w in last_checks(other) if w[0] not in family_rules.RULE_BY_ID) == (
        sorted(plain))
    # 8 of 10, and of the family's 5 x (2 + 1) = 15, 2 + 1 missing: 20 of 25
    assert again["score_parts"]["website"]["value"] == 80


# ── what people see ───────────────────────────────────────────────────────────────────────


def test_every_role_sees_the_family_s_checks_in_its_group_and_no_other_family_s(shop):
    pack(shop, "appointments", "salon")
    run_check_up(shop.owner)
    for client in (shop.owner, shop.admin, shop.agent):
        for lang in ("en", "ar"):
            answer = client.get(f"{BASE}/checks", params={"lang": lang}).json()
            family = {r["id"]: r for r in answer["rules"] if r["pack"] == "appointments"}
            assert set(family) == {"booking_link", "services_shown"}
            assert all(r["label"] and not r["first_party"] for r in family.values())
            assert "menu_link" not in {r["id"] for r in answer["rules"]}
            for row in answer["places"]:
                for rule_id in family:
                    said = row["sentences"][rule_id]
                    assert said["sentence_en"] and said["sentence_ar"]


def test_a_difference_is_the_owner_s_step_with_the_shop_s_own_link_and_no_proposal(shop):
    pack(shop, "appointments", "salon")
    run_check_up(shop.owner)
    item = by_rule(findings(shop.owner))["booking_link"][0]
    assert item["kind"] == "owner" and item["proposals_waiting"] == 0
    slug = owner_sql("select slug from tenants where id = $1", shop.tenant_id)[0]["slug"]
    assert any(e["value"].endswith(f"/b/{slug}") for e in item["evidence"])
    # what the made-up site showed is marked as a sample (the shop's own page is its own)
    assert all("sample" in e["where"] for e in item["evidence"] if "Website" in e["where"])
    assert item["what_is_needed"].startswith("Add the link shown here to your website")
    made = owner_sql("select count(*) as n from discovery_proposals p join discovery_findings f "
                     "on f.id = p.finding_id where p.tenant_id = $1 and f.rule_id = any($2)",
                     shop.tenant_id, list(family_rules.RULE_BY_ID))
    assert made[0]["n"] == 0


def test_changing_the_family_sets_its_differences_aside(shop):
    pack(shop, "appointments", "salon")
    run_check_up(shop.owner)
    pack(shop, "stays_schools", "hotel")
    assert not set(by_rule(findings(shop.owner))) & set(family_rules.RULE_BY_ID)
    assert by_rule(findings(shop.owner, "skipped"))["booking_link"]


def asks_of(shop, rule_ids) -> list[dict]:
    return [dict(r) for r in owner_sql(
        "select p.id, p.status, p.expire_reason, p.closed_at, f.rule_id from discovery_proposals p "
        "join discovery_findings f on f.id = p.finding_id "
        "where p.tenant_id = $1 and f.rule_id = any($2)", shop.tenant_id, list(rule_ids))]


def test_a_check_up_sets_aside_the_findings_of_checks_the_pack_no_longer_runs(shop, monkeypatch):
    """The online seller case: its pack used to ask for a Google listing; a release takes that out,
    and nobody touches the pack. The next check-up sets the open findings aside, closes their open
    asks with the same reason as a changed pack, and Proof's proposal says why."""
    gone = ("listing_missing", "listing_unclaimed", "hours_missing", "category_missing",
            "photos_few")
    with monkeypatch.context() as before:
        old = [p | {"skip": ["website_location_missing"]} if p["id"] == "online_seller" else p
               for p in data.PACKS]
        before.setattr(engine, "PACKS", packs.Registry.from_data(
            old, [r.id for r in engine.ALL_RULES], [r.id for r in engine.FIRSTPARTY_RULES]))
        pack(shop, "online_only", "online_seller")
        run_check_up(shop.owner)
        assert set(gone) <= set(by_rule(findings(shop.owner)))
    waiting = [a for a in asks_of(shop, gone) if a["status"] == "proposed"]
    others = [a for a in asks_of(shop, ("hours_conflict", "phone_conflict", "name_conflict"))
              if a["status"] == "proposed"]
    assert {a["rule_id"] for a in waiting} == {"hours_missing", "category_missing"} and others
    # one the owner marked done keeps its own state
    done = by_rule(findings(shop.owner))["photos_few"][0]
    shop.owner.post(f"{BASE}/findings/{done['id']}/status", json={"status": "owner_done"})

    run = run_check_up(shop.owner)
    assert not set(by_rule(findings(shop.owner))) & set(gone)
    aside = by_rule(findings(shop.owner, "skipped"))
    assert set(aside) == set(gone) - {"photos_few"}
    assert by_rule(findings(shop.owner, "owner_done"))["photos_few"]
    closed = {a["id"]: a for a in asks_of(shop, gone)}
    for ask in waiting:
        now = closed[ask["id"]]
        assert (now["status"], now["expire_reason"]) == ("expired", "finding_skipped")
        assert now["closed_at"] is not None
        for lang, word in (("en", "The item was set aside. Nothing was applied."),
                           ("ar", "أُجّل البند. لم يُطبَّق شيء.")):
            seen = shop.owner.get(f"{BASE}/proposals/{ask['id']}", params={"lang": lang}).json()
            assert word in json.dumps(seen, ensure_ascii=False)
    step = next(s for s in run["steps"] if s["tool"] == "findings.save")
    n = sum(len(v) for v in aside.values())
    assert step["summary"].endswith(
        f"Set aside {n}: this business is not checked for them any more.")
    # the same receipt as changing the pack, and a second check-up finds nothing to set aside
    again = run_check_up(shop.owner)
    step = next(s for s in again["steps"] if s["tool"] == "findings.save")
    assert "Set aside" not in step["summary"]


def test_a_check_up_sets_nothing_aside_while_the_pack_runs_every_check(shop):
    run_check_up(shop.owner)
    before = len(findings(shop.owner))
    run = run_check_up(shop.owner)
    assert before and findings(shop.owner, "skipped") == []
    assert all("Set aside" not in s["summary"] for s in run["steps"])


def test_setting_aside_touches_one_business_only(client_factory, monkeypatch, shop):
    other = discovery_shop(client_factory, monkeypatch)
    turn_on_sample(other)
    run_check_up(other.owner)
    kept = len(findings(other.owner))
    pack(shop, "online_only", "online_seller")
    run_check_up(shop.owner)
    assert len(findings(other.owner)) == kept and findings(other.owner, "skipped") == []


def test_the_packs_answer_says_how_many_checks_each_trade_has(shop):
    core = len(engine.PACKS.select(None).rule_ids)
    for client in (shop.owner, shop.admin, shop.agent):
        items = {p["id"]: p for p in client.get(f"{BASE}/packs").json()["items"]}
        of = {t["key"]: t["checks"] for p in items.values() for t in p["trades"]}
        assert (of["bakery"], of["salon"], of["clinic"], of["shop"], of["online_seller"]) == (
            core + 2, core + 2, core + 1, core + 1, core - 4)
        assert (items["food"]["checks"], items["food"]["total_checks"]) == (2, core + 2)


def test_one_shop_s_family_findings_are_its_own(client_factory, monkeypatch, shop):
    other = discovery_shop(client_factory, monkeypatch, roles=("owner",))
    pack(shop, "appointments", "salon")
    run_check_up(shop.owner)
    item = by_rule(findings(shop.owner))["booking_link"][0]
    assert findings(other.owner, "all") == []
    answer = other.owner.post(f"{BASE}/findings/{item['id']}/status", json={"status": "skipped"})
    assert answer.status_code == 404


# ── a live read ───────────────────────────────────────────────────────────────────────────


class NoPages(SampleConnector):
    async def snapshot(self, locations, ctx):
        snapshot = await super().snapshot(locations, ctx)
        return replace(snapshot, places=[replace(p, pages=None) for p in snapshot.places])


class ALiveRead:
    """What the website connector adds for one place, without reading anything."""

    kind = "website"

    async def snapshot(self, locations, ctx):
        pages = SitePages(3, complete=True, read_at=ctx.now, text="privatesentence" * 20)
        return Snapshot("website", ctx.now, [
            PlaceSnapshot(locations[0].id, Listing(found=None), pages=pages)])

    @staticmethod
    def sentence(snapshot):
        return "Read 3 pages of 1 website."


def test_the_evidence_of_a_live_read_is_the_website_s_and_no_page_text_reaches_the_database(
        shop, monkeypatch):
    monkeypatch.setattr(connectors, "get", lambda kind: NoPages())
    monkeypatch.setattr(connectors, "extras_for", lambda kind, locations: (ALiveRead(),))
    pack(shop, "appointments", "salon")
    run_check_up(shop.owner)
    assert states(shop)["booking_link"] == [F, N, N, N, N]
    assert states(shop)["services_shown"] == [F, N, N, N, N]
    rows = owner_sql("select evidence::text as e from discovery_findings where tenant_id = $1 "
                     "and rule_id = 'booking_link'", shop.tenant_id)
    evidence = json.loads(rows[0]["e"])
    assert {e["source"] for e in evidence if e["where"] == "site_pages"} == {"website"}
    for table in owner_sql(
            "select table_name as t from information_schema.columns where table_schema = 'public' "
            "and column_name = 'tenant_id' and table_name like 'discovery%'"):
        found = owner_sql(
            f"select count(*) as n from {table['t']} x where tenant_id = $1 "
            "and x::text like '%privatesentence%'", shop.tenant_id)
        assert found[0]["n"] == 0, table["t"]
