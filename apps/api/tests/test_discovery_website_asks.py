"""Discovery 2.0, the new screens by default (agent P5): asks from before v0.3.29 that propose a
change to the owner's own website are closed, and no door approves, changes or applies one. ALYR
writes nothing to a website (DECISIONS #8): the difference is the owner's step, with the exact text.

Real PostgreSQL, HTTP in and out, the jobs run in the API's own process. Every business, person and
number here is made up.
"""

from uuid import UUID

import pytest

from alyr.modules.discovery import apply, sweep
from alyr.modules.discovery import proposal_words as pw
from alyr.modules.discovery import proposals as engine_proposals
from discovery_proposals_support import (
    BASE,
    OWNER_PHONE,
    asks_shop,
    contact_of,
    find,
    get,
    prepared_shop,
    proposals,
    tap,
)
from discovery_support import findings, run_check_up
from test_consent import owner_sql

AFTER = {"phone": "+97455550112"}


@pytest.fixture
def shop(client_factory, monkeypatch):
    return prepared_shop(client_factory, monkeypatch)


def old_ask(shop, *, opened: bool = True, status: str = "proposed"):
    """A website ask as a check-up before v0.3.29 left it, on a finding with a step."""
    finding = next(f for f in findings(shop.owner) if f["website_steps"] and f["location"])
    place = UUID(finding["location"]["id"])
    digest = engine_proposals.change_hash("set_phone", "website", place, "", "phone", AFTER)
    more = ", decided_at, decided_channel, decided_name" if status != "proposed" else ""
    values = ", now(), 'portal', 'Huda'" if status != "proposed" else ""
    rows = owner_sql(
        "insert into discovery_proposals (tenant_id, finding_id, location_id, type, target, "
        "connector_kind, change, change_hash, severity, expires_at, opened_at, status"
        f"{more}) values ($1, $2, $3, 'set_phone', 'website', 'sample', jsonb_build_object("
        "'field', 'phone', 'before', jsonb_build_object('phone', '+97455550129'), "
        "'after', jsonb_build_object('phone', '+97455550112')), $4, 'high', "
        f"now() + interval '9 days', {'now()' if opened else 'null'}, $5{values}) returning id",
        shop.tenant_id, UUID(finding["id"]), place, digest, status,
    )
    return finding, str(rows[0]["id"]), digest


def sweep_now(shop):
    client = shop.owner
    return client.portal.call(lambda: sweep.sweep_shop(client.app.state.db, shop.tenant_id))


def asked(shop) -> set[str]:
    """Every proposal the loop shows: the open asks and those that wait their turn."""
    block = shop.owner.get(f"{BASE}/asks")
    assert block.status_code == 200, block.text
    body = block.json()
    return {i["proposal"]["id"] for i in body["open_asks"] + body["also_noticed"]
            if i["kind"] == "proposal"}


@pytest.mark.parametrize("opened", [True, False], ids=["open", "waiting"])
@pytest.mark.parametrize("by", ["sweep", "check"])
def test_an_old_website_ask_is_closed_as_the_owners_step(shop, opened, by):
    finding, proposal_id, _ = old_ask(shop, opened=opened)
    if by == "sweep":
        sweep_now(shop)
    else:
        run_check_up(shop.owner)
    closed = get(shop.owner, proposal_id)
    assert (closed["status"], closed["expire_reason"]) == ("expired", "owner_step")
    assert closed["closed_at"] is not None
    assert closed["history"][-1]["text"] == pw.HISTORY["proposal.expire.owner_step"][0]
    ar = get(shop.owner, proposal_id, "ar")
    assert ar["history"][-1]["text"] == pw.HISTORY["proposal.expire.owner_step"][1]
    if by == "sweep":
        # the difference is still there, as the owner's own step: nothing is lost
        still = [f for f in findings(shop.owner) if f["id"] == finding["id"]]
        assert still and still[0]["website_steps"]
    # and no later check-up asks it again
    run_check_up(shop.owner)
    assert not [p for p in proposals(shop.owner, "live") if p["target"] == "website"]


def test_the_sweep_closes_a_website_ask_once_and_leaves_every_other_ask(shop):
    _, proposal_id, _ = old_ask(shop)
    listing = {p["id"] for p in proposals(shop.owner, "live") if p["target"] == "listing"}
    assert listing
    sweep_now(shop)
    closed_at = get(shop.owner, proposal_id)["closed_at"]
    sweep_now(shop)
    assert get(shop.owner, proposal_id)["closed_at"] == closed_at
    assert listing <= {p["id"] for p in proposals(shop.owner, "live")}


def test_before_the_sweep_it_is_not_an_ask_anywhere(shop):
    before = shop.owner.get(f"{BASE}/overview").json()["proposals"]["waiting"]
    had = {f["id"]: f["proposals_waiting"] for f in findings(shop.owner)}
    finding, proposal_id, _ = old_ask(shop)
    waiting_before = had[finding["id"]]
    assert proposal_id not in asked(shop)
    seen = get(shop.owner, proposal_id)
    assert seen["can"] == {"approve": False, "decline": True, "undo": False}
    assert seen["edit"] is None
    assert shop.owner.get(f"{BASE}/overview").json()["proposals"]["waiting"] == before
    assert shop.owner.get(f"{BASE}/proposals").json()["waiting"] == before
    # one entry only: the owner's step, not an ask too (live: "See the ask" and a step)
    again = next(f for f in findings(shop.owner) if f["id"] == finding["id"])
    assert again["proposals_waiting"] == waiting_before and again["website_steps"]


@pytest.mark.parametrize("path, more", [
    ("approve", {}), ("change", {"after": {"phone": "+97455550150"}}),
    ("change", {"after": AFTER}),
])
def test_approve_and_change_it_refuse_a_website_ask_that_is_still_open(shop, path, more):
    _, proposal_id, digest = old_ask(shop)
    answer = shop.owner.post(f"{BASE}/proposals/{proposal_id}/{path}",
                             json={"change_hash": digest, **more})
    assert answer.status_code == 409, answer.text
    assert answer.json()["code"] == "owner_step"
    assert "website" in answer.json()["detail"] and "موقعك" in answer.json()["message_ar"]
    assert get(shop.owner, proposal_id)["status"] == "proposed"
    # "Not now" still closes it
    said = shop.owner.post(f"{BASE}/proposals/{proposal_id}/decline", json={"reason": "not_now"})
    assert said.status_code == 200 and said.json()["status"] == "declined"


def test_a_failed_website_change_cannot_be_tried_again(shop):
    _, proposal_id, digest = old_ask(shop, status="approved")
    owner_sql("update discovery_proposals set status = 'failed', failure_code = 'refused' "
              "where id = $1", UUID(proposal_id))
    assert get(shop.owner, proposal_id)["can"]["approve"] is False
    answer = shop.owner.post(f"{BASE}/proposals/{proposal_id}/approve",
                             json={"change_hash": digest})
    assert (answer.status_code, answer.json()["code"]) == (409, "owner_step")


def test_the_apply_job_refuses_a_website_change_that_was_approved_before(shop):
    _, proposal_id, _ = old_ask(shop, status="approved")
    client = shop.owner

    def no_connector(kind):  # nothing is read and nothing is written
        raise AssertionError("the apply job asked for a connector")

    result = client.portal.call(lambda: apply.apply_one(
        client.app.state.db, shop.tenant_id, UUID(proposal_id), None, no_connector))
    assert result == "failed"
    done = get(shop.owner, proposal_id)
    assert done["status"] == "failed" and done["failure"]["code"] == "owner_step"
    assert "Nothing was changed." in done["failure"]["message"]
    assert done["can"]["approve"] is False
    assert owner_sql("select count(*) as n from discovery_sample_state where tenant_id = $1",
                     shop.tenant_id)[0]["n"] == 0


def test_no_builder_makes_a_website_proposal_even_with_a_source_that_could_write_one(
    client_factory, monkeypatch
):
    from alyr.modules.discovery.connectors import sample

    monkeypatch.setattr(sample.SampleConnector, "writes",
                        sample.WRITES | {("website", "hours"), ("website", "phone")})
    shop = prepared_shop(client_factory, monkeypatch)
    made = proposals(shop.owner, "all")
    assert made and all(p["target"] == "listing" for p in made)


def test_another_shop_never_sees_or_closes_it(shop, client_factory, monkeypatch):
    _, proposal_id, digest = old_ask(shop)
    other = prepared_shop(client_factory, monkeypatch)
    assert other.owner.get(f"{BASE}/proposals/{proposal_id}").status_code == 404
    assert other.owner.post(f"{BASE}/proposals/{proposal_id}/approve",
                            json={"change_hash": digest}).status_code == 404
    sweep_now(other)
    assert owner_sql("select status from discovery_proposals where id = $1",
                     UUID(proposal_id))[0]["status"] == "proposed"


def test_an_ordinary_listing_ask_is_still_approved(shop):
    p = find(shop.owner, "hours_missing", "Al Sadd")
    answer = shop.owner.post(f"{BASE}/proposals/{p['id']}/approve",
                             json={"change_hash": p["change_hash"]})
    assert answer.status_code == 200, answer.text


@pytest.mark.parametrize("which", ["approve", "change", "details"])
@pytest.mark.parametrize("lang", ["en", "ar"])
def test_a_tap_on_an_old_website_ask_in_whatsapp_says_it_is_the_owners_step(
    client_factory, monkeypatch, which, lang
):
    shop = asks_shop(client_factory, monkeypatch, lang=lang, roles=("owner",))
    _, proposal_id, digest = old_ask(shop)
    contact = contact_of(shop, OWNER_PHONE)
    ask = owner_sql(
        "insert into discovery_asks (tenant_id, proposal_id, contact_id, user_id, change_hash, "
        "lang, sent_as) values ($1, $2, $3, $4, $5, $6, 'buttons') returning id",
        shop.tenant_id, UUID(proposal_id), contact["id"], contact["user_id"], digest, lang,
    )[0]["id"]
    said = tap(shop, OWNER_PHONE, ask, which)[-1]["body"]
    assert pw.REPLY["owner_step"][lang == "ar"] in said
    assert get(shop.owner, proposal_id)["status"] == "proposed"


# ── the three open asks are filled whenever a place is free ─────────────────────────────


def queue(shop) -> tuple[int, int]:
    block = shop.owner.get(f"{BASE}/asks").json()
    return len(block["open_asks"]), len(block["also_noticed"])


def test_a_check_up_that_closes_asks_opens_the_next_at_once(shop):
    """Live and in the review of #374: after the second check-up one ask was open and one "waits its
    turn" with two places free, because the next one was only opened when the check-up had made a
    new one."""
    opened, waiting = queue(shop)
    assert opened == 3 and waiting > 0
    for _ in range(3):  # the sample's later stages close several of them
        run_check_up(shop.owner)
        opened, waiting = queue(shop)
        assert opened == 3 or waiting == 0, (opened, waiting)


def test_a_check_up_with_nothing_new_and_nothing_closed_still_fills_a_free_place(shop):
    owner_sql("update discovery_proposals set opened_at = null where tenant_id = $1 "
              "and status = 'proposed' and opened_at is not null", shop.tenant_id)
    run_check_up(shop.owner)
    opened, waiting = queue(shop)
    assert opened == 3 or waiting == 0


# ── "My hours are set" ──────────────────────────────────────────────────────────────────


def season_shop(client_factory, monkeypatch):
    from datetime import UTC, datetime, timedelta

    from alyr.modules.discovery import firstparty

    shop = prepared_shop(client_factory, monkeypatch)
    day = datetime.now(UTC).date() + timedelta(days=10)
    monkeypatch.setattr(firstparty, "SEASONS",
                        (firstparty.Season("national_day", day, 21, fixed=True),))
    run_check_up(shop.owner)
    found = [f for f in findings(shop.owner) if f["rule_id"] == "season_due"]
    assert len(found) == 1
    return shop, found[0], day


def status_of(shop, finding) -> str:
    return shop.owner.get(f"{BASE}/findings/{finding['id']}").json()["status"]


def test_hours_said_to_be_set_for_a_season_are_not_asked_again(client_factory, monkeypatch):
    from alyr.modules.discovery import firstparty

    shop, season, day = season_shop(client_factory, monkeypatch)
    done = shop.owner.post(f"{BASE}/findings/{season['id']}/status",
                           json={"status": "owner_done"})
    assert done.status_code == 200, done.text
    run_check_up(shop.owner)
    assert status_of(shop, season) == "owner_done"
    block = shop.owner.get(f"{BASE}/asks").json()
    assert not [i for i in block["open_asks"] + block["also_noticed"] if i["kind"] == "season"]
    # another season is another question
    monkeypatch.setattr(firstparty, "SEASONS", (
        firstparty.Season("national_day", day, 21, fixed=True),
        firstparty.Season("ramadan", day, 28)))
    run_check_up(shop.owner)
    assert status_of(shop, season) == "open"


def test_a_season_said_to_be_set_frees_its_place_at_once(client_factory, monkeypatch):
    shop, season, _ = season_shop(client_factory, monkeypatch)
    shop.owner.post(f"{BASE}/findings/{season['id']}/status", json={"status": "owner_done"})
    opened, waiting = queue(shop)
    assert opened == 3 or waiting == 0
