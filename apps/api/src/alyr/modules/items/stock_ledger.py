"""The stock ledger underneath (D-201, spec 071). It shadows the running stock; nothing reads it
yet to show a number or to allow a sale. (`modules/ledger` is something else: customer credit.)

`item_variants.on_hand` is what can still be sold. The ledger keeps what is physically on the
shelf and how much of that is promised to orders not yet handed over, so for every size it
follows
    balance.on_hand - balance.reserved == item_variants.on_hand
    balance.reserved                   == the quantities of its open holds
    balance.on_hand                    == the sum of its entries on the shelf
`mismatches` checks exactly these.

**A fault here must never stop a sale.** Every write runs in a savepoint of the caller's own
transaction (`_shadow`): if it fails, only the ledger's part is rolled back, the fault is logged,
the order or count goes through, and `mismatches` reports the size until `resync` puts it right.
That net comes out when the reads move to the ledger.

A size joins the ledger the first time anything touches it (`open_balances`), with an opening
posting worked out from the number and the open holds as they are *before* the change. So every
caller that is about to change a hold or an order's status opens the balances first.

Daily limits are an allowance, not goods: nothing here is called for them.

Every function takes a tenant-scoped connection inside a transaction. Sizes are always locked in
the order of their ids' text, the order checkout takes them in.
"""

import logging
from collections.abc import Awaitable, Callable, Iterable
from uuid import UUID

import asyncpg

from alyr.core.team import ALYR, Actor
from alyr.db import Database

log = logging.getLogger(__name__)

# A hold whose goods are still on the shelf, promised to its order.
_OPEN = "h.day is null and h.handed_over_at is null and h.status in ('held', 'committed')"

# An old-log kind that moves goods: the posting it becomes, and where the other side is.
_MOVES = {
    "opening": ("receive", "opening"),
    "received": ("receive", "supplier"),
    "wasted": ("waste", "waste"),
    "counted": ("count", "adjustment"),
    "adjusted": ("adjust", "adjustment"),
}


def _ordered(variant_ids: Iterable[UUID]) -> list[UUID]:
    return sorted(set(variant_ids), key=str)


async def _shadow(conn: asyncpg.Connection, what: str, step: Callable[[], Awaitable]) -> None:
    """Run one ledger write so that its failure costs only itself."""
    try:
        async with conn.transaction():
            await step()
    except Exception:  # noqa: BLE001 - the ledger is a shadow: it never stops the real change
        log.exception("stock ledger could not %s; the check will report the difference", what)


async def _locations(conn: asyncpg.Connection) -> dict[str, UUID]:
    """The shop's shelf and the places outside it, made the first time they are needed."""
    rows = await conn.fetch("select kind, id from stock_locations")
    if len(rows) < 6:
        await conn.execute(
            "insert into stock_locations (kind) select unnest($1::text[]) "
            "on conflict do nothing",
            ["site", "opening", "supplier", "customer", "adjustment", "waste"],
        )
        rows = await conn.fetch("select kind, id from stock_locations")
    return {r["kind"]: r["id"] for r in rows}


async def _post(
    conn: asyncpg.Connection, places: dict[str, UUID], variant_id: UUID, kind: str,
    actor: Actor, reason: str, *, shelf=0, other: str | None = None, reserved=0,
    order_id: UUID | None = None, movement_id: UUID | None = None,
) -> None:
    """Write one posting: `shelf` is the change on the shelf (its other leg at `other`),
    `reserved` the change in what is promised. Then move the balance to match."""
    posting = await conn.fetchval(
        "insert into stock_postings (kind, variant_id, reserved_delta, actor_id, actor_name, "
        "via, reason, order_id, movement_id) values ($1, $2, $3, $4, $5, $6, $7, $8, $9) "
        "returning id",
        kind, variant_id, reserved, actor.id, actor.name, actor.via, reason, order_id,
        movement_id,
    )
    if shelf:
        await conn.execute(
            "insert into stock_entries (posting_id, variant_id, location_id, quantity) "
            "values ($1, $2, $3, $4::numeric), ($1, $2, $5, -$4::numeric)",
            posting, variant_id, places["site"], shelf, places[other],
        )
    if shelf or reserved:
        moved = await conn.execute(
            "update stock_balances set on_hand = on_hand + $3::numeric, "
            "reserved = reserved + $4::numeric, updated_at = clock_timestamp() "
            "where variant_id = $1 and location_id = $2",
            variant_id, places["site"], shelf, reserved,
        )
        if moved != "UPDATE 1":
            raise RuntimeError("a size has no balance to move")


async def _left_with_closed_orders(conn: asyncpg.Connection, variant_id: UUID) -> None:
    """Mark the holds of orders that are over: their goods are no longer on the shelf (or never
    will come back to it). Used when a size joins the ledger, and by `resync`."""
    await conn.execute(
        f"update stock_holds h set handed_over_at = clock_timestamp() from orders o "
        f"where o.id = h.order_id and h.variant_id = $1 and {_OPEN} "
        "and o.status in ('done', 'cancelled')",
        variant_id,
    )


async def _promised(conn: asyncpg.Connection, variant_id: UUID):
    return await conn.fetchval(
        f"select coalesce(sum(h.quantity), 0) from stock_holds h "
        f"where h.variant_id = $1 and {_OPEN}",
        variant_id,
    )


async def _open_one(conn: asyncpg.Connection, variant_id: UUID) -> bool:
    """Give one size its opening balance, if it has none. The size is locked, so no sale or
    count moves its number while the opening is worked out. True if it was opened now."""
    on_hand = await conn.fetchval(
        "select on_hand from item_variants where id = $1 for no key update", variant_id
    )
    if on_hand is None:
        return False
    if await conn.fetchval(
        "select exists (select 1 from stock_balances where variant_id = $1)", variant_id
    ):
        return False
    places = await _locations(conn)
    await _left_with_closed_orders(conn, variant_id)
    promised = await _promised(conn, variant_id)
    await conn.execute(
        "insert into stock_balances (variant_id, location_id) values ($1, $2)",
        variant_id, places["site"],
    )
    await _post(
        conn, places, variant_id, "opening", ALYR, "Stock history started",
        shelf=on_hand + promised, other="opening", reserved=promised,
    )
    return True


async def open_balances(conn: asyncpg.Connection, variant_ids: Iterable[UUID]) -> None:
    """Make sure each size is in the ledger. Call this **before** changing its number, its
    holds or the status of an order that holds it."""
    ids = _ordered(variant_ids)
    if not ids:
        return
    missing = await conn.fetch(
        "select v.id from item_variants v where v.id = any($1) and not exists "
        "(select 1 from stock_balances b where b.variant_id = v.id)", ids,
    )
    for variant_id in _ordered(r["id"] for r in missing):
        await _shadow(conn, "open a balance", lambda v=variant_id: _open_one(conn, v))


async def open_for_order(conn: asyncpg.Connection, order_id: UUID) -> None:
    """The same, for every size an order holds. All of them are locked first, in the order
    checkout takes them: some may need opening and some not, and locking only those first would
    let this and a checkout wait on each other."""
    rows = await conn.fetch(
        "select id from item_variants where id in (select variant_id from stock_holds "
        "where order_id = $1 and day is null) order by id for no key update",
        order_id,
    )
    await open_balances(conn, [r["id"] for r in rows])


async def moved(
    conn: asyncpg.Connection, variant_id: UUID, kind: str, delta, actor: Actor, reason: str,
    order_id: UUID | None, movement_id: UUID, returned: bool = False,
) -> None:
    """Mirror one change `stock.move` has just made to a running stock. `delta` is the change
    to what can be sold. An order being placed promises goods; a release un-promises them, or,
    when they had already left (`returned`), brings them back to the shelf."""

    async def step() -> None:
        places = await _locations(conn)
        about = {"order_id": order_id, "movement_id": movement_id}
        if kind == "sold":
            await _post(conn, places, variant_id, "reserve", actor, reason, reserved=-delta,
                        **about)
        elif kind == "cancelled_restocked" and returned:
            await _post(conn, places, variant_id, "return", actor, reason, shelf=delta,
                        other="customer", **about)
        elif kind == "cancelled_restocked":
            await _post(conn, places, variant_id, "unreserve", actor, reason, reserved=-delta,
                        **about)
        else:
            posting, other = _MOVES[kind]
            await _post(conn, places, variant_id, posting, actor, reason, shelf=delta,
                        other=other, **about)

    await _shadow(conn, "record a stock change", step)


async def hand_over(
    conn: asyncpg.Connection, order_id: UUID, actor: Actor, reason: str
) -> None:
    """An order's goods have left the shelf: they are no longer promised and no longer there.
    The number that can be sold does not change; it was taken when the order was placed. Safe to
    call twice. `open_for_order` must have run before the order's status changed."""

    async def step() -> None:
        sizes = await conn.fetch(
            f"select distinct h.variant_id from stock_holds h where h.order_id = $1 and {_OPEN}",
            order_id,
        )
        if not sizes:
            return
        places = await _locations(conn)
        for variant_id in _ordered(r["variant_id"] for r in sizes):
            await conn.execute(
                "select 1 from item_variants where id = $1 for no key update", variant_id
            )
            left = await conn.fetch(
                f"update stock_holds h set handed_over_at = clock_timestamp() "
                f"where h.order_id = $1 and h.variant_id = $2 and {_OPEN} returning h.quantity",
                order_id, variant_id,
            )
            total = sum(r["quantity"] for r in left)
            if total:
                await _post(conn, places, variant_id, "hand_over", actor, reason,
                            shelf=-total, other="customer", reserved=-total, order_id=order_id)

    await _shadow(conn, "record an order handed over", step)


async def resync(
    conn: asyncpg.Connection, variant_ids: Iterable[UUID], actor: Actor, reason: str
) -> int:
    """Put the ledger back in step with the number and the holds, with a posting that says so.
    For a size the check reports, and for a loader that writes stock directly (sample data).
    Returns how many sizes needed it. Unlike the writes above, a fault here is raised."""
    changed = 0
    for variant_id in _ordered(variant_ids):
        if await _open_one(conn, variant_id):
            continue
        places = await _locations(conn)
        await _left_with_closed_orders(conn, variant_id)
        row = await conn.fetchrow(
            "select v.on_hand as sellable, b.on_hand, b.reserved, coalesce((select "
            "sum(e.quantity) from stock_entries e where e.variant_id = v.id and "
            "e.location_id = b.location_id), 0) as entered from item_variants v "
            "join stock_balances b on b.variant_id = v.id where v.id = $1 "
            "for no key update of v",
            variant_id,
        )
        if row is None:
            continue
        promised = await _promised(conn, variant_id)
        shelf = row["sellable"] + promised
        if (row["on_hand"], row["reserved"], row["entered"]) == (shelf, promised, shelf):
            continue
        # The entries are brought to the truth, then the balance to the entries.
        await conn.execute(
            "update stock_balances set on_hand = $2, reserved = $3, "
            "updated_at = clock_timestamp() where variant_id = $1",
            variant_id, row["entered"], row["reserved"],
        )
        await _post(conn, places, variant_id, "resync", actor, reason,
                    shelf=shelf - row["entered"], other="adjustment",
                    reserved=promised - row["reserved"])
        changed += 1
    return changed


_MISMATCHES = f"""
select v.id as variant_id, v.on_hand as sellable, b.on_hand, b.reserved,
       coalesce(e.total, 0) as entered, coalesce(h.total, 0) as promised
from stock_balances b
join item_variants v on v.id = b.variant_id
left join lateral (
    select sum(x.quantity) as total from stock_entries x
    where x.variant_id = b.variant_id and x.location_id = b.location_id
) e on true
left join lateral (
    select sum(h.quantity) as total from stock_holds h join orders o on o.id = h.order_id
    where h.variant_id = b.variant_id and {_OPEN} and o.status not in ('done', 'cancelled')
) h on true
where b.on_hand - b.reserved <> v.on_hand
   or b.on_hand <> coalesce(e.total, 0)
   or b.reserved <> coalesce(h.total, 0)
"""

# Sizes that have goods or promises and are not in the ledger yet.
_NOT_OPENED = f"""
select v.id from item_variants v join items i on i.id = v.item_id
where not exists (select 1 from stock_balances b where b.variant_id = v.id)
  and (i.stock_rule = 'count' or v.on_hand <> 0
       or exists (select 1 from stock_holds h where h.variant_id = v.id and {_OPEN}))
"""


async def mismatches(conn: asyncpg.Connection) -> list[dict]:
    """Sizes where the ledger disagrees with the number, the entries or the open holds: should
    always be empty."""
    return [dict(r) for r in await conn.fetch(_MISMATCHES)]


async def not_opened(conn: asyncpg.Connection, limit: int | None = None) -> list[UUID]:
    rows = await conn.fetch(f"{_NOT_OPENED} order by v.id limit $1", limit)
    return [r["id"] for r in rows]


# A shop's sizes join in small groups, each in its own transaction: a group's sizes are locked
# until it commits, and a customer buying one of them waits that long.
BATCH = 25


async def sweep_shop(db: Database, tenant_id: UUID) -> dict:
    """Bring one shop's remaining sizes into the ledger, then check it. Returns
    `{"opened": n, "mismatches": n}`."""
    opened = 0
    while True:
        async with db.tenant(tenant_id) as conn:
            batch = await not_opened(conn, BATCH)
            done = 0
            for variant_id in _ordered(batch):
                done += await _open_one(conn, variant_id)
        opened += done
        if len(batch) < BATCH or not done:
            break
    async with db.tenant(tenant_id, readonly=True) as conn:
        wrong = len(await mismatches(conn))
    return {"opened": opened, "mismatches": wrong}


async def sweep_all(db: Database) -> dict:
    """The worker's daily pass over every shop. Only numbers are logged."""
    async with db.unscoped() as conn:
        shops = [r["id"] for r in await conn.fetch("select id from tenants")]
    total = {"shops": len(shops), "opened": 0, "mismatches": 0, "failed": 0}
    for tenant_id in shops:
        try:
            done = await sweep_shop(db, tenant_id)
        except Exception:  # noqa: BLE001 - one shop must not stop the check of the others
            total["failed"] += 1
            log.exception("could not check the stock ledger of shop %s", tenant_id)
            continue
        total["opened"] += done["opened"]
        total["mismatches"] += done["mismatches"]
        if done["mismatches"]:
            log.error("stock ledger: %s sizes differ in shop %s", done["mismatches"], tenant_id)
    return total
