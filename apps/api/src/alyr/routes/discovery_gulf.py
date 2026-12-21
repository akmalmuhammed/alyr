"""The owner's forms of the Gulf checks (Discovery 2.0, plan item 1.5): delivery-app hours and the
hours of a season. A thin layer over `modules/discovery/gulf_actions.py`, apart from
`routes/discovery.py` so the two change on their own. Owner and admin only; the same errors."""

from datetime import date
from uuid import UUID

from fastapi import APIRouter, Depends, Request
from pydantic import Field

from alyr.core.auth import Staff
from alyr.routes.deps import current_staff
from alyr.routes.discovery import Lang, Strict, _act

router = APIRouter(prefix="/api/discovery", tags=["discovery"])


class AppHoursIn(Strict):
    location_id: UUID
    app: str = Field(max_length=20)
    # The day the owner looked at the app.
    looked_on: date
    # The week as the app shows it, all seven days; null: this place no longer uses the app.
    hours: dict | None


class SeasonHoursIn(Strict):
    location_id: UUID
    season: str = Field(max_length=20)
    year: int
    same: bool = False
    hours: dict | None = None
    last_day: date | None = None


@router.get("/app-hours")
async def app_hours(
    request: Request, lang: str | None = Lang, staff: Staff = Depends(current_staff)
):
    return await _act(request, staff, "discovery.app_hours", lang=lang)


@router.post("/app-hours")
async def set_app_hours(
    body: AppHoursIn, request: Request, lang: str | None = Lang,
    staff: Staff = Depends(current_staff),
):
    return await _act(
        request, staff, "discovery.set_app_hours", location_id=body.location_id, app=body.app,
        looked_on=body.looked_on, hours=body.hours, lang=lang,
    )


@router.get("/seasons")
async def seasons(
    request: Request, lang: str | None = Lang, staff: Staff = Depends(current_staff)
):
    return await _act(request, staff, "discovery.seasons", lang=lang)


@router.post("/season-hours")
async def set_season_hours(
    body: SeasonHoursIn, request: Request, lang: str | None = Lang,
    staff: Staff = Depends(current_staff),
):
    return await _act(
        request, staff, "discovery.set_season_hours", location_id=body.location_id,
        season=body.season, year=body.year, same=body.same, hours=body.hours,
        last_day=body.last_day, lang=lang,
    )
