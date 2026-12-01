"""The stock ledger underneath (D-201, spec 071): it must follow every change to a running stock,
add nothing a shop can see, and never be the reason a sale fails.

`agrees` is the whole claim: for every size, physically there minus promised equals the number the
shop sees, promised equals the open holds, and the entries add up to what is there. And nothing
with stock is left outside the ledger.
"""

import random
from concurrent.futures import ThreadPoolExecutor
from uuid import UUID

import asyncpg
import pytest

from alyr.modules.items import stock, stock_ledger
from alyr.seed import DEMO_TENANT_ID
from catalog_wa import catalog_module_on  # noqa: F401  (autouse fixture)
from concurrency import warm
from conftest import APP_DSN
from test_consent import owner_sql
from test_items import (
    counted,
    detail,
    line,
    mk,
    on_hand,
    on_shop,
    order,
    pay,
    people,
    reconciled,
    vid,
)


def agrees(client) -> bool:
    """The ledger matches, and holds every size that has stock or promises. The old log too."""
    assert on_shop(client, stock_ledger.mismatches) == []
    assert on_shop(client, stock_ledger.not_opened) == []
    return reconciled(client)


def balance(client, item: dict, name: str | None = None) -> tuple:
    """(physically there, promised, can be sold) for one size."""
    row = owner_sql(
        "select b.on_hand, b.reserved, v.on_hand as sellable from stock_balances b "
        "join item_variants v on v.id = b.variant_id where v.id = $1",
        UUID(vid(item, name)),
    )[0]
    return float(row["on_hand"]), float(row["reserved"]), float(row["sellable"])


def kinds(item: dict) -> list[str]:
    return [
        r["kind"] for r in owner_sql(
            "select p.kind from stock_postings p join item_variants v on v.id = p.variant_id "
            "where v.item_id = $1 order by p.created_at, p.id", UUID(item["id"]),
        )
    ]


def bring_in(client) -> dict:
    """What the worker does once a day: every remaining size joins, then the check."""
    return client.portal.call(stock_ledger.sweep_shop, client.app.state.db, DEMO_TENANT_ID)


def forget(item_ids: list[str]) -> None:
    """Make these items look as they did before the ledger existed."""
    for table in ("stock_postings", "stock_balances"):
        owner_sql(
            f"delete from {table} where variant_id in "
            "(select id from item_variants where item_id = any($1))",
            [UUID(i) for i in item_ids],
        )
    owner_sql(
        "update stock_holds set handed_over_at = null where variant_id in "
        "(select id from item_variants where item_id = any($1))",
        [UUID(i) for i in item_ids],
    )


def move_order(client, placed: dict, status: str, **more):
    number = placed.get("number") or placed["order"]["number"]
    found = owner_sql(
        "select id from orders where tenant_id = $1 and number = $2", DEMO_TENANT_ID, number
    )[0]["id"]
    response = client.post(f"/api/orders/{found}/status", json={"status": status, **more})
    assert response.status_code == 200, response.text
    return response


def placed(client, contact: dict, item: dict, quantity, payment: str = "link") -> dict:
    response = order(client, contact, [line(item, quantity)], payment)
    assert response.status_code == 200, response.text
    return response.json()


# ── the life of an order ─────────────────────────────────────────────────────────────


def test_a_new_item_opens_with_its_count_on_the_shelf(client):
    item = counted(client, 10)
    assert balance(client, item) == (10, 0, 10)
    bring_in(client)
    assert agrees(client)


def test_an_order_promises_goods_and_handing_it_over_takes_them_off_the_shelf(client):
    item = counted(client, 10)
    buyer = people(client)[0]
    one = placed(client, buyer, item, 3)
    assert balance(client, item) == (10, 3, 7)  # still there, promised
    pay(client, one)
    assert balance(client, item) == (10, 3, 7)  # paying moves nothing
    move_order(client, one, "ready")
    assert balance(client, item) == (10, 3, 7)
    move_order(client, one, "done")
    assert balance(client, item) == (7, 0, 7)  # gone; what can be sold did not change
    move_order(client, one, "done")  # twice is once
    assert balance(client, item) == (7, 0, 7)
    assert kinds(item)[-2:] == ["reserve", "hand_over"]
    bring_in(client)
    assert agrees(client)


def test_cancelling_before_it_is_made_unpromises_and_moves_nothing(client):
    item = counted(client, 10)
    one = placed(client, people(client)[0], item, 4)
    move_order(client, one, "cancelled")
    assert balance(client, item) == (10, 0, 10)
    assert kinds(item)[-2:] == ["reserve", "unreserve"]
    bring_in(client)
    assert agrees(client)


def test_cancelling_a_made_order_without_restocking_takes_the_goods_off_the_shelf(client):
    item = counted(client, 10)
    one = placed(client, people(client)[0], item, 4)
    move_order(client, one, "ready")
    move_order(client, one, "cancelled")
    assert balance(client, item) == (6, 0, 6)
    assert kinds(item)[-1] == "hand_over"
    bring_in(client)
    assert agrees(client)


def test_restocking_a_handed_over_order_brings_the_goods_back(client):
    item = counted(client, 10)
    one = placed(client, people(client)[0], item, 4)
    move_order(client, one, "done")
    assert balance(client, item) == (6, 0, 6)
    move_order(client, one, "cancelled", restock=True)
    assert balance(client, item) == (10, 0, 10)
    assert kinds(item)[-2:] == ["hand_over", "return"]
    bring_in(client)
    assert agrees(client)


def test_a_count_below_what_is_promised_is_recorded(client):
    item = counted(client, 5)
    placed(client, people(client)[0], item, 3)
    response = client.post(
        f"/api/items/{item['id']}/stock",
        json={"kind": "counted", "quantity": 0, "reason": "Shelf is empty"},
    )
    assert response.status_code == 200, response.text
    assert balance(client, item) == (3, 3, 0)  # the number says none can be sold
    bring_in(client)
    assert agrees(client)


def test_daily_limits_are_an_allowance_and_stay_out_of_the_ledger(client):
    item = mk(client, stock_rule="daily_limit", daily_limit=5)
    one = placed(client, people(client)[0], item, 2)
    move_order(client, one, "done")
    assert kinds(item) == []
    assert reconciled(client)


# ── what existed before the ledger ───────────────────────────────────────────────────


def shop_before_the_ledger(client) -> tuple[dict, dict, dict]:
    """An item with 20, one order of each kind that matters, then the ledger forgets it all."""
    item = counted(client, 20)
    first, second = people(client)[:2]
    waiting = placed(client, first, item, 2)  # open: still on the shelf
    handed = placed(client, second, item, 3)
    move_order(client, handed, "done")  # gone
    dropped = placed(client, first, item, 1)
    move_order(client, dropped, "ready")
    move_order(client, dropped, "cancelled")  # made and not restocked: gone
    forget([item["id"]])
    assert kinds(item) == []
    return item, waiting, handed


def test_the_opening_balance_puts_open_orders_back_on_the_shelf_and_no_others(client):
    item, _, _ = shop_before_the_ledger(client)
    assert on_hand(client, item) == 14
    done = bring_in(client)
    assert done["mismatches"] == 0 and done["opened"] >= 1
    assert balance(client, item) == (16, 2, 14)  # 14 to sell, 2 more waiting to be handed over
    assert kinds(item) == ["opening"]
    assert bring_in(client)["opened"] == 0  # once
    assert agrees(client)


@pytest.mark.parametrize(
    ("which", "status", "restock", "after"),
    [
        ("waiting", "cancelled", None, (16, 0, 16)),  # never left
        ("waiting", "done", None, (14, 0, 14)),
        ("waiting", "cancelled", False, (14, 0, 14)),
        ("handed", "cancelled", True, (19, 2, 17)),  # had left, and comes back
    ],
)
def test_the_first_change_to_an_old_order_opens_the_size_first(
    client, which, status, restock, after
):
    item, waiting, handed = shop_before_the_ledger(client)
    one = waiting if which == "waiting" else handed
    move_order(client, one, status, **({} if restock is None else {"restock": restock}))
    assert balance(client, item) == after
    bring_in(client)
    assert agrees(client)


def test_a_sale_of_an_old_size_opens_it_before_taking(client):
    item, _, _ = shop_before_the_ledger(client)
    placed(client, people(client)[1], item, 5)
    assert balance(client, item) == (16, 7, 9)
    bring_in(client)
    assert agrees(client)


# ── it must never stop a sale ────────────────────────────────────────────────────────


def test_a_fault_in_the_ledger_costs_only_the_ledger_and_the_check_finds_it(client, monkeypatch):
    item = counted(client, 10)
    bring_in(client)

    async def broken(*args, **kwargs):
        raise RuntimeError("the ledger is broken")

    with monkeypatch.context() as patch:
        patch.setattr(stock_ledger, "_post", broken)
        one = placed(client, people(client)[0], item, 3)  # the order still goes through
        move_order(client, one, "done")
    assert on_hand(client, item) == 7
    assert balance(client, item) == (10, 0, 7)  # the ledger missed both
    wrong = on_shop(client, stock_ledger.mismatches)
    assert [str(w["variant_id"]) for w in wrong] == [vid(item)]
    assert bring_in(client)["mismatches"] == 1

    from alyr.core.team import ALYR

    assert on_shop(client, stock_ledger.resync, [UUID(vid(item))], ALYR, "Repair") == 1
    assert balance(client, item) == (7, 0, 7)
    assert kinds(item)[-1] == "resync"
    assert agrees(client)


# ── many things at once ──────────────────────────────────────────────────────────────


def test_orders_counts_and_deliveries_at_once_leave_it_in_step(client):
    warm(client)
    item = counted(client, 40)
    forget([item["id"]])  # so they also race to open it
    first, second = people(client)[:2]

    def sell(contact):
        return order(client, contact, [line(item, 2)], "link").status_code

    def deliver(_):
        return client.post(
            f"/api/items/{item['id']}/stock",
            json={"kind": "received", "quantity": 5, "reason": "Delivery"},
        ).status_code

    with ThreadPoolExecutor(6) as pool:
        sold = list(pool.map(sell, [first, second] * 4))
        got = list(pool.map(deliver, range(4)))
    assert set(sold) <= {200, 409} and set(got) == {200}
    bring_in(client)
    assert agrees(client)
    shelf, promised, sellable = balance(client, item)
    assert shelf - promised == sellable == 40 + 20 - 2 * sold.count(200)


@pytest.mark.parametrize("seed", [7, 2026])
def test_any_run_of_changes_leaves_it_in_step(client, seed):
    rng = random.Random(seed)
    items = [counted(client, 15, name=f"Thing {n}") for n in range(3)]
    forget([items[0]["id"]])
    buyers = people(client)
    live: list[dict] = []
    for _ in range(45):
        item = rng.choice(items)
        step = rng.choice(["sell", "sell", "move", "move", "stock"])
        if step == "sell":
            response = order(
                client, rng.choice(buyers), [line(item, rng.randint(1, 4))],
                rng.choice(["link", "account"]),
            )
            if response.status_code == 200:
                live.append(response.json())
            else:
                assert response.status_code in (409, 422), detail(response)
        elif step == "move" and live:
            one = rng.choice(live)
            status = rng.choice(["ready", "done", "cancelled"])
            number = one.get("number") or one["order"]["number"]
            found = owner_sql(
                "select id, status from orders where tenant_id = $1 and number = $2",
                DEMO_TENANT_ID, number,
            )[0]
            more = {"restock": rng.choice([True, False])} if status == "cancelled" else {}
            response = client.post(
                f"/api/orders/{found['id']}/status", json={"status": status, **more}
            )
            assert response.status_code in (200, 409, 422), response.text
            if status == "cancelled":
                live.remove(one)
        else:
            kind = rng.choice(["received", "wasted", "counted"])
            client.post(
                f"/api/items/{item['id']}/stock",
                json={"kind": kind, "quantity": rng.randint(1, 6), "reason": "Run"},
            )
        assert on_shop(client, stock_ledger.mismatches) == []
    bring_in(client)
    assert agrees(client)


# ── the database's own guards ────────────────────────────────────────────────────────


def as_app(tenant_id, sql: str, *args):
    """One statement as the application role, inside a business."""

    async def go():
        conn = await asyncpg.connect(APP_DSN)
        try:
            async with conn.transaction():
                await conn.execute(
                    "select set_config('app.tenant_id', $1, true)", str(tenant_id)
                )
                return await conn.fetch(sql, *args)
        finally:
            await conn.close()

    import asyncio

    return asyncio.run(go())


def test_another_business_sees_none_of_it_and_cannot_point_at_it(client):
    item = counted(client, 10)
    other = owner_sql(
        "insert into tenants (name, slug) values ('Other', 'other-ledger') returning id"
    )[0]["id"]
    try:
        for table in ("stock_locations", "stock_postings", "stock_entries", "stock_balances"):
            assert as_app(DEMO_TENANT_ID, f"select 1 from {table} limit 1"), table
            assert as_app(other, f"select 1 from {table}") == [], table
        with pytest.raises(asyncpg.ForeignKeyViolationError):
            as_app(
                other,
                "insert into stock_postings (kind, variant_id, actor_name) "
                "values ('adjust', $1, 'x')",
                UUID(vid(item)),
            )
        with pytest.raises(asyncpg.InsufficientPrivilegeError):
            as_app(
                other,
                "insert into stock_locations (tenant_id, kind) values ($1, 'site')",
                DEMO_TENANT_ID,
            )
    finally:
        # A new business is given its price groups by the database; they go first.
        owner_sql("delete from price_groups where tenant_id = $1", other)
        owner_sql("delete from tenants where id = $1", other)


@pytest.mark.parametrize(
    "sql",
    [
        "update stock_entries set quantity = 1",
        "delete from stock_entries",
        "update stock_postings set reason = 'x'",
        "delete from stock_postings",
        "delete from stock_balances",
    ],
)
def test_the_app_cannot_rewrite_the_history(client, sql):
    counted(client, 10)
    with pytest.raises(asyncpg.InsufficientPrivilegeError):
        as_app(DEMO_TENANT_ID, sql)


def test_not_even_the_owner_can_edit_an_entry(client):
    counted(client, 10)
    with pytest.raises(asyncpg.InsufficientPrivilegeError):
        owner_sql("update stock_entries set quantity = quantity * 2")


def test_entries_that_do_not_add_up_are_refused(client):
    item = counted(client, 10)
    posting = owner_sql(
        "select id, tenant_id from stock_postings where variant_id = $1 limit 1",
        UUID(vid(item)),
    )[0]
    site = owner_sql(
        "select id from stock_locations where tenant_id = $1 and kind = 'site'",
        posting["tenant_id"],
    )[0]["id"]
    with pytest.raises(asyncpg.CheckViolationError):
        owner_sql(
            "insert into stock_entries (tenant_id, posting_id, variant_id, location_id, "
            "quantity) values ($1, $2, $3, $4, 5)",
            posting["tenant_id"], posting["id"], UUID(vid(item)), site,
        )


def test_an_item_that_goes_takes_its_ledger_with_it(client):
    item = counted(client, 10)
    variant = UUID(vid(item))
    owner_sql("delete from items where id = $1", UUID(item["id"]))
    for table in ("stock_postings", "stock_entries", "stock_balances"):
        assert owner_sql(f"select 1 from {table} where variant_id = $1", variant) == [], table


def test_the_old_check_is_unchanged(client):
    counted(client, 4)
    assert on_shop(client, stock.mismatches) == []
