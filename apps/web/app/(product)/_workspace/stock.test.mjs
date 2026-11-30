// Tests for the Stock tab's two rules: when a size is "low" (the item's own number, else the
// shop's, never a number of the screen's own), and that every page of a long list is read.
// Run with `node --test` from apps/web.

import assert from "node:assert/strict";
import { test } from "node:test";
import { allPages, isLow } from "./stockRules.ts";

test("low is the shop's number when the item has none", () => {
  assert.equal(isLow(3, false, null, 3), true);
  assert.equal(isLow(4, false, null, 3), false);
  assert.equal(isLow(8, false, undefined, 10), true);
});

test("the item's own number wins over the shop's, also when it is zero", () => {
  assert.equal(isLow(8, false, 10, 3), true);
  assert.equal(isLow(2, false, 1, 5), false);
  assert.equal(isLow(1, false, 0, 5), false);
});

test("nothing left is sold out, not low, and a daily limit is never low", () => {
  assert.equal(isLow(0, false, null, 3), false);
  assert.equal(isLow(2, true, null, 3), false);
});

test("every page is read, in order, until the total is reached", async () => {
  const all = Array.from({ length: 1000 }, (_, n) => n);
  const asked = [];
  const read = await allPages(async (offset, limit) => {
    asked.push([offset, limit]);
    return { items: all.slice(offset, offset + limit), total: all.length };
  }, 500);
  assert.deepEqual(read.items, all);
  assert.deepEqual(asked, [[0, 500], [500, 500]]);
});

test("a list that shrank while it was read still ends", async () => {
  let call = 0;
  const read = await allPages(async () => {
    call += 1;
    return { items: call === 1 ? [1, 2] : [], total: 5 };
  }, 2);
  assert.deepEqual(read.items, [1, 2]);
  assert.equal(call, 2);
});
