"""The checks each family of business has of its own (Discovery 2.0, plan item 1.4).

The core asks what every business is asked; a family asks what its own customers look for: a menu
and an order link (food), a booking link with the services and the people (appointments), where it
goes and when (home services), a catalogue (retail), a way to enquire (stays, schools, online), and
delivery or returns information (online). Which family has which is data (`data.py`); this file is
what each check looks at.

* **Evidence, and where it comes from.** What the business's own website shows: its pages as
  `connectors/website.py` looked at them (`PlaceSnapshot.pages`), or, for hours, a phone number or a
  WhatsApp link, also what ALYR staff recorded. What the shop has: its own records in ALYR
  (`family_facts`, read in the business's own connection), and hours only as a person confirmed
  them.
* **No source, no answer.** A check whose source is missing is `not_measured`: it is never a
  difference and never in the counts. Nothing is set against a thing the shop does not have in ALYR.
* **"There is none" is said carefully.** One exact address (the shop's own ALYR page) is looked for
  on the pages that were looked at; anything wider (a menu, a catalogue, a name) is said to be
  missing only when every page of the site was looked at and the site is not built by script.
* **One problem, one finding.** A missing link to the shop's own page is the order link's or the
  booking link's finding; hours that differ between Google and the website are `hours_conflict`'s.
* **The owner's step.** Every one of these is the owner's: ALYR does not write to a website
  (DECISIONS #8, #370), so none of them has a proposal.

Words: `words_family.py`.
"""

import logging
from dataclasses import dataclass, replace

import asyncpg

from alyr.modules.discovery import firstparty
from alyr.modules.discovery.connectors.site_pages import SitePages
from alyr.modules.discovery.rules import (
    FAIL,
    NOT_MEASURED,
    PASS,
    Context,
    Evidence,
    Outcome,
    Rule,
    hours_text,
    open_days,
)

log = logging.getLogger("alyr.discovery")

# A list of one name is not looked for: one name written another way on the site would read as a
# difference. With two or more, none of them being there says the list is not.
MIN_NAMES = 2


# ── what the shop has in ALYR ─────────────────────────────────────────────────────────────


@dataclass(frozen=True)
class FamilyFacts:
    """What the family checks set the website against. `None`: the shop does not have it in ALYR.
    Names are the shop's own (services, people who take bookings, delivery areas), never a
    customer's; they are looked for and counted, and no evidence quotes one."""

    booking_page: str | None = None  # a page with at least one service on it
    order_page: str | None = None  # a page with at least one item on it
    services: tuple[tuple[str, str], ...] | None = None
    staff: tuple[tuple[str, str], ...] | None = None
    areas: tuple[tuple[str, str], ...] | None = None


async def _names(conn: asyncpg.Connection, sql: str) -> tuple[tuple[str, str], ...]:
    return tuple((r["name"] or "", r["name_ar"] or "") for r in await conn.fetch(sql))


async def family_facts(conn: asyncpg.Connection, fp: firstparty.FirstPartyFacts) -> FamilyFacts:
    """Read in the business's own connection (row-level security on every table here), after
    `first_party_facts`, whose links say which of the shop's ALYR pages exist."""
    services = staff = areas = order_page = None
    if fp.links.booking:
        services = await _names(
            conn, "select name, name_ar from services where active order by sort, created_at")
        staff = await _names(
            conn, "select name, name_ar from booking_resources where active and kind = 'person' "
            "order by sort, created_at")
    if fp.links.order:
        if await conn.fetchval("select exists (select 1 from items where status = 'live')"):
            order_page = fp.links.order
        # Areas count while the shop delivers: it typed them and its order page offers them.
        if await conn.fetchval(
                "select exists (select 1 from delivery_settings where delivery_enabled) and exists "
                "(select 1 from shop_features where key = 'delivery_fees' and enabled)"):
            areas = await _names(
                conn, "select name, name_ar from delivery_zones where archived_at is null "
                "order by sort, created_at")
    return FamilyFacts(
        fp.links.booking if services else None, order_page, services or None, staff or None,
        areas or None,
    )


async def with_family(conn: asyncpg.Connection, fp):
    """The first-party facts with the family's added. A failed read leaves the family checks "not
    measured" and the first-party ones as they were."""
    if not isinstance(fp, firstparty.FirstPartyFacts):
        return fp
    try:
        async with conn.transaction():
            return replace(fp, family=await family_facts(conn, fp))
    except Exception:  # noqa: BLE001 - a missing input is "not measured", not a failed check-up
        log.exception("discovery family facts failed for %s", fp.tenant_id)
        return fp


# ── reading what was seen ─────────────────────────────────────────────────────────────────


def _facts(ctx: Context) -> FamilyFacts | None:
    return getattr(ctx.first_party, "family", None)


def _per_place(rule_id: str, decide):
    """`decide(ctx, location, place, facts)` answers (state, evidence) or None: not measured."""

    def check(ctx: Context) -> list[Outcome]:
        out = []
        for location, place in ctx.places():
            found = decide(ctx, location, place, _facts(ctx)) if place is not None else None
            state, evidence = found or (NOT_MEASURED, ())
            out.append(Outcome(rule_id, location.id, state, tuple(evidence)))
        return out

    return check


def _links_to(pages: SitePages, page: str, own: str) -> bool:
    if pages.stands_for is not None:
        return own in pages.stands_for
    return any(firstparty.same_page(link, page) for link in pages.links)


def _names_on(pages: SitePages, names, own: str) -> tuple[int, int]:
    if pages.stands_for is not None:
        return (len(names) if own in pages.stands_for else 0), len(names)
    return pages.names(names)


def _looked(pages: SitePages) -> Evidence:
    return Evidence("fam_pages_seen", str(pages.pages_read), "site_pages")


def _own_page(pages: SitePages | None, page: str | None, kind: str):
    """The shop's own ALYR page is linked from its website."""
    if pages is None or page is None:
        return None
    if _links_to(pages, page, kind):
        return PASS, ()
    if not pages.measured:
        return None
    return FAIL, (Evidence(f"fam_{kind}_link", "~fam_missing", "site_pages"), _looked(pages),
                  Evidence(f"fp_expected_{kind}", page, "alyr_pages"))


def _kind_of_page(pages: SitePages, kind: str, label: str):
    """A page of a kind is linked; "there is none" only of a whole site that never says the word."""
    if kind in pages.kinds:
        return PASS, ()
    if not pages.whole or kind in pages.words:
        return None
    return FAIL, (Evidence(label, "~fam_missing", "site_pages"), _looked(pages))


# ── food ──────────────────────────────────────────────────────────────────────────────────


def _order_link(ctx, location, place, facts):
    return _own_page(place.pages, facts and facts.order_page, "order")


def _menu_link(ctx, location, place, facts):
    pages = place.pages
    if pages is None:
        return None
    if facts is not None and facts.order_page:
        # The ALYR order page is the menu too. When it is not linked, that is `order_link`'s
        # finding and the same one link answers both.
        if "menu" in pages.kinds or _links_to(pages, facts.order_page, "order"):
            return PASS, ()
        return None
    return _kind_of_page(pages, "menu", "fam_menu_link")


# ── appointments ──────────────────────────────────────────────────────────────────────────


def _booking_link(ctx, location, place, facts):
    return _own_page(place.pages, facts and facts.booking_page, "booking")


def _names_shown(which: str):
    def decide(ctx, location, place, facts):
        pages, names = place.pages, getattr(facts, which, None)
        if pages is None or not names or len(names) < MIN_NAMES:
            return None
        found, asked = _names_on(pages, names, which)
        if found:
            return PASS, ()
        if asked < MIN_NAMES or not pages.whole:
            return None
        return FAIL, (Evidence(f"fam_{which}_shown", f"~of:0:{asked}", "site_pages"),
                      _looked(pages))

    return decide


# ── home services ─────────────────────────────────────────────────────────────────────────


def _callout_hours(ctx, location, place, facts):
    confirmed = getattr(ctx.first_party, "confirmed_hours", {}).get(location.id)
    web, listing = place.website, place.listing if place.listing.found else None
    if not open_days(confirmed) or web is None or web.reachable is False or web.hours is None:
        return None
    mine, shown = open_days(confirmed), open_days(web.hours)
    if shown == mine:
        return PASS, ()
    if shown and listing is not None and open_days(listing.hours) not in ({}, shown):
        return None  # Google and the website differ: `hours_conflict`'s finding
    return FAIL, (Evidence("website_hours", hours_text(web.hours), "website"),
                  Evidence("fp_confirmed_hours", hours_text(confirmed), "business"))


# ── retail ────────────────────────────────────────────────────────────────────────────────


def _catalogue_link(ctx, location, place, facts):
    pages, page = place.pages, facts and facts.order_page
    if pages is None or not page:
        return None
    if "catalogue" in pages.kinds or _links_to(pages, page, "order"):
        return PASS, ()
    if not pages.whole or "catalogue" in pages.words:
        return None
    return FAIL, (Evidence("fam_catalogue_link", "~fam_missing", "site_pages"), _looked(pages),
                  Evidence("fp_expected_order", page, "alyr_pages"))


# ── stays, schools, online ────────────────────────────────────────────────────────────────


def _enquiry_route(ctx, location, place, facts):
    pages, web = place.pages, place.website
    if web is not None and web.reachable is False:
        return None
    if (pages is not None and pages.routes) or (
            web is not None and (web.phone or web.whatsapp_link)):
        return PASS, ()
    if pages is None or not pages.whole or web is None or web.phone is None or (
            web.whatsapp_link is None):
        return None
    return FAIL, (Evidence("fam_enquiry_route", "~none", "site_pages"), _looked(pages))


def _delivery_page(ctx, location, place, facts):
    if place.pages is None or facts is None or not facts.order_page:
        return None  # nothing sold through ALYR: there may be nothing to deliver or return
    return _kind_of_page(place.pages, "delivery", "fam_delivery_page")


# Every one is about the website, where each weighs what a customer loses: the link that takes the
# order or the booking, the way to enquire and the hours count 2, like the core's "this place on the
# website"; a page or a list of names counts 1.
FAMILY_RULES: tuple[Rule, ...] = tuple(
    Rule(rule_id, "website", "owner", severity, weight, _per_place(rule_id, decide))
    for rule_id, severity, weight, decide in (
        ("menu_link", "medium", 1, _menu_link),
        ("order_link", "medium", 2, _order_link),
        ("booking_link", "medium", 2, _booking_link),
        ("services_shown", "low", 1, _names_shown("services")),
        ("staff_shown", "low", 1, _names_shown("staff")),
        ("areas_shown", "low", 1, _names_shown("areas")),
        ("callout_hours", "medium", 2, _callout_hours),
        ("catalogue_link", "medium", 1, _catalogue_link),
        ("enquiry_route", "high", 2, _enquiry_route),
        ("delivery_page", "low", 1, _delivery_page),
    )
)
RULE_BY_ID = {r.id: r for r in FAMILY_RULES}
