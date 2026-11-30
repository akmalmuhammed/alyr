# 071 · The stock ledger

Decision D-201. Built in steps; this page says which are in.

## Why

A shop's stock is one number per size (`item_variants.on_hand`) with a log beside it. The number
means "what can still be sold": an order takes its units off when it is placed. So the product
cannot say what is physically on the shelf, what is promised to orders, or when goods left. Receiving
against a purchase, counting, transfers, lots and cost all need that difference.

## What is recorded

| Table | What it is |
|---|---|
| `stock_locations` | The shop's shelf (`site`) and the places outside it a movement's other side names: `opening`, `supplier`, `customer`, `adjustment`, `waste`. One of each per shop |
| `stock_postings` | One thing that happened to one size: kind, who, how, why, the order and old log row if any, and the change in what is promised |
| `stock_entries` | Its two legs on the shelf and outside it. They add up to zero (checked by the database) |
| `stock_balances` | Per size: `on_hand` (physically there) and `reserved` (promised to orders not handed over) |

For every size in the ledger:

- `on_hand - reserved = item_variants.on_hand`
- `reserved` = the quantities of its open holds
- `on_hand` = the sum of its shelf entries

| What happens | Posting | On the shelf | Promised |
|---|---|---|---|
| Order placed | `reserve` | same | up |
| Order cancelled, stock put back, never handed over | `unreserve` | same | down |
| Order marked done | `hand_over` | down | down |
| Order cancelled without putting stock back | `hand_over` | down | down |
| Handed-over order cancelled with stock put back | `return` | up | same |
| Opening count of a new item; delivery | `receive` | up | same |
| Waste; count; adjustment; an undo | `waste`, `count`, `adjust` | as counted | same |
| A size joins the ledger | `opening` | `item_variants.on_hand` + open holds | open holds |
| A repair, or sample data loaded | `resync` | to the truth | to the truth |

Paying for an order moves nothing. A count that finds less than is promised is recorded as it is:
the ledger holds facts and has no rule that the shelf must cover the promises. Daily limits are a
sales allowance, not goods, and stay in `variant_day_stock`.

`stock_holds.handed_over_at` says when a hold's goods left the shelf. A hold is **open** while it
has no such time, is `held` or `committed`, and belongs to no day.

## How a size joins

The first time anything is about to change a size, its hold or its order's status, and for all the
rest by the worker's daily pass (the first one ten minutes after the worker starts), in groups of
25 sizes per transaction. The opening is worked out with the size's row locked. Holds of orders
already done or cancelled are marked as left. No past movements, places or costs are invented;
`stock_movements` stays as the history from before.

## Rules for code

- Change a running stock only through `stock.move` or `stock.count`. They write the ledger.
- Change an order's status only through `orders.service.set_status` or `cancel_order`. Anything new
  that does it must call `stock_ledger.open_for_order` **before** the change and `hand_over` after
  goods leave.
- A loader that writes stock tables itself calls `stock_ledger.resync` for those sizes.
- Entries and postings are never edited. A mistake is a new posting.

## The check, and when it finds a difference

`stock_ledger.mismatches` lists sizes that break one of the three equalities. The worker runs it for
every shop once a day and logs `stock ledger check: {shops, opened, mismatches, failed}`, at ERROR
level when anything differs or a shop could not be checked. `alyr.doctor` runs it on a developer
machine.

**The ledger never stops a sale.** Each write sits in a savepoint of the caller's transaction. A
fault rolls back only the ledger's part, is logged (`stock ledger could not ...`), and leaves a
difference for the check. While this net is there, the number and the old log are the truth.

For a difference: find the cause in the log first; fix the code; then `stock_ledger.resync` writes a
posting that brings the size back, with its reason. Never edit a row.

**A rollback of the app** needs nothing: the old code ignores the new tables. Changes it makes are
not in the ledger, so the check reports those sizes after the new code is back, and they are
resynced.

## Steps

| Step | What | State |
|---|---|---|
| 1 to 4 | Tables, every change written beside the old number, opening balances, the check | **This spec, first pull request** |
| next | Protection against a repeated request (request keys) | Not built |
| next | Long lists paged in SQL; reading numbers from the ledger, per shop, behind a switch | Not built |
| later | Writes switch to the ledger; the old column becomes a copy of "can be sold" | Not built |

**Before any read moves to the ledger:** the production check has reported no unexplained
difference for a stretch the founder accepts (suggested: two weeks with orders in them), and the
savepoint net is removed in the same change that makes the ledger the truth.

## Not in this step

Pack units, entered quantity and factor, unit cost and value, lots, status, more than one shelf.
Each is added with the work that needs it.
