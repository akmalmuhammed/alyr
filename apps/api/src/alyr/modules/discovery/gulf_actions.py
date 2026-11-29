"""The owner's side of the Gulf checks (Discovery 2.0, plan item 1.5), on `core/actions.py`.

* `discovery.app_hours`, `discovery.set_app_hours`: the hours shown on each delivery app a place is
  on, typed by the owner with the day they looked. ALYR opens none of them.
* `discovery.seasons`, `discovery.set_season_hours`: the seasons ALYR is asking about, and the hours
  confirmed for them (or that they stay the same).

All four are for the owner and an admin only, and every change is on the activity record with its
channel. Nothing is edited: each is a new row (migration 0176), the last one stands. None of them
makes a proposal, and none sends anything.

`discovery.checks` is wrapped here once more: a Gulf check that could not tell says why ("Not
measured: recorded over 30 days ago."), and one the business's pack leaves out is not a column.
`refresh_season_ask` opens, updates and closes the one seasonal ask between check-ups, so an
announcement is asked about within the hour (`sweep.py`) and an answer closes it at once.
"""

import dataclasses
from datetime import UTC, date, datetime, timedelta
from uuid import UUID
from zoneinfo import ZoneInfo

import asyncpg

from alyr.core import actions as core_actions
from alyr.core.actions import Caller, register
from alyr.modules.discovery import (
    actions,
    engine,
    firstparty,
    gulf,
    proposals,
    rules,
    seasons,
    words_gulf,
)
from alyr.modules.discovery import words_firstparty as fpw
from alyr.modules.discovery.connectors import Location, Snapshot
from alyr.modules.discovery.errors import DiscoveryError
from alyr.modules.discovery.packs import store as pack_store

_PLACES = (
    "select id, name, name_ar, area, is_primary from discovery_locations "
    "order by position, created_at"
)


async def _today(conn: asyncpg.Connection, now: datetime) -> date:
    zone = await conn.fetchval(f"select timezone from tenants where id = {actions._TENANT}")
    return now.astimezone(ZoneInfo(zone or "Asia/Qatar")).date()


async def _place(conn: asyncpg.Connection, location_id: UUID) -> asyncpg.Record:
    row = await conn.fetchrow(
        "select id, name from discovery_locations where id = $1", location_id)
    if row is None:
        raise DiscoveryError("not_found", 404)
    return row


def _place_view(row: asyncpg.Record) -> dict:
    return {"id": str(row["id"]), "name": row["name"], "name_ar": row["name_ar"],
            "area": row["area"], "is_primary": row["is_primary"]}


# ── delivery-app hours ──────────────────────────────────────────────────────────────────────


async def _apps_view(conn: asyncpg.Connection, lang: str) -> dict:
    today = await _today(conn, datetime.now(UTC))
    found = await gulf.app_hours(conn)
    selection = await pack_store.selection(conn, engine.PACKS)
    usual = {r["location_id"] for r in await conn.fetch(
        "select location_id from discovery_facts where key = 'hours'")}
    return {
        # Whether this kind of business is checked against delivery apps at all.
        "checked": gulf.APP_RULE in selection.rule_ids,
        "today": today.isoformat(),
        "fresh_days": gulf.FRESH_DAYS,
        "apps": [{"key": a, "label": words_gulf.app_name(a, lang)} for a in gulf.APPS],
        "places": [
            _place_view(row) | {
                "hours_confirmed": row["id"] in usual,
                "apps": [
                    {
                        "app": a.app,
                        "label": words_gulf.app_name(a.app, lang),
                        "hours": {d: list(a.hours[d]) if a.hours.get(d) else None
                                  for d in gulf.WEEK},
                        "hours_text": words_gulf.hours_text(gulf.pack(a.hours), lang),
                        "looked_on": a.looked_on.isoformat(),
                        "recorded_text": words_gulf.recorded_on(a.looked_on.isoformat(), lang),
                        "old": a.old(today),
                    }
                    for a in found.get(row["id"], ())
                ],
            }
            for row in await conn.fetch(_PLACES)
        ],
    }


@register("discovery.app_hours", actions.CHANGERS, actions.MODULE)
async def get_app_hours(conn: asyncpg.Connection, caller: Caller, args: dict) -> dict:
    return await _apps_view(conn, await actions._lang(conn, args.get("lang")))


@register("discovery.set_app_hours", actions.CHANGERS, actions.MODULE)
async def set_app_hours(conn: asyncpg.Connection, caller: Caller, args: dict) -> dict:
    """`location_id`, `app`, `looked_on` and `hours` (the week as the app shows it, or None: the
    place no longer uses it). Always a new row."""
    lang = await actions._lang(conn, args.get("lang"))
    place = await _place(conn, args["location_id"])
    app = args.get("app")
    if app not in gulf.APPS:
        raise DiscoveryError("bad_app")
    today = await _today(conn, datetime.now(UTC))
    looked_on: date = args["looked_on"]
    if not today - timedelta(days=gulf.FRESH_DAYS) <= looked_on <= today:
        raise DiscoveryError("bad_looked_on")
    hours = None
    if args.get("hours") is not None:
        hours = gulf.week(args["hours"])
    elif not any(a.app == app for a in (await gulf.app_hours(conn)).get(place["id"], ())):
        raise DiscoveryError("app_not_recorded")  # nothing to take off
    await conn.execute(
        "insert into discovery_app_hours (location_id, app, hours, looked_on, recorded_by, "
        "recorded_name) values ($1, $2, $3, $4, $5, $6)",
        place["id"], app, hours, looked_on, caller.user_id, (caller.name or "-")[:160],
    )
    await actions._record(
        conn, caller, place["id"], "app_hours.set" if hours else "app_hours.clear",
        {"app": app, "looked_on": looked_on.isoformat()},
    )
    return await _apps_view(conn, lang)


# ── the hours of a season ───────────────────────────────────────────────────────────────────


def _open_for_answer(season: seasons.Season, today: date, calendar, last_day: date | None) -> bool:
    """ALYR is asking about it, or it is going on: the only times its hours can be confirmed."""
    if season.due(today):
        return True
    return seasons.standing(season, calendar, today, last_day) == seasons.IN


def _season_view(
    season: seasons.Season, today: date, calendar, places, sets, lang: str, ask: str | None
) -> dict:
    confirmed = {}
    for place in places:
        chosen = next((s for s in sets.get(place["id"], ())
                       if (s.season, s.year) == (season.key, season.year)), None)
        if chosen is not None:
            confirmed[str(place["id"])] = {
                "same": chosen.hours is None,
                # The days it was written for: the whole week, or an Eid's or National Day's own.
                "hours": {d: list(chosen.hours[d]) if chosen.hours[d] else None
                          for d in gulf.WEEK if d in chosen.hours} if chosen.hours else None,
                "hours_text": words_gulf.hours_text(gulf.pack(chosen.hours, chosen.hours), lang)
                if chosen.hours else fpw._pick(words_gulf.SAME_HOURS, lang),
                "last_day": chosen.last_day.isoformat() if chosen.last_day else None,
                "stage": chosen.stage,
                "confirmed_at": chosen.confirmed_on.isoformat(),
                "confirmed_by_name": chosen.confirmed_name,
            }
    last = max((s.last_day for group in sets.values() for s in group
                if (s.season, s.year) == (season.key, season.year) and s.last_day),
               default=None)
    state = season.state()
    return {
        "season": season.key,
        "year": season.year,
        "name": fpw._pick(fpw.SEASON_NAMES[season.key], lang),
        # "Ramadan, expected to start around 8 Feb 2027": an expected date always says so.
        "text": fpw._pick(fpw.SEASON_WHEN[state], lang).format(
            name=fpw._pick(fpw.SEASON_NAMES[season.key], lang),
            day=words_gulf.day_text(season.start.isoformat(), lang)),
        "state": state,
        "first_day": season.start.isoformat(),
        "needs_last_day": season.key in seasons.EIDS,
        # Ramadan is written as a week; an Eid and National Day as their own days.
        "whole_week": season.key in seasons.WHOLE_SEASON,
        "open": _open_for_answer(season, today, calendar, last),
        # Waiting for the owner: due, no hours kept for every place, and neither "My hours are set"
        # nor "Not now" said about it.
        "asked": season.due(today) and ask not in ("owner_done", "skipped") and not gulf.answered(
            season, [p["id"] for p in places], sets),
        "confirmed": confirmed,
    }


async def _calendar(conn: asyncpg.Connection, today: date) -> tuple[seasons.Season, ...]:
    fixed = seasons.national_days(today) if firstparty.SEASONS is None else firstparty.SEASONS
    return tuple(sorted(fixed + await seasons.recorded(conn), key=lambda s: s.start))


async def _seasons_view(conn: asyncpg.Connection, lang: str) -> dict:
    today = await _today(conn, datetime.now(UTC))
    calendar = await _calendar(conn, today)
    places = await conn.fetch(_PLACES)
    sets = await gulf.season_sets(conn)
    ask = await conn.fetchval(
        "select status from discovery_findings where fingerprint = $1",
        rules.fingerprint("season_due", None))
    views = [_season_view(s, today, calendar, places, sets, lang, ask) for s in calendar]
    return {
        "today": today.isoformat(),
        "places": [_place_view(p) for p in places],
        # What can be answered now, and what was answered for a season still ahead or going on.
        "seasons": [v for v, s in zip(views, calendar, strict=True) if v["open"] or (
            v["confirmed"] and seasons.standing(s, calendar, today) != seasons.AFTER)],
    }


@register("discovery.seasons", actions.CHANGERS, actions.MODULE)
async def get_seasons(conn: asyncpg.Connection, caller: Caller, args: dict) -> dict:
    return await _seasons_view(conn, await actions._lang(conn, args.get("lang")))


@register("discovery.set_season_hours", actions.CHANGERS, actions.MODULE)
async def set_season_hours(conn: asyncpg.Connection, caller: Caller, args: dict) -> dict:
    """`location_id`, `season`, `year`, and either `hours` (Ramadan's week, or the own
    days of an Eid or National Day) or `same` (they stay as usual); for an Eid also `last_day` when
    the hours change. Only a season ALYR is asking about,
    or one going on, can be answered: its date is on record, never made up here."""
    lang = await actions._lang(conn, args.get("lang"))
    place = await _place(conn, args["location_id"])
    today = await _today(conn, datetime.now(UTC))
    calendar = await _calendar(conn, today)
    sets = await gulf.season_sets(conn, [place["id"]])
    mine = [s for s in sets.get(place["id"], ())
            if (s.season, s.year) == (args["season"], args["year"])]
    last_known = next((s.last_day for s in mine), None)
    season = next((s for s in calendar if (s.key, s.year) == (args["season"], args["year"])
                   and _open_for_answer(s, today, calendar, last_known)), None)
    if season is None:
        raise DiscoveryError("season_not_open", 409)
    same, given = bool(args.get("same")), args.get("hours")
    if same == (given is not None):
        raise DiscoveryError("bad_week")  # one or the other
    last_day: date | None = args.get("last_day")
    if season.key in seasons.EIDS and not same:
        longest = season.start + timedelta(days=seasons.EID_MAX_DAYS - 1)
        if last_day is None or not season.start <= last_day <= longest:
            raise DiscoveryError("bad_last_day")
    elif last_day is not None:
        raise DiscoveryError("bad_last_day")
    days = None if season.key in seasons.WHOLE_SEASON else gulf.special_days(season, last_day)
    hours = None if same else gulf.week(given, days)
    await conn.execute(
        "insert into discovery_season_hours (location_id, season, year, hours, first_day, "
        "last_day, asked_at_stage, confirmed_by, confirmed_name) "
        "values ($1, $2, $3, $4, $5, $6, $7, $8, $9)",
        place["id"], season.key, season.year, hours, season.start, last_day, season.state(),
        caller.user_id, (caller.name or "-")[:160],
    )
    await actions._record(
        conn, caller, place["id"], "season_hours.set",
        {"season": season.key, "year": season.year, "same": same},
    )
    await refresh_season_ask(conn, datetime.now(UTC), answered=True)
    return await _seasons_view(conn, lang)


# ── the seasonal ask, between check-ups ─────────────────────────────────────────────────────


async def refresh_season_ask(
    conn: asyncpg.Connection, now: datetime, answered: bool = False
) -> str | None:
    """Evaluate `season_due` on the calendar as it stands and write the one seasonal finding, the
    way a check-up would: opened or updated when a season is due, closed when its day passed. Kept
    hours for every place (`answered`) close it as the owner's word does ("My hours are set"): the
    same finding, done by the owner. One marked done opens again only for another season, and one
    set aside also when Ramadan is announced. Nothing before a first check-up or with no
    connection on: there is no list for it to be on. Returns the finding's status, or None."""
    run = await conn.fetchval(
        "select id from discovery_runs where status = 'done' order by created_at desc limit 1")
    connected = await conn.fetchval(
        "select exists (select 1 from discovery_connections where status = 'on')")
    places = await conn.fetch(_PLACES)
    if run is None or not connected or not places:
        return None
    today = await _today(conn, now)
    rule = engine.RULE_BY_ID["season_due"]
    row = await conn.fetchrow(
        "select id, status, evidence from discovery_findings where fingerprint = $1 for update",
        rules.fingerprint(rule.id, None))
    previous = {} if row is None else {
        rules.fingerprint(rule.id, None): rules.Previous(
            rules.fingerprint(rule.id, None), row["status"])}
    fp = _CalendarFacts(today, await _calendar(conn, today), await gulf.season_sets(conn))
    [outcome] = rule.check(rules.Context(
        Snapshot("alyr", now, []), [Location(p["id"], p["name"]) for p in places], previous, now,
        first_party=fp))
    if outcome.state == rules.FAIL:
        evidence = [{"label": e.label, "value": e.value, "where": e.where,
                     "seen_at": now.isoformat(), "source": "alyr"} for e in outcome.evidence]
        if row is None:
            await conn.execute(
                "insert into discovery_findings (fingerprint, rule_id, location_id, kind, "
                "severity, evidence, observed, first_run_id, last_run_id) "
                "values ($1, $2, null, $3, $4, $5, '{}', $6, $6)",
                outcome.fingerprint, rule.id, rule.kind, rule.severity, evidence, run)
            return "open"
        status = row["status"]
        if status == "owner_done":
            new = bool(engine._seasons(evidence) - engine._seasons(row["evidence"]))
        else:
            new = bool(gulf.season_asks(evidence) - gulf.season_asks(row["evidence"]))
        if new or status not in ("skipped", "owner_done"):
            status = "open"
        if status != row["status"] or new:
            await conn.execute(
                "update discovery_findings set status = $2, evidence = $3, last_seen_at = now(), "
                "resolved_run_id = case when $2 = 'open' then null else resolved_run_id end, "
                "updated_at = now() where id = $1", row["id"], status, evidence)
        return status
    if outcome.state == rules.PASS and row is not None and row["status"] == "open":
        status = "owner_done" if answered else "gone"
        await conn.execute(
            "update discovery_findings set status = $2, "
            "resolved_run_id = case when $2 = 'gone' then $3 else resolved_run_id end, "
            "updated_at = now() where id = $1", row["id"], status, run)
        await proposals.promote(conn, now)  # a place among the three asks is free
        return status
    return row["status"] if row is not None else None


@dataclasses.dataclass(frozen=True)
class _CalendarFacts:
    """The part of `FirstPartyFacts` that `season_due` reads."""

    today: date
    seasons: tuple[seasons.Season, ...]
    season_sets: dict


# ── the checks' reasons ─────────────────────────────────────────────────────────────────────

GULF_IDS = frozenset(r.id for r in gulf.GULF_RULES)


def _with_reasons(run):
    async def checks_with_reasons(conn: asyncpg.Connection, caller: Caller, args: dict):
        answer = await run(conn, caller, args)
        kept = await conn.fetchval(
            "select checks from discovery_runs where id = $1",
            UUID(answer["run_id"])) if answer.get("run_id") else None
        entries = [e for e in kept or [] if isinstance(e, dict) and e.get("rule") in GULF_IDS]
        ran = {e["rule"] for e in entries}
        if kept is None:
            ran = set((await pack_store.selection(conn, engine.PACKS)).rule_ids)
        answer["rules"] = [r for r in answer["rules"] if r["id"] not in GULF_IDS or r["id"] in ran]
        why = {(e.get("location"), e["rule"]): e["why"] for e in entries if e.get("why")}
        for row in answer.get("places") or []:
            for rule_id in GULF_IDS & set(row.get("sentences") or {}):
                reason = why.get((row["id"], rule_id))
                if reason and row["checks"].get(rule_id) == rules.NOT_MEASURED:
                    row["sentences"][rule_id] = {
                        f"sentence_{lang}": words_gulf.check_sentence(
                            rule_id, rules.NOT_MEASURED, None, lang, reason)
                        for lang in ("en", "ar")}
        return answer

    return checks_with_reasons


core_actions.REGISTRY["discovery.checks"] = dataclasses.replace(
    core_actions.REGISTRY["discovery.checks"],
    run=_with_reasons(core_actions.REGISTRY["discovery.checks"].run),
)
