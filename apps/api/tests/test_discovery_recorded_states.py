"""Discovery 2.0, the new screens by default (agent P5): what a real business's screens rest on. A
source ALYR staff recorded asks nothing, proposes nothing, refuses the owner's check-up and promises
no next one; a business with nothing connected is told who sets it up.

Real PostgreSQL, HTTP in and out. Every business, person and number here is made up.
"""

import re

import pytest

from test_consent import owner_sql
from test_discovery_manual import business, make_staff, record, run, start

BASE = "/api/discovery"


@pytest.fixture
def biz(client_factory, monkeypatch):
    return business(client_factory, monkeypatch, roles=("owner", "agent"))


@pytest.fixture
def recorded(client_factory, biz):
    staff = make_staff(client_factory)
    place = start(staff, biz)
    record(staff, biz, place)
    run(staff, biz)
    return biz


def test_a_recorded_business_is_asked_nothing_and_has_no_proposals(recorded):
    overview = recorded.owner.get(f"{BASE}/overview").json()
    assert overview["source"]["kind"] == "manual" and overview["source"]["observed_on"]
    assert overview["asks"]["open_asks"] == [] and overview["asks"]["also_noticed"] == []
    assert overview["proposals"]["waiting"] == 0
    assert recorded.owner.get(f"{BASE}/proposals", params={"status": "all"}).json()["items"] == []
    items = recorded.owner.get(f"{BASE}/findings").json()["items"]
    assert items and all(f["kind"] == "owner" for f in items if f["rule_id"] != "process")
    wheres = [e["where"] for f in items for e in f["evidence"]]
    assert any(re.search(r"recorded by ALYR on \d{1,2} \w{3} \d{4}", w) for w in wheres), wheres


def test_the_owner_cannot_start_a_recorded_check_up(recorded):
    answer = recorded.owner.post(f"{BASE}/runs")
    assert (answer.status_code, answer.json()["code"]) == (409, "manual_staff_runs")


def test_a_recorded_business_is_never_promised_a_next_check(recorded):
    owner_sql("insert into discovery_settings (tenant_id, weekly_run) values ($1, true) "
              "on conflict (tenant_id) do update set weekly_run = true", recorded.id)
    overview = recorded.owner.get(f"{BASE}/overview").json()
    assert overview["asks"]["next_check_at"] is None
    # the same switch on a source that checks itself does promise one
    owner_sql("update discovery_connections set status = 'off' where tenant_id = $1", recorded.id)
    assert recorded.owner.get(f"{BASE}/overview").json()["asks"]["next_check_at"] is None


def test_nothing_connected_says_who_sets_it_up(biz):
    answer = biz.owner.post(f"{BASE}/runs")
    assert (answer.status_code, answer.json()["code"]) == (409, "no_connection")
    assert "ALYR sets it up with you" in answer.json()["detail"]
    assert "ALYR" in answer.json()["message_ar"]
    overview = biz.owner.get(f"{BASE}/overview").json()
    assert (overview["has_connection"], overview["demo"], overview["has_run"]) == (
        False, False, False)
    refused = biz.owner.put(f"{BASE}/connection", json={"kind": "sample", "on": True})
    assert (refused.status_code, refused.json()["code"]) == (409, "sample_not_allowed")


def test_alyrs_own_records_never_carry_the_looks_date():
    from alyr.modules.discovery import words

    item = {"label": "fp_season", "value": "x", "where": "alyr_calendar", "source": "manual",
            "seen_at": "2026-11-27T12:00:00+00:00"}
    for lang, said in (("en", "ALYR's calendar of dates"), ("ar", "تقويم التواريخ لدى ALYR")):
        own = words.evidence_view(item, lang)
        assert own["where"] == said and own["seen_at"] is None
    look = words.evidence_view(item | {"where": "listing"}, "en")
    assert "recorded by ALYR on 27 Nov 2026" in look["where"] and look["day_only"]


def test_alyrs_calendar_is_never_sample_data_but_the_samples_details_are():
    from alyr.modules.discovery import words

    item = {"label": "fp_season", "value": "x", "where": "alyr_calendar", "source": "sample",
            "seen_at": "2026-11-27T12:00:00+00:00"}
    assert words.evidence_view(item, "en")["where"] == "ALYR's calendar of dates"
    assert "(sample data)" in words.evidence_view(item | {"where": "business"}, "en")["where"]
