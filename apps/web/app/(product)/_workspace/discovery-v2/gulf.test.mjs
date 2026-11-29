// The Gulf forms' pure logic (plan item 1.5): the API's answers parsed with nothing made up, and the
// week an owner types, whose closing time may be after midnight.

import assert from "node:assert/strict";
import { test } from "node:test";
import { TG } from "./gulfCopy.ts";
import { WEEK_ROWS, dayRows, parseAppHours, parseSeasons, shiftDay, spread, weekDraft, weekValue } from "./gulfLogic.ts";

const DAYS = ["sat", "sun", "mon", "tue", "wed", "thu", "fri"];
const row = (open, close) => ({ closed: false, open, close });
const draft = (over = {}) => ({ ...Object.fromEntries(DAYS.map((d) => [d, row("10:00", "23:00")])), ...over });

test("an empty answer is no apps, no seasons and not checked", () => {
  assert.deepEqual(parseAppHours({}), { checked: false, today: "", freshDays: 30, apps: [], places: [] });
  assert.deepEqual(parseSeasons(null), { places: [], seasons: [] });
  assert.deepEqual(parseSeasons({ seasons: [{ season: "ramadan" }] }).seasons, []); // no year: left out
});

test("what the API sends is kept as it is", () => {
  const v = parseAppHours({
    checked: true, today: "2026-11-29", fresh_days: 30, apps: [{ key: "talabat", label: "Talabat" }],
    places: [{ id: "p1", name: "A", hours_confirmed: true, apps: [{ app: "talabat", hours: { sat: ["18:00", "02:00"], fri: null }, hours_text: "Sat 18:00 to 02:00", recorded_text: "You recorded this on 20 Nov 2026.", old: true }] }],
  });
  assert.equal(v.places[0].apps[0].old, true);
  assert.deepEqual(v.places[0].apps[0].hours.sat, ["18:00", "02:00"]);
  assert.equal(v.places[0].apps[0].hours.fri, null);
  const s = parseSeasons({ places: [{ id: "p1" }], seasons: [{ season: "ramadan", year: 1448, text: "Ramadan, expected to start around 8 Feb 2027", open: true, confirmed: { p1: { same: true, hours: null, hours_text: "x" } } }] });
  assert.equal(s.seasons[0].confirmed.p1.same, true);
  assert.equal(s.seasons[0].confirmed.p1.hours, null);
});

test("a week may close after midnight; the two times are never the same", () => {
  const ok = weekValue(draft({ fri: row("18:00", "2:00"), sun: { closed: true, open: "", close: "" } }));
  assert.deepEqual(ok.value.fri, ["18:00", "02:00"]);
  assert.equal(ok.value.sun, null);
  assert.equal(weekValue(draft({ fri: row("10:00", "10:00") })).errors.fri, "same");
  assert.equal(weekValue(draft({ fri: row("10", "23:00") })).errors.fri, "time");
  assert.equal(weekValue(draft({ fri: row("", "") })).value, null);
  const closed = Object.fromEntries(DAYS.map((d) => [d, { closed: true, open: "", close: "" }]));
  assert.equal(weekValue(closed).errors.all, true);
});

test("a recorded week opens in the form, midnight as 00:00, and spreads from Saturday", () => {
  const start = weekDraft({ sat: ["10:00", "24:00"], sun: null, mon: null, tue: null, wed: null, thu: null, fri: null });
  assert.deepEqual(start.sat, row("10:00", "00:00"));
  assert.equal(start.sun.closed, true);
  assert.deepEqual(spread(start).fri, row("10:00", "00:00"));
  assert.equal(weekDraft(null).sat.closed, false);
});

test("National Day is one row and an Eid its own days; closed on them is an answer", () => {
  assert.deepEqual(dayRows("2026-12-18", "2026-12-18"), [{ day: "fri", date: "2026-12-18" }]);
  assert.deepEqual(dayRows("2027-03-09", "2027-03-12").map((r) => r.day), ["tue", "wed", "thu", "fri"]);
  assert.deepEqual(dayRows("2027-03-09", ""), []);
  assert.deepEqual(dayRows("2027-03-09", "2027-03-08"), []);
  assert.deepEqual(dayRows("2027-03-09", "2027-03-20"), WEEK_ROWS);
  const closed = { ...draft(), fri: { closed: true, open: "", close: "" } };
  assert.deepEqual(weekValue(closed, dayRows("2026-12-18", "2026-12-18")), { value: { fri: null }, errors: {} });
  assert.deepEqual(Object.keys(weekValue(draft(), dayRows("2027-03-09", "2027-03-12")).value), ["tue", "wed", "thu", "fri"]);
  assert.deepEqual(spread(draft({ fri: row("16:00", "23:00") }), "fri").tue, row("16:00", "23:00"));
});

test("a day is moved by whole days", () => {
  assert.equal(shiftDay("2026-12-01", -30), "2026-11-01");
  assert.equal(shiftDay("2027-03-09", 13), "2027-03-22");
  assert.equal(shiftDay("", 1), "");
});

test("both languages have every word, with Western digits and no AI words", () => {
  const texts = (o) => Object.values(o).flatMap((v) => (typeof v === "function" ? [v(30, "x")] : typeof v === "object" ? texts(v) : [v]));
  assert.deepEqual(Object.keys(TG.en), Object.keys(TG.ar));
  for (const text of [...texts({ ...TG.en, saveApp: (a) => TG.en.saveApp(String(a)) }), ...texts({ ...TG.ar, saveApp: (a) => TG.ar.saveApp(String(a)), about: (a, b) => TG.ar.about(String(a), b) })]) {
    assert.ok(text.trim());
    assert.doesNotMatch(text, /[٠-٩]|…|\b(AI|smart|assistant|notices?|knows?|reads?)\b/i);
  }
});
