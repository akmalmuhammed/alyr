"""The dates of Ramadan and the Eids, recorded by ALYR staff (Discovery 2.0, plan item 1.5).

The back office's door to `season_dates` (migration 0176): what was published in advance
(`expected`), what was officially announced (`announced`), or a correction that takes back what was
recorded (`withdrawn`), each with where it was published and the day it was. Only ALYR staff
(`platform_admin`) reach these. Rows are added and never changed; the audit entry is written in the
same transaction, so a date that cannot be audited is not kept. No business is read or written:
every business's check-up reads the same calendar."""

from datetime import UTC, date, datetime
from typing import Literal
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import BaseModel, ConfigDict, Field

from alyr.core import backoffice
from alyr.core.auth import Staff
from alyr.modules.discovery import seasons
from alyr.routes.admin import _back_office, platform_admin

router = APIRouter(prefix="/api/admin/discovery/seasons", tags=["back office"])
DOHA = ZoneInfo("Asia/Qatar")


class SeasonDateIn(BaseModel):
    model_config = ConfigDict(extra="forbid")
    season: Literal["ramadan", "eid_al_fitr", "eid_al_adha"]
    hijri_year: int = Field(ge=1440, le=1600)
    state: Literal["expected", "announced", "withdrawn"]
    first_day: date | None = None
    # Where it was published: "Qatar News Agency, Ministry of Awqaf statement".
    source: str = Field(min_length=3, max_length=300)
    # The day it was published, announced or taken back.
    announced_on: date


def _view(existing: list) -> dict:
    return {
        "current": [
            {
                "season": one["season"],
                "hijri_year": one["hijri_year"],
                "state": seasons.ANNOUNCED if one[seasons.ANNOUNCED] else seasons.EXPECTED,
                "first_day": (one[seasons.ANNOUNCED] or one[seasons.EXPECTED])[
                    "first_day"].isoformat(),
            }
            for one in seasons.current(existing)
        ],
        "history": [
            {
                "season": r["season"],
                "hijri_year": r["hijri_year"],
                "state": r["state"],
                "first_day": r["first_day"].isoformat() if r["first_day"] else None,
                "source": r["source"],
                "announced_on": r["announced_on"].isoformat(),
                "recorded_at": r["recorded_at"].isoformat(),
            }
            for r in reversed(existing)
        ],
    }


@router.get("")
async def season_dates(request: Request, _: Staff = Depends(platform_admin)) -> dict:
    """What stands now, and everything ever recorded, newest first."""
    async with _back_office(request) as conn:
        return _view(await seasons.rows(conn))


@router.post("")
async def record_season_date(
    body: SeasonDateIn, request: Request, staff: Staff = Depends(platform_admin)
) -> dict:
    today = datetime.now(UTC).astimezone(DOHA).date()
    source = " ".join(body.source.split())
    if len(source) < 3:
        raise HTTPException(status_code=422, detail="say where it was published")
    async with _back_office(request) as conn:
        # Two people recording at once: one after the other, each checked against the other's row.
        await conn.execute("select pg_advisory_xact_lock(hashtext('season_dates'))")
        try:
            seasons.check(await seasons.rows(conn), body.season, body.hijri_year, body.state,
                          body.first_day, body.announced_on, today)
        except seasons.SeasonDateError as error:
            raise HTTPException(
                status_code=422, detail={"code": "bad_season_date", "message": str(error)}
            ) from error
        row = await seasons.add(conn, body.season, body.hijri_year, body.state, body.first_day,
                                source, body.announced_on)
        await backoffice.audit(
            conn, staff, "discovery.season_date", "season", f"{body.season} {body.hijri_year}",
            detail={"id": row, "state": body.state,
                    "first_day": body.first_day.isoformat() if body.first_day else None,
                    "source": source, "announced_on": body.announced_on.isoformat()},
        )
        return _view(await seasons.rows(conn))
