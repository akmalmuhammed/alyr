"""Stock and order figures that could be wrong: one test for each fault, each failing before
its fix (the read-only Catalog audit of 29 Nov 2026).

The races are made certain the way test_catalog_concurrency.py makes them: the step under test
is held open inside its transaction while the other request arrives (`concurrency.hold_open`).
"""

from concurrent.futures import ThreadPoolExecutor
from uuid import UUID

from alyr.modules.items import stock
from alyr.modules.ledger import service as ledger
from alyr.seed import STAFF_PHONE
from catalog_wa import catalog_module_on, talk, undo_id  # noqa: F401  (autouse fixture)
from concurrency import hold_open, warm
from test_consent import owner_sql
from test_decimal_quantities import switch
from test_items import (
    counted,
    detail,
    fresh,
    line,
    mk,
    on_hand,
    on_shop,
    order,
    people,
    reconciled,
    vid,
)


def record(client, item: dict, kind: str, quantity, reason: str = "test", variant=None):
    body = {"kind": kind, "quantity": quantity, "reason": reason}
    if variant:
        body["variant_id"] = variant
    return client.post(f"/api/items/{item['id']}/stock", json=body)


def log(client, item: dict) -> list[dict]:
    return client.get(f"/api/items/{item['id']}/stock-log").json()["log"]


def decimals_on(client) -> None:
    assert switch(client, "decimal_quantity", True).status_code == 200


def left_today(client, item: dict):
    return fresh(client, item)["variants"][0]["left"]


# ── 1. a count of a daily-limit item while it sells ───────────────────────────────────


def test_a_daily_count_made_while_the_item_sells_ends_at_the_count(client, monkeypatch):
    warm(client)
    item = mk(client, stock_rule="daily_limit", daily_limit=3)
    buyer = people(client)[0]
    entered = hold_open(monkeypatch, stock, "left", 0.6)

    with ThreadPoolExecutor(2) as pool:
        counting = pool.submit(record, client, item, "counted", 0, "All gone")
        assert entered.wait(10), "the count never read the number"
        buying = pool.submit(order, client, buyer, [line(item)])
        counted_answer, bought = counting.result(30), buying.result(30)

    assert counted_answer.status_code == 200, counted_answer.text
    # The shop said none are left, so nothing is left and the sale did not slip in under it.
    assert left_today(client, item) == 0
    assert bought.status_code != 200, bought.text
    assert reconciled(client)


# ── 2. changing a measure to a counted unit with a fraction in stock ──────────────────


def test_a_unit_cannot_become_counted_while_a_fraction_is_in_stock(client):
    decimals_on(client)
    item = counted(client, "2.5", unit="kg", name="Dates")
    refused = client.put(f"/api/items/{item['id']}", json={"unit": "piece", "min_order": 1})
    assert refused.status_code == 422, refused.text
    assert detail(refused)["code"] == "fraction_in_stock"
    assert fresh(client, item)["unit"] == "kg" and on_hand(client, item) == 2.5
    # A whole number can move to a counted unit.
    assert record(client, item, "counted", 3, "Counted").status_code == 200
    moved = client.put(f"/api/items/{item['id']}", json={"unit": "piece", "min_order": 1})
    assert moved.status_code == 200, moved.text


def test_a_unit_cannot_become_counted_while_a_fraction_is_held_for_an_order(client):
    decimals_on(client)
    item = counted(client, 2, unit="kg", name="Dates", pack_size="0.5", min_order="0.5")
    placed = order(client, people(client)[0], [line(item, "0.5")])
    assert placed.status_code == 200, placed.text
    assert record(client, item, "counted", 1, "Counted").status_code == 200  # shelf now whole
    refused = client.put(f"/api/items/{item['id']}",
                         json={"unit": "piece", "min_order": 1, "pack_size": None})
    assert refused.status_code == 422, refused.text
    assert detail(refused)["code"] == "fraction_in_stock"


# ── 3. two orders on account at the same moment ───────────────────────────────────────


def test_two_orders_on_account_at_once_cannot_both_pass_the_credit_limit(client, monkeypatch):
    warm(client)
    item = mk(client, stock_rule="always", price=1000)
    buyer = people(client)[0]
    balance = on_shop(client, ledger.aged, UUID(buyer["id"])).balance
    # Room for one order of 1000, not for two.
    owner_sql("update contacts set credit_limit = $2 where id = $1",
              UUID(buyer["id"]), balance + 1500)
    entered = hold_open(monkeypatch, ledger, "aged", 0.6)

    with ThreadPoolExecutor(2) as pool:
        first = pool.submit(order, client, buyer, [line(item)], "account")
        assert entered.wait(10)
        second = pool.submit(order, client, buyer, [line(item)], "account")
        answers = [first.result(30), second.result(30)]

    taken = [a for a in answers if a.status_code == 200]
    refused = [a for a in answers if a.status_code != 200]
    assert len(taken) == 1, [a.text for a in answers]
    assert detail(refused[0])["code"] == "over_limit"


# ── 4. undo of a count after someone counted again ────────────────────────────────────


def test_undoing_a_whatsapp_count_never_overrides_a_later_count(client):
    item = counted(client, 5, name="Dates", name_ar="تمر")
    said = talk(client, STAFF_PHONE, "stock dates 10")[-1]
    assert record(client, item, "counted", 20, "Counted again").status_code == 200
    refused = talk(client, STAFF_PHONE, reply_id=undo_id(said))[-1]
    assert "changed again since" in refused["body"], refused["body"]
    assert on_hand(client, item) == 20


def test_undoing_a_whatsapp_count_is_refused_even_when_the_later_count_agreed(client):
    item = counted(client, 5, name="Dates", name_ar="تمر")
    said = talk(client, STAFF_PHONE, "stock dates 10")[-1]
    assert record(client, item, "counted", 10, "").status_code == 200  # the shelf was confirmed
    refused = talk(client, STAFF_PHONE, reply_id=undo_id(said))[-1]
    assert "changed again since" in refused["body"], refused["body"]
    assert on_hand(client, item) == 10


def test_undoing_a_count_still_works_after_an_ordinary_change(client):
    item = counted(client, 5, name="Dates", name_ar="تمر")
    said = talk(client, STAFF_PHONE, "stock dates 10")[-1]
    assert record(client, item, "wasted", 1, "dropped").status_code == 200
    talk(client, STAFF_PHONE, reply_id=undo_id(said))
    assert on_hand(client, item) == 4  # 5, less the one dropped


# ── 5. a percentage price change says what it leaves alone ────────────────────────────


def test_a_percent_price_change_says_that_size_and_group_prices_stay(client):
    sized = mk(client, name="Abaya", price=1000, variants=[
        {"name": "M", "name_ar": "م"}, {"name": "XL", "name_ar": "كبير", "price_delta": 500}])
    grouped = mk(client, name="Rice", price=1000)
    plain = mk(client, name="Tea", price=1000)
    group = client.post("/api/price-groups", json={"name": "Trade", "name_ar": "الجملة"})
    assert group.status_code == 200, group.text
    group_id = (group.json().get("group") or group.json())["id"]
    priced = client.put(f"/api/items/{grouped['id']}/group-prices",
                        json={"prices": [{"group_id": group_id, "price": 900}]})
    assert priced.status_code == 200, priced.text

    shown = client.post("/api/items/bulk/preview", json={
        "action": "price_percent", "percent": 10,
        "item_ids": [sized["id"], grouped["id"], plain["id"]]})
    assert shown.status_code == 200, shown.text
    keeps = {c["id"]: c.get("keeps", []) for c in shown.json()["changes"]}
    assert keeps == {sized["id"]: ["size_prices"], grouped["id"]: ["group_prices"],
                     plain["id"]: []}


# ── 6. stock that leaves the screen leaves a line in the log ──────────────────────────


def test_removing_a_size_logs_the_stock_it_held(client):
    item = mk(client, name="Abaya", stock_rule="count", variants=[
        {"name": "M", "name_ar": "م", "opening_stock": 5},
        {"name": "L", "name_ar": "ك", "opening_stock": 3}])
    keep = next(v for v in item["variants"] if v["name"] == "M")
    gone = vid(item, "L")
    saved = client.put(f"/api/items/{item['id']}", json={"variants": [
        {"id": keep["id"], "name": "M", "name_ar": "م"}]})
    assert saved.status_code == 200, saved.text
    [row] = [r for r in log(client, item) if r["variant_id"] == gone and r["kind"] == "adjusted"]
    assert row["delta"] == -3 and row["balance_after"] == 0 and row["reason"] == "Choice removed"
    assert reconciled(client)


def test_switching_counting_off_logs_the_stock_and_does_not_revive_it(client):
    item = counted(client, 5, name="Dates")
    off = client.put(f"/api/items/{item['id']}", json={"stock_rule": "switch"})
    assert off.status_code == 200, off.text
    row = log(client, item)[0]
    assert (row["kind"], row["delta"], row["reason"]) == (
        "adjusted", -5, "Stock counting switched off")
    assert client.put(f"/api/items/{item['id']}",
                      json={"stock_rule": "count"}).status_code == 200
    assert on_hand(client, item) == 0
    assert reconciled(client)


# ── 10. an item sold in grams can take a kilo on one line ─────────────────────────────


def test_an_item_sold_in_grams_takes_more_than_999_on_one_line(client):
    decimals_on(client)
    saffron = mk(client, name="Spice", unit="g", stock_rule="always", price=2,
                 min_order=1, pack_size=None)
    buyer = people(client)[0]
    placed = order(client, buyer, [line(saffron, 1500)])
    assert placed.status_code == 200, placed.text
    too_much = order(client, buyer, [line(saffron, 100_001)])
    assert too_much.status_code != 200


def test_counted_items_still_stop_at_999_on_one_line(client):
    cup = mk(client, name="Cup", unit="piece", stock_rule="always", price=100)
    refused = order(client, people(client)[0], [line(cup, 1000)])
    assert refused.status_code != 200, refused.text


def test_the_smallest_order_of_a_gram_item_can_be_over_999(client):
    decimals_on(client)
    made = client.post("/api/items", json={
        "name": "Bulk spice", "name_ar": "بهار", "price": 2, "status": "live", "unit": "g",
        "min_order": 1000, "stock_rule": "always"})
    assert made.status_code == 200, made.text
