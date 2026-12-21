"""The Gulf checks through the API and the database (Discovery 2.0, plan item 1.5): the owner's two
forms (owner and admin only, append-only, one shop's rows never another's), the back office's season
dates (ALYR staff only, audited, append-only), the checks they feed, and the ask they open and
close. Days are counted from today, so nothing depends on the day the suite runs."""

import asyncio
import json
from datetime import UTC, datetime, timedelta
from uuid import UUID
from zoneinfo import ZoneInfo

import asyncpg
import pytest

from alyr.db import Database
from alyr.modules.discovery import facts as facts_module
from alyr.modules.discovery import firstparty, gulf, gulf_actions, proposals, seasons, sweep
from conftest import APP_DSN
from discovery_support import by_rule, discovery_shop, findings, run_check_up, turn_on_sample
from test_consent import owner_sql
from test_discovery_manual import make_staff

BASE = "/api/discovery"
ADMIN = "/api/admin/discovery/seasons"
DAYS = ("sat", "sun", "mon", "tue", "wed", "thu", "fri")
WEEK = {d: ["10:00", "23:00"] for d in DAYS}
NIGHTS = {d: ["18:00", "02:00"] for d in DAYS}


def today():
    return datetime.now(ZoneInfo("Asia/Qatar")).date()


def day(offset: int) -> str:
    return (today() + timedelta(days=offset)).isoformat()


@pytest.fixture(autouse=True)
def no_dates_left():
    """`season_dates` is shared by every shop, so a date one test records must not be there for the
    next: the suite's other check-ups would see a season."""
    owner_sql("delete from season_dates")
    yield
    owner_sql("delete from season_dates")


@pytest.fixture
def shop(client_factory, monkeypatch):
    s = discovery_shop(client_factory, monkeypatch, roles=("owner", "admin", "agent"))
    turn_on_sample(s)
    return s


def food(shop) -> None:
    answer = shop.owner.put(f"{BASE}/pack", json={"family": "food", "trade": "restaurant"})
    assert answer.status_code == 200, answer.text


def places(client) -> list[dict]:
    return client.get(f"{BASE}/locations").json()["items"]


def record(client, place_id, app="talabat", hours=WEEK, looked_on=None):
    return client.post(f"{BASE}/app-hours", json={
        "location_id": str(place_id), "app": app, "looked_on": looked_on or day(0),
        "hours": hours})


def dated(season="ramadan", state="announced", first=0, on=-1, year=1448):
    """A date on record, as the back office would leave it."""
    owner_sql(
        "insert into season_dates (season, hijri_year, state, first_day, source, announced_on) "
        "values ($1, $2, $3, $4, 'A test', $5)", season, year, state,
        today() + timedelta(days=first), today() + timedelta(days=on))


def confirm(client, place_id, season="ramadan", year=1448, **more):
    return client.post(f"{BASE}/season-hours", json={
        "location_id": str(place_id), "season": season, "year": year} | more)


# ── delivery-app hours: the form ────────────────────────────────────────────────────────────


def test_the_owner_records_an_app_and_sees_it_with_the_day_they_looked(shop):
    place = places(shop.owner)[0]
    before = shop.owner.get(f"{BASE}/app-hours").json()
    assert [a["key"] for a in before["apps"]] == ["talabat", "snoonu", "keeta", "other"]
    assert before["checked"] is False and all(p["apps"] == [] for p in before["places"])
    answer = record(shop.owner, place["id"], hours=NIGHTS, looked_on=day(-3))
    assert answer.status_code == 200, answer.text
    [app] = next(p for p in answer.json()["places"] if p["id"] == place["id"])["apps"]
    assert (app["app"], app["looked_on"], app["old"]) == ("talabat", day(-3), False)
    assert app["hours"]["fri"] == ["18:00", "02:00"]
    assert app["recorded_text"].startswith("You recorded this on ")
    arabic = shop.owner.get(f"{BASE}/app-hours", params={"lang": "ar"}).json()
    shown = next(p for p in arabic["places"] if p["id"] == place["id"])["apps"][0]
    assert shown["recorded_text"].startswith("سجّلت هذا في ")
    food(shop)
    assert shop.owner.get(f"{BASE}/app-hours").json()["checked"] is True
    rows = owner_sql("select actor_name, action, channel from activity where tenant_id = $1 "
                     "and action = 'app_hours.set'", shop.tenant_id)
    assert len(rows) == 1 and rows[0]["channel"] == "portal"


def test_a_second_record_stands_and_the_first_stays_on_file(shop):
    place = places(shop.owner)[0]["id"]
    record(shop.owner, place, hours=NIGHTS, looked_on=day(-9))
    record(shop.owner, place, hours=WEEK)
    found = shop.owner.get(f"{BASE}/app-hours").json()["places"]
    [app] = next(p for p in found if p["id"] == place)["apps"]
    assert app["hours"]["fri"] == ["10:00", "23:00"]
    assert len(owner_sql("select 1 from discovery_app_hours where tenant_id = $1",
                         shop.tenant_id)) == 2
    # no longer used: a row of its own, and the app is gone from the form
    assert record(shop.owner, place, hours=None).status_code == 200
    found = shop.owner.get(f"{BASE}/app-hours").json()["places"]
    assert next(p for p in found if p["id"] == place)["apps"] == []
    refused = record(shop.owner, place, hours=None)
    assert (refused.status_code, refused.json()["code"]) == (422, "app_not_recorded")


@pytest.mark.parametrize(("change", "code"), [
    ({"app": "jahez"}, "bad_app"),
    ({"looked_on": "+1"}, "bad_looked_on"),
    ({"looked_on": "-31"}, "bad_looked_on"),
    ({"hours": {}}, "bad_week"),
    ({"hours": {d: None for d in DAYS}}, "bad_week"),
])
def test_what_is_not_a_record_is_refused_in_both_languages(shop, change, code):
    place = places(shop.owner)[0]["id"]
    if "looked_on" in change:
        change = {"looked_on": day(int(change["looked_on"]))}
    refused = record(shop.owner, place, **change)
    assert (refused.status_code, refused.json()["code"]) == (422, code), refused.text
    assert refused.json()["message_ar"]
    assert not owner_sql("select 1 from discovery_app_hours where tenant_id = $1", shop.tenant_id)


# ── who may ─────────────────────────────────────────────────────────────────────────────────


def test_only_the_owner_and_an_admin_see_and_change_either_form(shop):
    place = places(shop.owner)[0]["id"]
    assert record(shop.admin, place).status_code == 200
    for path in ("app-hours", "seasons"):
        assert shop.admin.get(f"{BASE}/{path}").status_code == 200
        refused = shop.agent.get(f"{BASE}/{path}")
        assert (refused.status_code, refused.json()["code"]) == (403, "forbidden")
    assert record(shop.agent, place).status_code == 403
    assert confirm(shop.agent, place, same=True).status_code == 403
    # a branch manager (staff linked to the place) is not an owner either
    agent_id = owner_sql("select user_id from memberships where tenant_id = $1 "
                         "and role = 'agent'", shop.tenant_id)[0]["user_id"]
    linked = shop.owner.put(f"{BASE}/locations/{place}/managers",
                            json={"user_ids": [str(agent_id)]})
    assert linked.status_code == 200, linked.text
    assert record(shop.agent, place).status_code == 403


def test_a_shop_with_discovery_off_has_neither_form(client_factory, monkeypatch):
    s = discovery_shop(client_factory, monkeypatch, module=False)
    for path in ("app-hours", "seasons"):
        got = s.owner.get(f"{BASE}/{path}")
        assert (got.status_code, got.json()["code"]) == (404, "module_off")


def test_another_shops_place_is_not_found(shop, client_factory, monkeypatch):
    theirs = owner_sql(
        "insert into discovery_locations (tenant_id, name) values ($1, 'Theirs') returning id",
        owner_sql("insert into tenants (name) values ('Other shop') returning id")[0]["id"],
    )[0]["id"]
    dated()
    assert record(shop.owner, theirs).status_code == 404
    assert confirm(shop.owner, theirs, same=True).status_code == 404
    assert str(theirs) not in shop.owner.get(f"{BASE}/app-hours").text
    assert not owner_sql("select 1 from discovery_app_hours where location_id = $1", theirs)


# ── the tables ──────────────────────────────────────────────────────────────────────────────


TABLES = {
    "discovery_app_hours": (
        "insert into discovery_app_hours (tenant_id, location_id, app, hours, looked_on, "
        "recorded_name) values ($1, $2, 'talabat', '{}', current_date, 'Someone')"),
    "discovery_season_hours": (
        "insert into discovery_season_hours (tenant_id, location_id, season, year, first_day, "
        "asked_at_stage, confirmed_name) "
        "values ($1, $2, 'ramadan', 1448, current_date, 'announced', 'Someone')"),
}


async def _with(scope, sql, *args):
    db = Database(APP_DSN)
    await db.connect()
    try:
        ctx = db.tenant(scope) if scope else db.unscoped()
        async with ctx as conn:
            return await conn.fetch(sql, *args)
    finally:
        await db.close()


def as_app(scope, sql, *args):
    return asyncio.run(_with(scope, sql, *args))


@pytest.fixture
def two():
    out = []
    for name in ("A", "B"):
        tenant = owner_sql("insert into tenants (name) values ($1) returning id", name)[0]["id"]
        place = owner_sql("insert into discovery_locations (tenant_id, name) values ($1, 'P') "
                          "returning id", tenant)[0]["id"]
        for sql in TABLES.values():
            owner_sql(sql, tenant, place)
        out.append((tenant, place))
    return out


@pytest.mark.parametrize("table", TABLES)
def test_a_shop_reads_only_its_own_rows_and_writes_only_for_itself(two, table):
    (a, place_a), (b, place_b) = two
    assert {r["tenant_id"] for r in as_app(a, f"select tenant_id from {table}")} == {a}
    assert as_app(None, f"select 1 from {table}") == []
    with pytest.raises(asyncpg.InsufficientPrivilegeError):
        as_app(a, TABLES[table], b, place_b)
    assert as_app(a, TABLES[table] + " returning id", a, place_a)


@pytest.mark.parametrize("table", TABLES)
def test_the_application_can_never_change_or_remove_a_row(two, table):
    (a, _), _ = two
    for sql in (f"update {table} set location_id = location_id", f"delete from {table}"):
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            as_app(a, sql)
    assert len(owner_sql(f"select 1 from {table} where tenant_id = $1", a)) == 1


def test_a_place_that_is_removed_takes_its_rows_with_it(two):
    (a, place), _ = two
    as_app(a, "delete from discovery_locations where id = $1", place)
    for table in TABLES:
        assert not owner_sql(f"select 1 from {table} where tenant_id = $1", a)


def test_season_dates_are_read_by_all_and_written_by_no_shop(two):
    (a, _), _ = two
    dated()
    assert len(as_app(a, "select 1 from season_dates")) == 1
    add = ("insert into season_dates (season, hijri_year, state, first_day, source, announced_on) "
           "values ('ramadan', 1448, 'expected', current_date + 30, 'x', current_date)")
    for scope in (a, None):
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            as_app(scope, add)
        for sql in ("update season_dates set source = 'x'", "delete from season_dates"):
            with pytest.raises(asyncpg.InsufficientPrivilegeError):
                as_app(scope, sql)
    columns = {r["column_name"] for r in owner_sql(
        "select column_name from information_schema.columns where table_name = 'season_dates'")}
    assert not columns & {"tenant_id", "recorded_by", "email", "name"}


# ── the back office ─────────────────────────────────────────────────────────────────────────


def body(**more) -> dict:
    return {"season": "ramadan", "hijri_year": 1448, "state": "expected", "first_day": day(40),
            "source": "A published calendar", "announced_on": day(-2)} | more


def test_staff_record_a_date_with_its_source_and_it_is_audited(shop, client_factory):
    staff = make_staff(client_factory)
    assert staff.get(ADMIN).json() == {"current": [], "history": []}
    answer = staff.post(ADMIN, json=body())
    assert answer.status_code == 200, answer.text
    assert answer.json()["current"] == [{
        "season": "ramadan", "hijri_year": 1448, "state": "expected", "first_day": day(40)}]
    announced = staff.post(ADMIN, json=body(state="announced", first_day=day(1),
                                            announced_on=day(0), source="Official statement"))
    assert announced.json()["current"][0]["state"] == "announced"
    assert [h["state"] for h in announced.json()["history"]] == ["announced", "expected"]
    taken_back = staff.post(ADMIN, json=body(state="withdrawn", first_day=None))
    assert taken_back.json()["current"] == []
    audits = owner_sql("select staff_name, detail from platform_audit "
                       "where action = 'discovery.season_date' order by id desc limit 3")
    assert len(audits) == 3 and {a["staff_name"] for a in audits} == {"Fatima Staff"}
    detail = audits[1]["detail"]
    detail = json.loads(detail) if isinstance(detail, str) else detail
    assert detail["source"] == "Official statement" and detail["announced_on"] == day(0)


@pytest.mark.parametrize("change", [
    {"season": "national_day"}, {"state": "maybe"}, {"hijri_year": 2027}, {"source": "  "},
    {"first_day": None}, {"extra": 1}, {"announced_on": "soon"},
])
def test_what_staff_cannot_record_is_refused_and_nothing_is_kept(shop, client_factory, change):
    staff = make_staff(client_factory)
    assert staff.post(ADMIN, json=body(**change)).status_code == 422
    assert not owner_sql("select 1 from season_dates")


def test_a_shops_owner_cannot_reach_the_calendar(shop):
    for client in (shop.owner, shop.admin, shop.agent):
        assert client.get(ADMIN).status_code in (401, 403)
        assert client.post(ADMIN, json=body()).status_code in (401, 403)
    assert not owner_sql("select 1 from season_dates")


# ── the seasons form ────────────────────────────────────────────────────────────────────────


def test_an_expected_date_is_shown_as_expected_in_both_languages(shop):
    dated(state="expected", first=20, on=-5)
    [season] = shop.owner.get(f"{BASE}/seasons").json()["seasons"]
    assert season["state"] == "expected" and "expected to start around" in season["text"]
    [season] = shop.owner.get(f"{BASE}/seasons", params={"lang": "ar"}).json()["seasons"]
    assert "يُتوقع" in season["text"] and season["asked"] is True


def test_nothing_recorded_means_nothing_to_answer(shop):
    assert shop.owner.get(f"{BASE}/seasons").json()["seasons"] == []
    refused = confirm(shop.owner, places(shop.owner)[0]["id"], same=True)
    assert (refused.status_code, refused.json()["code"]) == (409, "season_not_open")


def test_a_season_too_far_away_cannot_be_answered(shop):
    dated(state="expected", first=60, on=-5)
    assert shop.owner.get(f"{BASE}/seasons").json()["seasons"] == []
    assert confirm(shop.owner, places(shop.owner)[0]["id"], same=True).status_code == 409


def test_the_owner_confirms_the_hours_of_ramadan_and_they_are_kept(shop):
    dated(first=1, on=0)
    place = places(shop.owner)[0]["id"]
    answer = confirm(shop.owner, place, hours=NIGHTS)
    assert answer.status_code == 200, answer.text
    [season] = answer.json()["seasons"]
    kept = season["confirmed"][place]
    assert kept["hours"]["fri"] == ["18:00", "02:00"] and kept["same"] is False
    assert kept["stage"] == "announced" and season["asked"] is (len(places(shop.owner)) > 1)
    changed = confirm(shop.owner, place, same=True)
    assert changed.json()["seasons"][0]["confirmed"][place]["same"] is True
    assert len(owner_sql("select 1 from discovery_season_hours where tenant_id = $1",
                         shop.tenant_id)) == 2


@pytest.mark.parametrize("more", [
    {}, {"same": True, "hours": WEEK}, {"hours": {}}, {"hours": WEEK, "last_day": "+3"}])
def test_an_answer_is_one_whole_week_or_the_same_hours(shop, more):
    dated(first=1, on=0)
    if "last_day" in more:
        more = {**more, "last_day": day(3)}  # Ramadan's last day is announced, never typed
    refused = confirm(shop.owner, places(shop.owner)[0]["id"], **more)
    assert refused.status_code == 422, refused.text
    assert refused.json()["code"] in ("bad_week", "bad_last_day")


def test_an_eid_needs_the_owners_last_day(shop):
    dated("eid_al_fitr", first=1, on=0)
    place = places(shop.owner)[0]["id"]
    for last in (None, day(0), day(15)):
        refused = confirm(shop.owner, place, "eid_al_fitr", hours=WEEK, last_day=last)
        assert (refused.status_code, refused.json()["code"]) == (422, "bad_last_day"), last
    # its own days, and only those: tomorrow to the fourth day from now
    whole = confirm(shop.owner, place, "eid_al_fitr", hours=WEEK, last_day=day(4))
    assert (whole.status_code, whole.json()["code"]) == (422, "bad_days")
    mine = {DAYS[((today() + timedelta(days=n)).weekday() + 2) % 7]: None for n in range(1, 5)}
    got = confirm(shop.owner, place, "eid_al_fitr", hours=mine, last_day=day(4))
    assert got.status_code == 200, got.text  # closed all Eid is an answer
    [season] = got.json()["seasons"]
    assert season["whole_week"] is False and season["confirmed"][place]["hours"] == mine
    assert confirm(shop.owner, place, "eid_al_fitr", same=True).status_code == 200


def test_national_day_is_written_as_its_one_day(shop, monkeypatch):
    day_of = today() + timedelta(days=5)
    monkeypatch.setattr(firstparty, "SEASONS", (
        firstparty.Season("national_day", day_of, 21, fixed=True, year=day_of.year),))
    place = places(shop.owner)[0]["id"]
    weekday = DAYS[(day_of.weekday() + 2) % 7]
    refused = confirm(shop.owner, place, "national_day", day_of.year, hours=WEEK)
    assert (refused.status_code, refused.json()["code"]) == (422, "bad_days")
    got = confirm(shop.owner, place, "national_day", day_of.year,
                  hours={weekday: ["16:00", "23:00"]})
    assert got.status_code == 200, got.text
    [season] = got.json()["seasons"]
    assert (season["needs_last_day"], season["whole_week"]) == (False, False)
    assert season["confirmed"][place]["hours"] == {weekday: ["16:00", "23:00"]}
    assert ";" not in season["confirmed"][place]["hours_text"]


# ── the ask ─────────────────────────────────────────────────────────────────────────────────


def ask(shop) -> list[dict]:
    return [dict(r) for r in owner_sql(
        "select status, evidence from discovery_findings where tenant_id = $1 "
        "and rule_id = 'season_due'", shop.tenant_id)]


def sweep_now(shop):
    client = shop.owner
    return client.portal.call(
        lambda: sweep.sweep_shop(client.app.state.db, shop.tenant_id, None, datetime.now(UTC)))


def test_an_announcement_is_asked_about_by_the_next_sweep_and_an_answer_closes_it(shop):
    sweep_now(shop)
    assert ask(shop) == []  # nothing before a first check-up
    run_check_up(shop.owner)
    assert ask(shop) == []
    dated(state="expected", first=20, on=-5)
    sweep_now(shop)
    sweep_now(shop)
    assert [a["status"] for a in ask(shop)] == ["open"]
    asks = shop.owner.get(f"{BASE}/asks").json()
    # It takes its place in the queue of three (this shop had three open already: it is next).
    assert [i["kind"] for i in asks["open_asks"] + asks["also_noticed"]].count("season") == 1
    assert len(asks["open_asks"]) <= 3
    for place in places(shop.owner):
        assert ask(shop)[0]["status"] == "open"
        confirm(shop.owner, place["id"], same=True)
    # the same finding, done by the owner, like "My hours are set"
    assert ask(shop)[0]["status"] == "owner_done"
    run_check_up(shop.owner)
    assert len(ask(shop)) == 1 and ask(shop)[0]["status"] in ("owner_done", "verified")
    # announced: the answer stands for the season; another season is another question
    dated(first=1, on=0)
    sweep_now(shop)
    assert ask(shop)[0]["status"] != "open"
    dated("eid_al_fitr", first=3, on=0)
    sweep_now(shop)
    assert ask(shop)[0]["status"] == "open"
    # it is a question, not a change: no proposal came of any of it
    assert not owner_sql("select 1 from discovery_proposals p join discovery_findings f "
                         "on f.id = p.finding_id where p.tenant_id = $1 "
                         "and f.rule_id = any(array['season_due', 'app_hours', 'season_hours'])",
                         shop.tenant_id)


def test_an_ask_set_aside_stays_aside_until_it_asks_something_new(shop):
    run_check_up(shop.owner)
    dated(state="expected", first=20, on=-5)
    sweep_now(shop)
    [item] = [f for f in findings(shop.owner) if f["rule_id"] == "season_due"]
    shop.owner.post(f"{BASE}/findings/{item['id']}/status", json={"status": "skipped"})
    sweep_now(shop)
    assert ask(shop)[0]["status"] == "skipped"
    dated(first=1, on=0)
    sweep_now(shop)
    assert ask(shop)[0]["status"] == "open"


def test_my_hours_are_set_stands_for_the_season_and_hours_can_still_be_kept(shop):
    run_check_up(shop.owner)
    dated(state="expected", first=20, on=-5)
    sweep_now(shop)
    assert shop.owner.get(f"{BASE}/seasons").json()["seasons"][0]["asked"] is True
    [item] = [f for f in findings(shop.owner) if f["rule_id"] == "season_due"]
    shop.owner.post(f"{BASE}/findings/{item['id']}/status", json={"status": "owner_done"})
    [season] = shop.owner.get(f"{BASE}/seasons").json()["seasons"]
    assert season["asked"] is False and season["open"] is True
    place = places(shop.owner)[0]["id"]
    assert confirm(shop.owner, place, hours=NIGHTS).status_code == 200
    assert ask(shop)[0]["status"] == "owner_done"
    dated("eid_al_fitr", first=2, on=0)
    sweep_now(shop)
    assert ask(shop)[0]["status"] == "open"


def test_a_check_up_opens_an_ask_set_aside_for_another_season(shop):
    dated(state="expected", first=20, on=-5)
    run_check_up(shop.owner)
    [item] = [f for f in findings(shop.owner) if f["rule_id"] == "season_due"]
    shop.owner.post(f"{BASE}/findings/{item['id']}/status", json={"status": "skipped"})
    run_check_up(shop.owner)
    assert ask(shop)[0]["status"] == "skipped"
    dated("eid_al_fitr", first=2, on=0)
    run_check_up(shop.owner)
    assert ask(shop)[0]["status"] == "open"


def test_a_check_up_and_the_sweep_agree_on_one_finding(shop):
    dated(first=1, on=0)
    run_check_up(shop.owner)
    assert [a["status"] for a in ask(shop)] == ["open"]
    sweep_now(shop)
    run_check_up(shop.owner)
    assert len(ask(shop)) == 1


# ── the check-up ────────────────────────────────────────────────────────────────────────────


def test_a_food_business_is_checked_on_its_delivery_apps_and_others_are_not(shop):
    place = places(shop.owner)[0]["id"]
    run_check_up(shop.owner)
    columns = {r["id"] for r in shop.owner.get(f"{BASE}/checks").json()["rules"]}
    assert "app_hours" not in columns and "season_hours" in columns
    food(shop)
    record(shop.owner, place, hours=NIGHTS)
    run_check_up(shop.owner)
    answer = shop.owner.get(f"{BASE}/checks").json()
    assert "app_hours" in {r["id"] for r in answer["rules"]}
    row = next(p for p in answer["places"] if p["id"] == place)
    assert row["checks"]["app_hours"] == "fail"
    said = row["sentences"]["app_hours"]
    assert "Talabat shows Sat to Fri 18:00 to 02:00 (you recorded this on" in said["sentence_en"]
    [finding] = by_rule(findings(shop.owner))["app_hours"]
    assert finding["kind"] == "owner" and not finding.get("can_propose")
    seen = next(e for e in finding["evidence"] if e["where"] == "What you recorded")
    assert seen["seen_at"].startswith(day(0)) and seen["day_only"] is True
    other = next(p for p in answer["places"] if p["id"] != place)
    assert "Not measured: none recorded for this place." in (
        other["sentences"]["app_hours"]["sentence_en"])
    # nothing was proposed for it, on any door
    assert not owner_sql("select 1 from discovery_proposals where finding_id = $1",
                         UUID(finding["id"]))


def test_an_old_record_says_so_on_the_checks_screen(shop):
    food(shop)
    place = places(shop.owner)[0]["id"]
    owner_sql(
        "insert into discovery_app_hours (tenant_id, location_id, app, hours, looked_on, "
        "recorded_name) values ($1, $2, 'keeta', $3::jsonb, $4, 'Owner')",
        shop.tenant_id, UUID(place), json.dumps(WEEK), today() - timedelta(days=31))
    run_check_up(shop.owner)
    row = next(p for p in shop.owner.get(f"{BASE}/checks").json()["places"] if p["id"] == place)
    assert row["checks"]["app_hours"] == "not_measured"
    assert row["sentences"]["app_hours"]["sentence_en"].endswith(
        "Not measured: recorded over 30 days ago.")
    shown = shop.owner.get(f"{BASE}/app-hours").json()["places"]
    assert next(p for p in shown if p["id"] == place)["apps"][0]["old"] is True


# ── the hours a proposal may use ────────────────────────────────────────────────────────────


def load(tenant, **more):
    async def go():
        db = Database(APP_DSN)
        await db.connect()
        try:
            async with db.tenant(tenant) as conn:
                return await facts_module.load(conn, **more)
        finally:
            await db.close()

    return asyncio.run(go())


def test_in_ramadan_a_proposal_reads_the_ramadan_hours_and_the_screens_the_usual_ones(shop):
    place = places(shop.owner)[0]["id"]
    shop.owner.put(f"{BASE}/facts", json={"location_id": place, "key": "hours", "value": WEEK})
    key = (UUID(place), "hours")
    dated(first=0, on=-1)
    confirm(shop.owner, place, hours=NIGHTS)
    assert load(shop.tenant_id)[key].value == NIGHTS
    assert load(shop.tenant_id, as_typed=True)[key].value == WEEK
    typed = shop.owner.get(f"{BASE}/facts", params={"location_id": place}).json()["items"]
    assert next(f for f in typed if f["key"] == "hours")["value"] == WEEK
    # the hours stay the same: nothing changes
    confirm(shop.owner, place, same=True)
    assert load(shop.tenant_id)[key].value == WEEK


def test_on_a_day_nobody_can_tell_no_hours_are_proposed(shop):
    place = places(shop.owner)[0]["id"]
    shop.owner.put(f"{BASE}/facts", json={"location_id": place, "key": "hours", "value": WEEK})
    dated(state="expected", first=0, on=-30)  # expected today, and not announced
    confirm(shop.owner, place, hours=NIGHTS)
    assert (UUID(place), "hours") not in load(shop.tenant_id)


def test_the_code_and_the_database_agree_on_the_lists():
    checks = {r["def"] for r in owner_sql(
        "select pg_get_constraintdef(oid) as def from pg_constraint "
        "where conrelid in ('discovery_app_hours'::regclass, 'discovery_season_hours'::regclass)")}
    text = " ".join(checks)
    for key in (*gulf.APPS, *seasons.KEYS):
        assert f"'{key}'" in text, key
    assert proposals.SEASONAL_RULES == ("season_due",)
    assert firstparty.Season is seasons.Season and gulf_actions.GULF_IDS == {
        "app_hours", "season_hours"}
