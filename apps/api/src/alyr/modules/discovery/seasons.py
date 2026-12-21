"""When Ramadan, the two Eids and Qatar National Day start (Discovery 2.0, plan item 1.5).

**ALYR never computes a date.** A season's date is one ALYR staff recorded in the back office
(`season_dates`, migration 0176): a date published in advance (`expected`) or the official
announcement (`announced`), each with where it was published and the day it was. Nothing on record
means ALYR cannot tell, and a rule that needs the date is "not measured". National Day is the one
date that does not move: 18 December.

When an owner is asked about the hours of a season (DECISIONS 14): Ramadan four weeks before the
expected start and again on the official announcement; an Eid on its announcement only; National
Day three weeks before.

Whether a day is inside a season needs the announced start, not the expected one (`standing`). An
Islamic month is 29 or 30 days, so from an announced start the first 29 days are Ramadan; the 30th
is only when the announced Eid al-Fitr says so, and until then it is unknown.
"""

from collections.abc import Iterable
from dataclasses import dataclass
from datetime import date, timedelta

import asyncpg

RAMADAN, EID_AL_FITR, EID_AL_ADHA, NATIONAL_DAY = (
    "ramadan", "eid_al_fitr", "eid_al_adha", "national_day")
# The seasons whose dates are recorded, never computed.
RECORDED = (RAMADAN, EID_AL_FITR, EID_AL_ADHA)
KEYS = (*RECORDED, NATIONAL_DAY)
EXPECTED, ANNOUNCED, FIXED, WITHDRAWN = "expected", "announced", "fixed", "withdrawn"
# How many days before its expected day a season is asked about; None: on the announcement only.
LEAD_DAYS: dict[str, int | None] = {
    RAMADAN: 28, EID_AL_FITR: None, EID_AL_ADHA: None, NATIONAL_DAY: 21}
# Seasons whose hours replace the usual week while they last. The others are a few special days.
WHOLE_SEASON = (RAMADAN,)
# An Eid's hours are the owner's own days: they say the last one, at most this many days in.
EIDS = (EID_AL_FITR, EID_AL_ADHA)
EID_MAX_DAYS = 14
SURE_DAYS, MOST_DAYS = 29, 30  # an Islamic month
# How far an announced start may be from the date published in advance.
SLACK = timedelta(days=2)

BEFORE, IN, AFTER, UNKNOWN = "before", "in", "after", "unknown"


@dataclass(frozen=True)
class Season:
    """One season of one year. `expected` is the first day as published in advance (or the
    announced one when no date was published before it); `announced` the day the official date was
    announced and `confirmed` the official first day, when it was.

    `lead_days`: ask this many days before the expected day; `None`: ask only on announcement.
    `fixed`: the date does not move (National Day). `year` is the Hijri year, or the calendar year
    of National Day."""

    key: str
    expected: date
    lead_days: int | None
    fixed: bool = False
    announced: date | None = None
    confirmed: date | None = None
    year: int = 0

    @property
    def start(self) -> date:
        return self.confirmed or self.expected

    def due(self, today: date) -> bool:
        return self.stage(today) is not None

    def stage(self, today: date) -> str | None:
        """Why the owner is asked today: `announced`, `expected`, `fixed`, or None (not asked)."""
        if self.announced is not None and self.announced <= today <= self.start:
            return ANNOUNCED
        if self.lead_days is None:
            return None
        if self.expected - timedelta(days=self.lead_days) <= today <= self.start:
            return FIXED if self.fixed else EXPECTED
        return None

    def state(self) -> str:
        if self.fixed:
            return FIXED
        return ANNOUNCED if self.announced is not None else EXPECTED


def national_days(today: date) -> tuple[Season, ...]:
    """Qatar National Day of this year and the next: 18 December, a date set by law."""
    return tuple(
        Season(NATIONAL_DAY, date(year, 12, 18), LEAD_DAYS[NATIONAL_DAY], True, year=year)
        for year in (today.year, today.year + 1)
    )


# ── what is on record ───────────────────────────────────────────────────────────────────────


def current(rows: Iterable) -> list[dict]:
    """The rows of `season_dates`, oldest first, as what stands now per season and year:
    `{season, hijri_year, expected, announced}`, each the last row of that state since the last
    withdrawal (or None). A season and year with nothing left is not in the list."""
    found: dict[tuple[str, int], dict] = {}
    for row in rows:
        one = found.setdefault(
            (row["season"], row["hijri_year"]), {EXPECTED: None, ANNOUNCED: None})
        if row["state"] == WITHDRAWN:
            one[EXPECTED] = one[ANNOUNCED] = None
        else:
            one[row["state"]] = row
    return [
        {"season": season, "hijri_year": year} | one
        for (season, year), one in found.items() if one[EXPECTED] or one[ANNOUNCED]
    ]


def of_record(one: dict) -> Season:
    expected, announced = one[EXPECTED], one[ANNOUNCED]
    return Season(
        one["season"], (expected or announced)["first_day"], LEAD_DAYS[one["season"]], False,
        announced["announced_on"] if announced else None,
        announced["first_day"] if announced else None,
        one["hijri_year"],
    )


async def rows(conn: asyncpg.Connection) -> list[asyncpg.Record]:
    """Everything ever recorded, oldest first. `season_dates` is shared by every business and holds
    none of them."""
    return await conn.fetch(
        "select id, season, hijri_year, state, first_day, source, announced_on, recorded_at "
        "from season_dates order by id")


async def recorded(conn: asyncpg.Connection) -> tuple[Season, ...]:
    """Every season on record, soonest first."""
    return tuple(sorted(
        (of_record(one) for one in current(await rows(conn))), key=lambda s: s.start))


async def add(
    conn: asyncpg.Connection, season: str, hijri_year: int, state: str, first_day: date | None,
    source: str, announced_on: date,
) -> int:
    """One row, by ALYR staff on a back-office connection (row-level security refuses any
    other)."""
    return await conn.fetchval(
        "insert into season_dates (season, hijri_year, state, first_day, source, announced_on) "
        "values ($1, $2, $3, $4, $5, $6) returning id",
        season, hijri_year, state, first_day, source, announced_on,
    )


class SeasonDateError(Exception):
    """A date that cannot be recorded; the message is plain and safe to show to staff."""


def check(
    existing: list, season: str, hijri_year: int, state: str, first_day: date | None,
    announced_on: date, today: date,
) -> None:
    """Refuse what would put a wrong date on record: a day that has not happened as the day it was
    announced, an announcement after the day it announces, an expected date over an announced one,
    a withdrawal of nothing, and a date that cannot belong to that year of that season."""
    if announced_on > today:
        raise SeasonDateError("the day it was announced has not happened yet")
    stands = {(o["season"], o["hijri_year"]): o for o in current(existing)}
    here = stands.get((season, hijri_year))
    if state == WITHDRAWN:
        if first_day is not None:
            raise SeasonDateError("a withdrawal has no first day")
        if here is None:
            raise SeasonDateError("nothing is on record for that season and year")
        return
    if first_day is None:
        raise SeasonDateError("give the first day")
    if state == ANNOUNCED and announced_on > first_day:
        raise SeasonDateError("an announcement is not after the day it announces")
    if state == EXPECTED and here is not None and here[ANNOUNCED] is not None:
        raise SeasonDateError("the official date is on record: withdraw it first if it was wrong")
    # A Hijri year is 354 or 355 days, so the same season of another year is about that far away
    # per year: a slip in the year or the date is caught here.
    for (other, year), one in stands.items():
        if other != season or year == hijri_year:
            continue
        theirs = (one[ANNOUNCED] or one[EXPECTED])["first_day"]
        years = hijri_year - year
        per_year = (first_day - theirs).days / years
        if not 345 <= per_year <= 365:
            raise SeasonDateError(
                f"{first_day.isoformat()} does not fit: {season} {year} is on record as "
                f"{theirs.isoformat()}")


# ── inside a season or not ──────────────────────────────────────────────────────────────────


def standing(
    season: Season, seasons: Iterable[Season], today: date, last_day: date | None = None
) -> str:
    """Whether `today` is before, in or after a season, or `unknown` when what is on record cannot
    tell. `last_day` is the owner's own last day of their Eid hours."""
    if season.fixed:
        return BEFORE if today < season.start else IN if today == season.start else AFTER
    whole = season.key in WHOLE_SEASON
    if season.announced is None:
        if today < season.expected - SLACK:
            return BEFORE
        # The season is over once its longest run from the expected day has passed, slack and all.
        days = timedelta(days=MOST_DAYS) if whole else (
            max(last_day or season.expected, season.expected) - season.expected
            + timedelta(days=1))
        return UNKNOWN if today < season.expected + days + SLACK else AFTER
    first = season.start
    if today < first:
        return BEFORE
    if not whole:
        return IN if today <= (last_day or first) else AFTER
    ended = next((s.confirmed for s in seasons if s.key == EID_AL_FITR
                  and s.year == season.year and s.confirmed is not None), None)
    if ended is not None:
        return IN if today < ended else AFTER
    day = (today - first).days  # 0 is the first day
    return IN if day < SURE_DAYS else UNKNOWN if day < MOST_DAYS else AFTER
