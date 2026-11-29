"""Gulf checks: delivery-app hours and the hours of a season (Discovery 2.0, plan item 1.5).

Two things only the owner can tell ALYR, each kept append-only for the place it is about
(migration 0176, row-level security):

* **Delivery-app hours** (`discovery_app_hours`): the hours the owner saw on a delivery app, with
  the day they looked. ALYR never opens or reads those apps and never says it did: the evidence says
  "You recorded this on <date>", and a record older than 30 days is "not measured".
* **Season hours** (`discovery_season_hours`): the hours the owner confirmed for Ramadan, an Eid or
  National Day, or that they stay the same.

Two rules read them, both the owner's, neither ever a proposal (`rules.PROPOSES` has neither):

* `app_hours`: the hours on each app are the hours the owner confirmed and, where it was measured,
  the listing's. A difference says the exact hours to type, and where.
* `season_hours`: while a season with confirmed hours lasts, the listing shows those; before and
  after it, the usual ones. Weight 0 in the score, like `season_due`.

**Hours in force** (`in_force`) is the one answer to "which hours are right on this day": the
season's set while it lasts, the usual hours otherwise, and "cannot tell" when the recorded dates
do not say. Ramadan's hours replace the usual week; an Eid's and National Day's are special days,
compared on those weekdays only.

The rules are pure: they read `Context.first_party` (`firstparty.first_party_facts` loads what they
need) and the snapshot. Words are in `words_gulf.py`; the actions in `gulf_actions.py`.
"""

import re
from collections.abc import Iterable, Mapping
from dataclasses import dataclass, replace
from datetime import UTC, date, datetime, timedelta
from uuid import UUID
from zoneinfo import ZoneInfo

import asyncpg

from alyr.modules.discovery import seasons
from alyr.modules.discovery.connectors import places as places_read
from alyr.modules.discovery.connectors.base import DAYS, WEEK, Hours, hours_from_json
from alyr.modules.discovery.errors import DiscoveryError
from alyr.modules.discovery.rules import (
    FAIL,
    NOT_MEASURED,
    PASS,
    Context,
    Evidence,
    Outcome,
    Rule,
    open_days,
)

# The apps an owner can record, in the order the form shows them. Plain names only.
APPS = ("talabat", "snoonu", "keeta", "other")
# A record older than this says nothing about today.
FRESH_DAYS = 30

APP_RULE, SEASON_RULE = "app_hours", "season_hours"
OWNER_RECORDED, CALENDAR = "owner_recorded", "alyr_calendar"


# ── a week of hours ─────────────────────────────────────────────────────────────────────────

_TIME = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def week(value: object, days: frozenset[str] | None = None) -> dict:
    """Seven days (or just `days`, the few an Eid or National Day is about, which may all be
    closed), each `[open, close]` or null, in its one plain shape, or a 422. Unlike the usual
    hours (`facts.validate`) a closing time may be past midnight (18:00 to 02:00): Ramadan's and a
    kitchen's often are. Midnight is kept as 24:00, the way the listing's is."""
    if not isinstance(value, dict) or set(value) != (set(WEEK) if days is None else days):
        raise DiscoveryError("bad_week" if days is None else "bad_days")
    out: dict = {}
    for day in (d for d in WEEK if d in value):
        span = value[day]
        if span is None:
            out[day] = None
            continue
        if not (isinstance(span, (list, tuple)) and len(span) == 2
                and all(isinstance(t, str) for t in span)):
            raise DiscoveryError("bad_week")
        opens, closes = span
        closes = "24:00" if closes == "00:00" else closes
        if not _TIME.match(opens) or not (_TIME.match(closes) or closes == "24:00") or (
                opens == closes):
            raise DiscoveryError("bad_week")
        out[day] = [opens, closes]
    if days is None and not any(out.values()):
        raise DiscoveryError("bad_week")
    return out


def _span(span: tuple[str, str] | None) -> tuple[str, str] | None:
    """One span for comparing: a day that ends at 23:59, 24:00 or 00:00 ends at midnight."""
    if not span:
        return None
    opens, closes = span
    return opens, "24:00" if closes in ("23:59", "00:00") else closes


def differ(a: Hours | None, b: Hours | None, days: frozenset[str] | None = None) -> list[str]:
    """The weekdays two weeks differ on (of `days` only, when given)."""
    one, two = open_days(a), open_days(b)
    return [d for d in DAYS if (days is None or d in days)
            and _span(one.get(d)) != _span(two.get(d))]


def pack(hours: Hours | None, only: Iterable[str] | None = None) -> str:
    """A week as plain text inside an evidence marker (`unpack` reads it back):
    "sat=07:00-22:00,...,fri=x". `only`: the few days a special set is about, no others."""
    days = open_days(hours)
    named = WEEK if only is None else [d for d in WEEK if d in only]
    return ",".join(f"{d}={'-'.join(days[d]) if d in days else 'x'}" for d in named)


def unpack(text: str) -> Hours:
    out: Hours = {}
    for part in text.split(","):
        day, _, span = part.partition("=")
        if day not in WEEK:
            raise ValueError(text)
        out[day] = None if span == "x" else tuple(span.split("-", 1))  # type: ignore[assignment]
    return out


def week_text(hours: Hours | None, only: Iterable[str] | None = None) -> str:
    return f"~fp_week:{pack(hours, only)}"


# ── what the owner recorded ─────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class AppHours:
    """The last thing the owner recorded about one place on one app."""

    app: str
    hours: Hours
    looked_on: date

    def old(self, today: date) -> bool:
        return (today - self.looked_on).days > FRESH_DAYS


@dataclass(frozen=True)
class SeasonSet:
    """What the owner confirmed for one place in one season. `hours` None: they stay the same."""

    season: str
    year: int
    hours: Hours | None
    first_day: date
    last_day: date | None
    stage: str  # expected, announced or fixed: what the date was when they confirmed
    confirmed_on: datetime | None = None
    confirmed_name: str = ""


async def app_hours(conn: asyncpg.Connection) -> dict[UUID, tuple[AppHours, ...]]:
    """place id -> its apps, from the last row of each. An app no longer used is not there."""
    rows = await conn.fetch(
        "select distinct on (location_id, app) location_id, app, hours, looked_on "
        "from discovery_app_hours order by location_id, app, id desc")
    found: dict[UUID, list[AppHours]] = {}
    for r in rows:
        if r["hours"] is not None:
            found.setdefault(r["location_id"], []).append(
                AppHours(r["app"], hours_from_json(r["hours"]), r["looked_on"]))
    return {p: tuple(sorted(apps, key=lambda a: APPS.index(a.app))) for p, apps in found.items()}


async def season_sets(
    conn: asyncpg.Connection, location_ids: list[UUID] | None = None
) -> dict[UUID, tuple[SeasonSet, ...]]:
    """place id -> what was confirmed for it, the last row of each season and year."""
    rows = await conn.fetch(
        "select distinct on (location_id, season, year) location_id, season, year, hours, "
        "first_day, last_day, asked_at_stage, confirmed_at, confirmed_name "
        "from discovery_season_hours where ($1::uuid[] is null or location_id = any($1)) "
        "order by location_id, season, year, id desc", location_ids)
    found: dict[UUID, list[SeasonSet]] = {}
    for r in rows:
        found.setdefault(r["location_id"], []).append(SeasonSet(
            r["season"], r["year"], hours_from_json(r["hours"]) if r["hours"] else None,
            r["first_day"], r["last_day"], r["asked_at_stage"], r["confirmed_at"],
            r["confirmed_name"]))
    return {p: tuple(sets) for p, sets in found.items()}


# ── the hours in force ──────────────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class InForce:
    """The hours a place keeps on one day. `known` False: the recorded dates cannot tell which.
    `season` None: the usual hours. `days`: the weekdays a special set is about (None: all)."""

    hours: Hours | None
    season: seasons.Season | None = None
    known: bool = True
    days: frozenset[str] | None = None

    @property
    def said(self) -> bool:
        """Somebody confirmed hours to compare with; on special days, closed is an answer too."""
        return bool(self.hours) and (self.days is not None or bool(open_days(self.hours)))

    @property
    def key(self) -> tuple:
        return (self.season.key, self.season.year) if self.season else ()


def _weekday(day: date) -> str:
    return DAYS[(day.weekday() + 1) % 7]


def special_days(season: seasons.Season, last_day: date | None) -> frozenset[str]:
    """The weekdays an Eid's or National Day's own days fall on."""
    last = season.start if season.fixed else (last_day or season.start)
    count = min((last - season.start).days, 6)
    return frozenset(_weekday(season.start + timedelta(days=n)) for n in range(count + 1))


def in_force(
    usual: Hours | None, sets: Iterable[SeasonSet], calendar: Iterable[seasons.Season],
    day: date, special: bool = True,
) -> InForce:
    """The hours in force on `day`: a season's confirmed set while the season lasts, else the usual
    ones. A season whose hours stay the same changes nothing. `special` False leaves out the few
    special days of an Eid and National Day (they never replace a listing's weekly hours)."""
    calendar = tuple(calendar)
    by_key = {(s.key, s.year): s for s in calendar}
    found: InForce | None = None
    for chosen in sets:
        season = by_key.get((chosen.season, chosen.year))
        whole = chosen.season in seasons.WHOLE_SEASON
        if chosen.hours is None or (not whole and not special):
            continue
        if season is None:
            # The date it was confirmed for is no longer on record (withdrawn): near that date,
            # nobody can tell; long after it, it is over.
            if abs((day - chosen.first_day).days) <= seasons.MOST_DAYS + seasons.SLACK.days:
                return InForce(None, known=False)
            continue
        state = seasons.standing(season, calendar, day, chosen.last_day)
        if state == seasons.UNKNOWN:
            return InForce(None, season, known=False)
        if state == seasons.IN and (found is None or found.days is None):
            # The weekdays it was written for: a start that moved by a day may leave one out.
            days = None if whole else special_days(season, chosen.last_day) & set(chosen.hours)
            if days is not None and not days:
                return InForce(None, season, known=False)
            found = InForce(chosen.hours, season, days=days)
    return found or InForce(usual)


def _facts(ctx: Context):
    return getattr(ctx, "first_party", None)


def place_in_force(fp, location_id: UUID, day: date, special: bool = True) -> InForce:
    return in_force(fp.confirmed_hours.get(location_id), fp.season_sets.get(location_id, ()),
                    fp.seasons, day, special)


# ── app_hours ───────────────────────────────────────────────────────────────────────────────


def app_marker(record: AppHours) -> str:
    return f"~fp_app:{record.app}:{record.looked_on.isoformat()}:{pack(record.hours)}"


def _why(rule_id: str, location_id: UUID | None, reason: str) -> Outcome:
    """Not measured, with the reason (kept with the run, `engine._checks`)."""
    return Outcome(rule_id, location_id, NOT_MEASURED, (Evidence("why", reason, "business"),))


def _website_differs(hours: Hours, web) -> bool:
    """The website's hours were measured and are not these: `hours_conflict`'s finding."""
    return bool(web is not None and web.reachable is not False and open_days(web.hours)
                and differ(hours, web.hours))


def _app_outcome(loc, fp, place) -> Outcome:
    today = fp.today
    records = fp.app_hours.get(loc.id, ())
    if not records:
        return _why(APP_RULE, loc.id, "none_recorded")
    now = place_in_force(fp, loc.id, today)
    if not now.known:
        return _why(APP_RULE, loc.id, "season_unknown")
    if not now.said:
        return _why(APP_RULE, loc.id, "hours_not_confirmed")
    fresh, reasons = [], []
    for record in records:
        if record.old(today):
            reasons.append("old")
            continue
        then = place_in_force(fp, loc.id, record.looked_on)
        if not then.known or then.key != now.key:
            reasons.append("other_season")  # looked at under other hours: says nothing about now
            continue
        fresh.append(record)
    listing = place.listing if place is not None and place.listing.found else None
    shown = listing.hours if listing is not None and open_days(listing.hours) else None
    web = place.website if place is not None else None
    if now.season is not None or (shown and _website_differs(shown, web)):
        shown = None  # one problem, one finding: `season_hours` or `hours_conflict` has it
    evidence: list[Evidence] = []
    listing_differs = False
    for record in fresh:
        if differ(record.hours, now.hours, now.days):
            evidence.append(Evidence("fp_app_shown", app_marker(record), OWNER_RECORDED))
        if shown and differ(shown, record.hours) and differ(shown, now.hours):
            listing_differs = True
    if listing_differs:
        evidence.append(Evidence("listing_hours", week_text(shown), "listing"))
        evidence += [Evidence("fp_app_shown", app_marker(r), OWNER_RECORDED) for r in fresh
                     if not differ(r.hours, now.hours, now.days)]
    if evidence:
        evidence.append(Evidence("fp_hours_to_type", week_text(now.hours, now.days), "business"))
        return Outcome(APP_RULE, loc.id, FAIL, tuple(evidence))
    if reasons:
        return _why(APP_RULE, loc.id, "old" if "old" in reasons else reasons[0])
    return Outcome(APP_RULE, loc.id, PASS)


def _app_hours(ctx: Context) -> list[Outcome]:
    fp = _facts(ctx)
    if fp is None:
        return [Outcome(APP_RULE, loc.id, NOT_MEASURED) for loc in ctx.locations]
    return [_app_outcome(loc, fp, ctx.snapshot.of(loc.id)) for loc in ctx.locations]


# ── season_hours ────────────────────────────────────────────────────────────────────────────


def _season_outcome(loc, fp, place) -> Outcome:
    sets = [s for s in fp.season_sets.get(loc.id, ()) if s.hours is not None]
    if not sets:
        return _why(SEASON_RULE, loc.id, "no_season_hours")
    now = place_in_force(fp, loc.id, fp.today)
    if not now.known:
        return _why(SEASON_RULE, loc.id, "season_unknown")
    if not now.said:
        return _why(SEASON_RULE, loc.id, "hours_not_confirmed")
    listing = place.listing if place is not None and place.listing.found else None
    if listing is None or not open_days(listing.hours):
        return Outcome(SEASON_RULE, loc.id, NOT_MEASURED)  # `hours_missing` says so
    if now.days is not None and places_read.is_google(listing, "listing_hours"):
        # A few special days are set apart from Google's weekly hours, which is all this read sees.
        return _why(SEASON_RULE, loc.id, "special_days")
    if not differ(listing.hours, now.hours, now.days):
        return Outcome(SEASON_RULE, loc.id, PASS)
    if now.season is None and _website_differs(listing.hours, place.website):
        return Outcome(SEASON_RULE, loc.id, NOT_MEASURED)  # one problem: `hours_conflict` has it
    name = now.season.key if now.season else "usual"
    return Outcome(SEASON_RULE, loc.id, FAIL, (
        Evidence("listing_hours", week_text(listing.hours), "listing"),
        Evidence("fp_season_now", f"~fp_now:{name}", CALENDAR),
        Evidence("fp_hours_to_type", week_text(now.hours, now.days), "business"),
    ))


def _season_hours(ctx: Context) -> list[Outcome]:
    fp = _facts(ctx)
    if fp is None:
        return [Outcome(SEASON_RULE, loc.id, NOT_MEASURED) for loc in ctx.locations]
    return [_season_outcome(loc, fp, ctx.snapshot.of(loc.id)) for loc in ctx.locations]


# `season_hours` has weight 0: the calendar decides when it is asked, and the score of every shop
# must not move with the calendar.
GULF_RULES: tuple[Rule, ...] = (
    Rule(APP_RULE, "presence", "owner", "medium", 1, _app_hours),
    Rule(SEASON_RULE, "presence", "owner", "medium", 0, _season_hours),
)


# ── season_due: which seasons still need the owner's answer ─────────────────────────────────


def answered(season: seasons.Season, places: Iterable[UUID],
             sets: Mapping[UUID, tuple[SeasonSet, ...]]) -> bool:
    """Every place has an answer for this season. Like the owner's word ("My hours are set"), it
    stands for the season: an announcement that moves the date moves the hours with it."""
    def one(place: UUID) -> bool:
        return any((s.season, s.year) == (season.key, season.year) for s in sets.get(place, ()))

    places = list(places)
    return bool(places) and all(one(p) for p in places)


def season_asks(evidence) -> set[tuple[str, str, str]]:
    """What a `season_due` finding's stored evidence asks: (season, year, expected or announced).
    One the owner set aside asks again only for something not in here."""
    out = set()
    for item in evidence or []:
        parts = str(item.get("value", "")).split(":")
        if parts[0] == "~fp_season" and len(parts) == 4:
            out.add((parts[1], parts[2][:4], parts[3]))
    return out


# ── evidence that did not come from the check-up's source ───────────────────────────────────


def own_evidence(evidence: Evidence, now: datetime) -> tuple[str, str] | None:
    """`(seen_at, source)` of evidence that is the owner's own record (dated the day they looked,
    noon in Doha, shown as a day) or ALYR's calendar; None for everything else."""
    if evidence.where == OWNER_RECORDED and evidence.value.startswith("~fp_app:"):
        day = evidence.value.split(":", 3)[2]
        return f"{day}T12:00:00+03:00", "owner"
    if evidence.where == CALENDAR:
        return now.isoformat(), "alyr"
    return None


# ── the hours a proposal may use ────────────────────────────────────────────────────────────


async def _calendar(conn: asyncpg.Connection, now: datetime) -> tuple[date, tuple]:
    """Today on the shop's clock, and every season on record."""
    zone = await conn.fetchval(
        "select timezone from tenants "
        "where id = nullif(current_setting('app.tenant_id', true), '')::uuid")
    today = now.astimezone(ZoneInfo(zone or "Asia/Qatar")).date()
    return today, seasons.national_days(today) + await seasons.recorded(conn)


async def in_season(
    conn: asyncpg.Connection, location_id: UUID, now: datetime | None = None
) -> bool:
    """Whether a season's own hours stand for this place today (or nobody can tell)."""
    today, calendar = await _calendar(conn, now or datetime.now(UTC))
    sets = (await season_sets(conn, [location_id])).get(location_id, ())
    force = in_force(None, sets, calendar, today, special=False)
    return not force.known or force.season is not None


async def facts_in_force(conn: asyncpg.Connection, found: dict, now: datetime) -> dict:
    """The facts a proposal's "after" is read from (`facts.load`), with the hours in force today:
    during Ramadan a place with confirmed Ramadan hours has those, so no proposal ever puts the
    usual hours back in the middle of it; on a day the recorded dates cannot tell, it has none, so
    no hours proposal is made. Special days (an Eid, National Day) never change a weekly value."""
    with_hours = [place for place, key in found if key == "hours"]
    if not with_hours:
        return found
    sets = await season_sets(conn, with_hours)
    if not any(s.hours for group in sets.values() for s in group):
        return found
    today, calendar = await _calendar(conn, now)
    out = dict(found)
    for place in with_hours:
        fact = found[(place, "hours")]
        force = in_force(fact.value, sets.get(place, ()), calendar, today, special=False)
        if not force.known:
            del out[(place, "hours")]
        elif force.season is not None:
            out[(place, "hours")] = replace(
                fact, value={d: list(force.hours[d]) if force.hours.get(d) else None
                             for d in WEEK})
    return out
