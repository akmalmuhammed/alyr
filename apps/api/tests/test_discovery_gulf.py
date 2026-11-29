"""The Gulf checks, the pure parts (Discovery 2.0, plan item 1.5): the season calendar (nothing is
computed), the hours in force, the two rules and their words. Every day here is passed in; nothing
reads the wall clock."""

import re
from datetime import UTC, date, datetime, timedelta

import pytest

from alyr.modules.discovery import check_sentences, engine, firstparty, gulf, rules, seasons
from alyr.modules.discovery import words as w
from alyr.modules.discovery import words_gulf as gw
from alyr.modules.discovery.connectors import Snapshot
from alyr.modules.discovery.connectors.places import PlacesListing
from alyr.modules.discovery.errors import DiscoveryError
from discovery_support import listing, location, place, website
from firstparty_support import REAL_HOURS, facts, single
from firstparty_support import context as fp_context

FAIL, PASS, NM = rules.FAIL, rules.PASS, rules.NOT_MEASURED
WEEK_DAYS = ("sat", "sun", "mon", "tue", "wed", "thu", "fri")
RAMADAN_WEEK = {d: ("18:00", "02:00") for d in WEEK_DAYS}
# Eid from Tue 9 Mar to Fri 12 Mar 2027: its own days only.
EID_WEEK = {d: ("16:00", "23:00") for d in ("tue", "wed", "thu", "fri")}
OTHER = {d: ("10:00", "23:00") for d in WEEK_DAYS}
TODAY = date(2026, 11, 26)
# 1448 as it would be on record: Ramadan announced on 7 Feb for 8 Feb, Eid on 8 Mar for 9 Mar.
EXPECTED_RAMADAN = seasons.Season("ramadan", date(2027, 2, 8), 28, year=1448)
RAMADAN = seasons.Season(
    "ramadan", date(2027, 2, 8), 28, False, date(2027, 2, 7), date(2027, 2, 8), 1448)
EID = seasons.Season(
    "eid_al_fitr", date(2027, 3, 9), None, False, date(2027, 3, 8), date(2027, 3, 9), 1448)
ADHA = seasons.Season("eid_al_adha", date(2027, 5, 16), None, year=1448)
NATIONAL = seasons.Season("national_day", date(2026, 12, 18), 21, True, year=2026)


def ramadan_set(hours=RAMADAN_WEEK, stage="announced", first=date(2027, 2, 8)) -> gulf.SeasonSet:
    return gulf.SeasonSet("ramadan", 1448, hours, first, None, stage)


def eid_set(last=date(2027, 3, 12), hours=EID_WEEK) -> gulf.SeasonSet:
    return gulf.SeasonSet("eid_al_fitr", 1448, hours, date(2027, 3, 9), last, "announced")


# ── the calendar ────────────────────────────────────────────────────────────────────────────


def test_the_code_holds_no_hijri_date():
    assert firstparty.SEASONS is None or all(  # (a test before this one may have put its own)
        s.start.year == 2099 for s in firstparty.SEASONS)
    for day in (date(2026, 11, 29), date(2031, 1, 1)):
        found = seasons.national_days(day)
        assert {s.key for s in found} == {"national_day"}
        assert [(s.start.month, s.start.day) for s in found] == [(12, 18), (12, 18)]
        assert [s.start.year for s in found] == [day.year, day.year + 1]
    source = open(seasons.__file__, encoding="utf-8").read() + open(
        firstparty.__file__, encoding="utf-8").read()
    assert "date(2027" not in source and "date(2026" not in source


def row(season="ramadan", year=1448, state="expected", first=date(2027, 2, 8),
        on=date(2026, 11, 1)) -> dict:
    return {"season": season, "hijri_year": year, "state": state, "first_day": first,
            "announced_on": on, "source": "A test"}


def test_the_last_row_of_each_state_stands_and_a_withdrawal_takes_back_what_came_before():
    assert seasons.current([]) == []
    rows = [row(), row(first=date(2027, 2, 9)), row(state="announced", on=date(2027, 2, 7))]
    [one] = seasons.current(rows)
    assert one["expected"]["first_day"] == date(2027, 2, 9)
    season = seasons.of_record(one)
    assert (season.expected, season.announced, season.confirmed, season.state()) == (
        date(2027, 2, 9), date(2027, 2, 7), date(2027, 2, 8), "announced")
    assert seasons.current([*rows, row(state="withdrawn", first=None)]) == []
    [again] = seasons.current([*rows, row(state="withdrawn", first=None), row()])
    assert again["announced"] is None


def test_an_announced_date_with_none_published_before_it_stands_on_its_own():
    [one] = seasons.current([row("eid_al_fitr", 1448, "announced", date(2027, 3, 10),
                                 date(2027, 3, 8))])
    assert seasons.of_record(one).start == date(2027, 3, 10)


@pytest.mark.parametrize(("existing", "new", "says"), [
    ([], row(on=date(2026, 11, 30)), "not happened"),
    ([], row(state="announced", first=date(2026, 11, 1), on=date(2026, 11, 2)), "not after"),
    ([], row(first=None), "first day"),
    ([], row(state="withdrawn", first=None), "nothing is on record"),
    ([row()], row(state="withdrawn"), "no first day"),
    ([row(state="announced", first=date(2026, 11, 2))], row(), "withdraw it first"),
    ([row()], row(year=1449), "does not fit"),
    ([row()], row(year=1447, first=date(2027, 2, 9)), "does not fit"),
])
def test_a_date_that_cannot_be_right_is_refused(existing, new, says):
    with pytest.raises(seasons.SeasonDateError, match=says):
        seasons.check(existing, new["season"], new["hijri_year"], new["state"], new["first_day"],
                      new["announced_on"], date(2026, 11, 29))


def test_the_next_hijri_year_is_accepted_about_354_days_later():
    seasons.check([row()], "ramadan", 1449, "expected", date(2028, 1, 28), date(2026, 11, 1),
                  date(2026, 11, 29))


# ── when the owner is asked (DECISIONS 14) ──────────────────────────────────────────────────


@pytest.mark.parametrize(("season", "day", "stage"), [
    (EXPECTED_RAMADAN, date(2027, 1, 10), None),
    (EXPECTED_RAMADAN, date(2027, 1, 11), "expected"),  # four weeks before
    (EXPECTED_RAMADAN, date(2027, 2, 8), "expected"),
    (EXPECTED_RAMADAN, date(2027, 2, 9), None),
    (RAMADAN, date(2027, 2, 6), "expected"),
    (RAMADAN, date(2027, 2, 7), "announced"),  # again on the announcement
    (RAMADAN, date(2027, 2, 8), "announced"),
    (RAMADAN, date(2027, 2, 9), None),
    (ADHA, date(2027, 5, 10), None),  # an Eid that is only expected is never asked about
    (EID, date(2027, 3, 7), None),
    (EID, date(2027, 3, 8), "announced"),
    (EID, date(2027, 3, 10), None),
    (NATIONAL, date(2026, 11, 26), None),
    (NATIONAL, date(2026, 11, 27), "fixed"),  # three weeks before
    (NATIONAL, date(2026, 12, 18), "fixed"),
    (NATIONAL, date(2026, 12, 19), None),
])
def test_when_each_season_is_asked_about(season, day, stage):
    assert season.stage(day) == stage and season.due(day) is (stage is not None)


def due(day, calendar, sets=None, previous=None, places=1) -> rules.Outcome:
    locs = [location() for _ in range(places)]
    fp = facts(today=day, seasons=calendar,
               season_sets={loc.id: sets for loc in locs} if sets else {})
    ctx = fp_context(*((loc, place(loc)) for loc in locs), fp=fp)
    if previous:
        ctx = rules.Context(ctx.snapshot, ctx.locations, {
            "season_due:*": rules.Previous("season_due:*", previous)}, ctx.now, fp)
    return single("season_due", ctx)


def test_with_no_recorded_date_a_season_rule_is_not_measured():
    assert due(TODAY, (NATIONAL,)).state == NM  # National Day alone cannot say no season is close
    assert due(TODAY, ()).state == NM
    missing_one = (NATIONAL, EXPECTED_RAMADAN, EID)
    assert due(TODAY, missing_one).state == NM
    assert due(TODAY, (NATIONAL, EXPECTED_RAMADAN, EID, ADHA)).state == PASS
    # what is due is asked all the same
    assert due(date(2026, 12, 1), (NATIONAL,)).state == FAIL


def test_an_open_ask_is_closed_when_its_day_has_passed_though_other_dates_are_missing():
    after = date(2026, 12, 20)
    assert due(after, (NATIONAL,)).state == NM
    assert due(after, (NATIONAL,), previous="open").state == PASS
    assert due(after, (NATIONAL,), previous="owner_done").state == PASS
    assert due(after, (NATIONAL,), previous="gone").state == NM


def test_an_answer_closes_the_ask_and_stands_for_the_season():
    early = ramadan_set(stage="expected")
    assert due(date(2027, 1, 20), (EXPECTED_RAMADAN,)).state == FAIL
    assert due(date(2027, 1, 20), (EXPECTED_RAMADAN,), (early,), "open").state == PASS
    assert due(date(2027, 2, 7), (RAMADAN,)).state == FAIL  # asked again when it is announced
    assert due(date(2027, 2, 7), (RAMADAN,), (early,), "open").state == PASS  # unless answered
    assert due(date(2027, 2, 7), (RAMADAN,), (ramadan_set(),), "open").state == PASS
    same = ramadan_set(hours=None)  # "the hours stay the same" is an answer too
    assert due(date(2027, 2, 7), (RAMADAN,), (same,), "open").state == PASS
    # another year's answer is not this year's
    old = gulf.SeasonSet("ramadan", 1447, None, date(2026, 2, 18), None, "announced")
    assert due(date(2027, 2, 7), (RAMADAN,), (old,)).state == FAIL


def test_the_ask_waits_for_every_place():
    here, there = location(), location()
    fp = facts(today=date(2027, 2, 7), seasons=(RAMADAN,),
               season_sets={here.id: (ramadan_set(),)})
    ctx = fp_context((here, place(here)), (there, place(there)), fp=fp)
    assert single("season_due", ctx).state == FAIL


# ── inside a season ─────────────────────────────────────────────────────────────────────────


@pytest.mark.parametrize(("season", "calendar", "day", "state"), [
    (RAMADAN, (RAMADAN,), date(2027, 2, 7), "before"),
    (RAMADAN, (RAMADAN,), date(2027, 2, 8), "in"),
    (RAMADAN, (RAMADAN,), date(2027, 3, 8), "in"),  # day 29
    (RAMADAN, (RAMADAN,), date(2027, 3, 9), "unknown"),  # day 30, Eid not announced
    (RAMADAN, (RAMADAN,), date(2027, 3, 10), "after"),
    (RAMADAN, (RAMADAN, EID), date(2027, 3, 8), "in"),
    (RAMADAN, (RAMADAN, EID), date(2027, 3, 9), "after"),
    (EXPECTED_RAMADAN, (EXPECTED_RAMADAN,), date(2027, 2, 5), "before"),
    (EXPECTED_RAMADAN, (EXPECTED_RAMADAN,), date(2027, 2, 6), "unknown"),
    (EXPECTED_RAMADAN, (EXPECTED_RAMADAN,), date(2027, 2, 20), "unknown"),
    (EXPECTED_RAMADAN, (EXPECTED_RAMADAN,), date(2027, 3, 12), "after"),
    (NATIONAL, (NATIONAL,), date(2026, 12, 17), "before"),
    (NATIONAL, (NATIONAL,), date(2026, 12, 18), "in"),
    (NATIONAL, (NATIONAL,), date(2026, 12, 19), "after"),
    (EID, (EID,), date(2027, 3, 8), "before"),
    (EID, (EID,), date(2027, 3, 9), "in"),
])
def test_whether_a_day_is_inside_a_season(season, calendar, day, state):
    assert seasons.standing(season, calendar, day) == state


def test_an_eids_hours_last_until_the_owners_own_last_day():
    last = date(2027, 3, 12)
    assert seasons.standing(EID, (EID,), last, last) == "in"
    assert seasons.standing(EID, (EID,), last + timedelta(days=1), last) == "after"


def force(day, sets=None, calendar=(RAMADAN,), special=True) -> gulf.InForce:
    sets = (ramadan_set(),) if sets is None else sets
    return gulf.in_force(REAL_HOURS, sets, calendar, day, special)


def test_the_seasons_hours_are_in_force_during_it_only():
    assert force(date(2027, 2, 7)).hours == REAL_HOURS
    inside = force(date(2027, 2, 20))
    assert inside.hours == RAMADAN_WEEK and inside.season is RAMADAN and inside.days is None
    assert not force(date(2027, 3, 9)).known  # the 30th day, with no Eid on record
    assert force(date(2027, 3, 10)).hours == REAL_HOURS
    assert force(date(2027, 2, 20), (ramadan_set(hours=None),)).hours == REAL_HOURS
    assert force(date(2027, 2, 20), ()).hours == REAL_HOURS


def test_a_withdrawn_date_leaves_the_hours_unknown_near_it_and_usual_long_after():
    assert not force(date(2027, 2, 20), calendar=()).known
    assert force(date(2027, 6, 1), calendar=()).hours == REAL_HOURS


def test_an_eids_set_is_about_its_own_weekdays_and_never_a_weekly_value():
    day = date(2027, 3, 10)
    inside = force(day, (eid_set(),), (RAMADAN, EID))
    assert inside.hours == EID_WEEK and inside.days == {"tue", "wed", "thu", "fri"}
    assert force(day, (eid_set(),), (RAMADAN, EID), special=False).hours == REAL_HOURS


# ── app_hours ───────────────────────────────────────────────────────────────────────────────

APP = gulf.GULF_RULES[0]
SEASON = gulf.GULF_RULES[1]


def record(app="talabat", hours=OTHER, on=date(2026, 11, 20)) -> gulf.AppHours:
    return gulf.AppHours(app, hours, on)


def run(rule, *records, today=TODAY, usual=REAL_HOURS, sets=(), calendar=(NATIONAL,), lst=None,
        web=None) -> rules.Outcome:
    loc = location()
    fp = facts(today=today, confirmed_hours={loc.id: usual} if usual else {}, seasons=calendar,
               app_hours={loc.id: tuple(records)} if records else {},
               season_sets={loc.id: tuple(sets)} if sets else {})
    [got] = rule.check(fp_context(
        (loc, place(loc, lst=lst or listing(hours=REAL_HOURS), web=web)), fp=fp))
    assert got.location_id == loc.id
    return got


def reason(got: rules.Outcome) -> str | None:
    return got.evidence[0].value if got.state == NM and got.evidence else None


def test_the_two_rules_are_the_owners_never_a_proposal_and_the_season_one_weighs_nothing():
    assert [r.id for r in gulf.GULF_RULES] == ["app_hours", "season_hours"]
    assert {r.kind for r in gulf.GULF_RULES} == {"owner"}
    assert not {r.id for r in gulf.GULF_RULES} & set(rules.PROPOSES)
    assert SEASON.weight == 0 and APP.weight == 1
    assert {"app_hours", "season_hours"} <= set(engine.RULE_BY_ID)


def test_hours_that_match_what_the_owner_confirmed_pass():
    assert run(APP, record(hours=REAL_HOURS), record("snoonu", REAL_HOURS)).state == PASS


def test_midnight_is_one_time_however_it_is_written():
    usual = REAL_HOURS | {"fri": ("13:00", "23:59")}
    assert run(APP, record(hours=REAL_HOURS | {"fri": ("13:00", "24:00")}), usual=usual,
               lst=listing(hours=usual)).state == PASS


def test_a_difference_quotes_what_the_owner_recorded_and_the_hours_to_type():
    got = run(APP, record(), record("snoonu", REAL_HOURS))
    assert got.state == FAIL
    assert [(e.label, e.where) for e in got.evidence] == [
        ("fp_app_shown", "owner_recorded"), ("fp_hours_to_type", "business")]
    assert got.evidence[0].value.startswith("~fp_app:talabat:2026-11-20:")
    assert gulf.unpack(got.evidence[1].value.removeprefix("~fp_week:")) == REAL_HOURS


def test_a_record_over_30_days_old_is_not_measured():
    edge = TODAY - timedelta(days=30)
    assert run(APP, record(on=edge)).state == FAIL  # 30 days ago still counts
    got = run(APP, record(on=edge - timedelta(days=1)))
    assert (got.state, reason(got)) == (NM, "old")
    # an old record beside a matching new one: the check cannot say that all match
    assert reason(run(APP, record(on=edge - timedelta(days=1)),
                      record("snoonu", REAL_HOURS))) == "old"
    # and beside a difference, the difference is said and the old one is not quoted
    got = run(APP, record(on=edge - timedelta(days=1)), record("keeta"))
    assert got.state == FAIL and "keeta" in got.evidence[0].value and len(got.evidence) == 2


def test_nothing_recorded_or_nothing_confirmed_is_not_measured():
    assert reason(run(APP)) == "none_recorded"
    assert reason(run(APP, record(), usual=None)) == "hours_not_confirmed"
    loc = location()
    [got] = APP.check(rules.Context(Snapshot("sample", datetime.now(UTC), []), [loc]))
    assert got.state == NM


def test_the_listing_is_compared_where_it_was_measured():
    lst = listing(hours=OTHER)
    got = run(APP, record(hours=REAL_HOURS), lst=lst)
    assert got.state == FAIL
    assert [e.label for e in got.evidence] == [
        "listing_hours", "fp_app_shown", "fp_hours_to_type"]
    assert got.evidence[0].where == "listing"
    # not measured, or the website's finding already: left out
    assert run(APP, record(hours=REAL_HOURS), lst=listing(hours=None)).state == PASS
    assert run(APP, record(hours=REAL_HOURS), lst=lst, web=website(hours=REAL_HOURS)).state == PASS


def test_in_ramadan_an_app_is_compared_with_the_ramadan_hours():
    more = {"today": date(2027, 2, 20), "calendar": (RAMADAN,), "sets": (ramadan_set(),)}
    assert run(APP, record(hours=RAMADAN_WEEK, on=date(2027, 2, 18)), **more).state == PASS
    assert run(APP, record(hours=REAL_HOURS, on=date(2027, 2, 18)), **more).state == FAIL
    # looked at before Ramadan began: it says nothing about Ramadan
    assert reason(run(APP, record(hours=REAL_HOURS, on=date(2027, 2, 1)), **more)) == "other_season"
    # after it, the usual hours again
    after = more | {"today": date(2027, 3, 20)}
    assert run(APP, record(hours=REAL_HOURS, on=date(2027, 3, 15)), **after).state == PASS
    assert reason(run(APP, record(hours=RAMADAN_WEEK, on=date(2027, 3, 1)),
                      **after)) == "other_season"
    # on the day nobody can tell, nothing is said
    assert reason(run(APP, record(on=date(2027, 3, 9)),
                      **(more | {"today": date(2027, 3, 9)}))) == "season_unknown"


# ── season_hours ────────────────────────────────────────────────────────────────────────────


def season(today, hours, *, sets=None, calendar=(RAMADAN,), **more) -> rules.Outcome:
    sets = (ramadan_set(),) if sets is None else sets
    return run(SEASON, today=today, sets=sets, calendar=calendar,
               lst=more.pop("lst", None) or listing(hours=hours), **more)


def test_the_listing_is_compared_with_the_season_during_it_and_the_usual_hours_around_it():
    before, inside, after = date(2027, 2, 1), date(2027, 2, 20), date(2027, 3, 20)
    for day, right, wrong, name in ((before, REAL_HOURS, RAMADAN_WEEK, "usual"),
                                    (inside, RAMADAN_WEEK, REAL_HOURS, "ramadan"),
                                    (after, REAL_HOURS, RAMADAN_WEEK, "usual")):
        assert season(day, right).state == PASS, day
        got = season(day, wrong)
        assert got.state == FAIL, day
        assert [e.value for e in got.evidence][1:] == [
            f"~fp_now:{name}", gulf.week_text(right)]


def test_season_hours_needs_a_confirmed_set_the_dates_and_the_listing():
    inside = date(2027, 2, 20)
    assert reason(season(inside, OTHER, sets=())) == "no_season_hours"
    assert reason(season(inside, OTHER, sets=(ramadan_set(hours=None),))) == "no_season_hours"
    assert reason(season(inside, OTHER, calendar=(EXPECTED_RAMADAN,))) == "season_unknown"
    assert season(inside, None).state == NM and season(inside, {}).state == NM
    assert reason(season(date(2027, 3, 20), OTHER, usual=None)) == "hours_not_confirmed"


def test_outside_a_season_a_website_difference_is_left_to_its_own_finding():
    web = website(hours=REAL_HOURS)
    assert season(date(2027, 3, 20), OTHER, web=web).state == NM
    assert season(date(2027, 2, 20), OTHER, web=web).state == FAIL


def test_an_eids_few_days_are_not_compared_with_googles_weekly_hours():
    day = date(2027, 3, 10)
    more = {"sets": (eid_set(),), "calendar": (RAMADAN, EID)}
    assert season(day, REAL_HOURS, **more).state == FAIL  # seen by a person on the page that day
    google = PlacesListing(found=True, hours=REAL_HOURS, google_fields=frozenset({"hours"}))
    assert reason(season(day, None, lst=google, **more)) == "special_days"
    assert season(date(2027, 2, 20), None, lst=google).state == FAIL  # Ramadan's week is


def national(hours) -> gulf.SeasonSet:
    return gulf.SeasonSet("national_day", 2026, hours, date(2026, 12, 18), None, "fixed")


def test_national_day_is_one_day_and_closed_is_an_answer():
    day = date(2026, 12, 18)  # a Friday
    more = {"sets": (national({"fri": None}),), "calendar": (NATIONAL,)}
    assert season(day, REAL_HOURS | {"fri": None}, **more).state == PASS
    got = season(day, REAL_HOURS, **more)
    assert got.state == FAIL
    assert got.evidence[-1] == rules.Evidence("fp_hours_to_type", "~fp_week:fri=x", "business")
    evidence = [{"label": e.label, "value": e.value, "where": e.where} for e in got.evidence]
    # the days it is not about are not called closed
    assert check_sentences.sentence("season_hours", "fail", evidence, "en").endswith(
        "(Qatar National Day hours): Fri closed.")
    # an app looked at that day is compared on that day only
    shown = {d: ("01:00", "02:00") for d in WEEK_DAYS} | {"fri": None}
    assert run(APP, record(hours=shown, on=day), today=day, **more).state == PASS
    got = run(APP, record(hours=REAL_HOURS, on=day), today=day, **more)
    assert got.state == FAIL
    evidence = [{"label": e.label, "value": e.value, "where": e.where} for e in got.evidence]
    assert "Type these on Talabat: Fri closed." in check_sentences.sentence(
        "app_hours", "fail", evidence, "en")


def test_a_few_days_are_said_in_the_order_of_the_run():
    text = gw.hours_text("sat=10:00-12:00,sun=x,thu=16:00-23:00,fri=16:00-23:00", "en")
    assert text == "Thu 16:00 to 23:00; Fri 16:00 to 23:00; Sat 10:00 to 12:00; Sun closed"
    assert "الأحد مغلق" in gw.hours_text("sat=10:00-12:00,sun=x", "ar")


def test_an_eid_that_moved_leaves_out_the_day_nobody_wrote():
    moved = seasons.Season(
        "eid_al_fitr", date(2027, 3, 9), None, False, date(2027, 3, 8), date(2027, 3, 8), 1448)
    got = gulf.in_force(REAL_HOURS, (eid_set(),), (moved,), date(2027, 3, 10))
    assert got.days == {"tue", "wed", "thu", "fri"}
    away = seasons.Season(
        "eid_al_fitr", date(2027, 3, 9), None, False, date(2027, 3, 13), date(2027, 3, 13), 1448)
    one = gulf.in_force(REAL_HOURS, (eid_set(last=date(2027, 3, 14)),), (away,), date(2027, 3, 13))
    assert not one.known  # none of its days was written


def test_hours_vs_activity_uses_the_hours_in_force():
    """In Ramadan a listing that shows the confirmed Ramadan hours is right, whatever the orders of
    the weeks before say."""
    from firstparty_support import CLOSED_FRIDAY, nuqta_activity

    ramadan = CLOSED_FRIDAY
    loc = location()
    base = {"today": TODAY, "activity": nuqta_activity(),
            "confirmed_hours": {loc.id: REAL_HOURS}}
    ctx = fp_context((loc, place(loc, lst=listing(hours=ramadan))), fp=facts(**base))
    assert single("hours_vs_activity", ctx).state == FAIL
    now = seasons.Season("ramadan", TODAY, 28, False, TODAY, TODAY, 1448)
    chosen = gulf.SeasonSet("ramadan", 1448, ramadan, TODAY, None, "announced")
    ctx = fp_context((loc, place(loc, lst=listing(hours=ramadan))), fp=facts(
        seasons=(now,), season_sets={loc.id: (chosen,)}, **base))
    assert single("hours_vs_activity", ctx).state == PASS


# ── a week, as it is typed ──────────────────────────────────────────────────────────────────


def typed(**more) -> dict:
    return {d: ["10:00", "23:00"] for d in WEEK_DAYS} | more


def test_a_week_may_close_after_midnight_and_midnight_is_24():
    got = gulf.week(typed(fri=["18:00", "02:00"], thu=["10:00", "00:00"], sun=None))
    assert got["fri"] == ["18:00", "02:00"] and got["thu"] == ["10:00", "24:00"]
    assert got["sun"] is None
    assert gulf.unpack(gulf.pack({d: tuple(v) if v else None for d, v in got.items()}))["sun"] is (
        None)


@pytest.mark.parametrize("value", [
    None, [], {}, {d: None for d in WEEK_DAYS}, typed(fri=["10:00", "10:00"]),
    typed(fri=["1pm", "22:00"]), typed(fri=["10:00"]), typed(fri="10:00-22:00"),
    typed(fri=["24:00", "10:00"]), typed(fri=["10:00", "25:00"]),
    {d: v for d, v in typed().items() if d != "fri"}, typed() | {"hol": None},
])
def test_a_week_that_is_not_whole_is_refused(value):
    with pytest.raises(DiscoveryError) as error:
        gulf.week(value)
    assert error.value.code == "bad_week"


# ── words ───────────────────────────────────────────────────────────────────────────────────

BANNED = re.compile(
    r"\b(AI|smart|intelligen\w*|learns?|understands?|thinks?|predicts?|forecast\w*|knows?|"
    r"notices?|assistant|agentic|health score|reads?|partner)\b", re.I)
ARABIC = re.compile(r"[؀-ۿ]")


def test_nothing_is_empty_has_an_ellipsis_an_ai_word_or_eastern_digits():
    for text in gw.all_texts():
        assert isinstance(text, str) and text.strip()
        assert "…" not in text and "..." not in text, text
        assert not BANNED.search(text), text
        assert not re.search(r"[٠-٩]", text), text


def test_every_rule_is_worded_in_both_languages():
    ids = {r.id for r in gulf.GULF_RULES}
    for table in (gw.RULE_WORDS, gw.CHECK_NAMES, gw.SUBJECTS, gw.PASSES, gw.DIFFERS):
        assert set(table) == ids
    for fields in gw.RULE_WORDS.values():
        assert set(fields) == {"title", "rule", "why", "what_happens", "what_is_needed"}
        assert all(en and ARABIC.search(ar) for en, ar in fields.values())
    for rule_id in ids:
        assert w.rule_text(rule_id, "title", "ar")


def test_a_sentence_says_who_recorded_it_and_on_which_day_and_never_that_alyr_looked():
    got = run(APP, record())
    evidence = [{"label": e.label, "value": e.value, "where": e.where} for e in got.evidence]
    said = check_sentences.sentences("app_hours", "fail", evidence)
    assert said["sentence_en"] == (
        "Talabat shows Sat to Fri 10:00 to 23:00 (you recorded this on 20 Nov 2026), not the "
        "hours you confirmed. Type these on Talabat: "
        "Sat to Thu 07:00 to 22:00; Fri 13:00 to 22:00.")
    assert "سجّلت هذا في 20 نوفمبر 2026" in said["sentence_ar"]
    assert "Talabat" in said["sentence_ar"]
    view = w.evidence_view({**evidence[0], "seen_at": "2026-11-20T12:00:00+03:00",
                            "source": "owner"}, "en")
    assert view["value"].endswith("You recorded this on 20 Nov 2026.")
    assert view["where"] == "What you recorded" and view["day_only"] is True


def test_an_old_record_says_not_measured_recorded_over_30_days_ago():
    assert gw.check_sentence("app_hours", NM, None, "en", "old") == (
        "The delivery-app hours you recorded: Not measured: recorded over 30 days ago.")
    assert "30" in gw.check_sentence("app_hours", NM, None, "ar", "old")
    assert gw.check_sentence("app_hours", NM, None, "en", "a key from later") == (
        "The delivery-app hours you recorded: Not measured.")


def test_a_season_sentence_names_the_season_and_the_hours_to_type():
    got = season(date(2027, 2, 20), REAL_HOURS)
    evidence = [{"label": e.label, "value": e.value, "where": e.where} for e in got.evidence]
    en = check_sentences.sentence("season_hours", "fail", evidence, "en")
    assert "Ramadan hours" in en and "Sat to Fri 18:00 to 02:00" in en
    assert "ساعات رمضان" in check_sentences.sentence("season_hours", "fail", evidence, "ar")
    gone = [dict(evidence[0], value="~removed"), *evidence[1:]]  # Google's text after 30 days
    assert check_sentences.sentence("season_hours", "fail", gone, "en") == (
        gw.DIFFERS["season_hours"][0])


@pytest.mark.parametrize("lang", ["en", "ar"])
def test_no_marker_is_ever_shown_raw(lang):
    for got in (run(APP, record(), record("other")), season(date(2027, 2, 20), REAL_HOURS)):
        assert got.state == FAIL
        for e in got.evidence:
            view = w.evidence_view({"label": e.label, "value": e.value, "where": e.where,
                                    "seen_at": "2026-11-20T12:00:00+03:00", "source": "owner"},
                                   lang)
            for key in ("label", "value", "where"):
                assert view[key] and "~" not in view[key] and "fp_" not in view[key], view


def test_the_owners_record_is_dated_the_day_they_looked_and_the_calendar_is_alyrs():
    now = datetime(2026, 11, 26, 6, tzinfo=UTC)
    e = rules.Evidence("fp_app_shown", gulf.app_marker(record()), "owner_recorded")
    assert gulf.own_evidence(e, now) == ("2026-11-20T12:00:00+03:00", "owner")
    assert gulf.own_evidence(rules.Evidence("fp_season", "~fp_season:x", "alyr_calendar"),
                             now)[1] == "alyr"
    assert gulf.own_evidence(rules.Evidence("listing_hours", "x", "listing"), now) is None
