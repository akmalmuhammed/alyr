// The states a real business can be in, read from the overview; the addresses the new look answers;
// and the section default (agent P5). Run: node --test "app/**/*.test.mjs".

import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { resolveUi } from "../uiChoice.ts";
import { confirmedFor } from "./adapter.ts";
import { T } from "./copy.ts";
import { T4 } from "./copy4.ts";
import { buildProof, receiptOf } from "./screens.ts";
import { showsCount } from "./logic.ts";
import { askFirst, opensOnSetup, readAddress, sourceStateOf } from "./sourceState.ts";

const NB = " ";
const none = { open: 0, skipped: 0, owner_done: 0, verified: 0 };
const run = (status, more = {}) => ({ id: "r", status, trigger: "manual", score: null, score_parts: null, started_at: null, finished_at: null, error: null, steps: [], ...more });
const overview = (more = {}) => ({
  has_connection: true, source: { kind: "sample", observed_on: null, days_old: null, old: false }, demo: true, has_run: true, last_run: run("done"), score: 80,
  headline: "", score_parts: null, counts: { ...none, open: 3 }, next: null, up_next: [], done: [], delta: null, proposals: null, ...more,
});
const manual = { kind: "manual", observed_on: "2026-11-10", days_old: 19, old: true };
const nothing = { has_run: false, last_run: null, score: null, counts: none };

test("Discovery opens in the new look; every other section keeps the classic one", () => {
  const registry = readFileSync(new URL("../sectionRegistry.ts", import.meta.url), "utf8");
  const defaults = Object.fromEntries([...registry.matchAll(/key: "([a-z-]+)".*?defaultUi: ([12])/g)].map((m) => [m[1], Number(m[2])]));
  assert.equal(defaults.discovery, 2);
  for (const [key, ui] of Object.entries(defaults)) if (key !== "discovery") assert.equal(ui, 1, key);
  // The classic look is still one press away, and the choice is remembered on the device.
  assert.equal(resolveUi("discovery", null, {}, defaults.discovery), 2);
  assert.equal(resolveUi("discovery", 1, {}, defaults.discovery), 1);
  assert.equal(resolveUi("discovery", null, { discovery: 1 }, defaults.discovery), 1);
});

test("a real shop with no source: ALYR sets it up, and nothing can be started here", () => {
  const s = sourceStateOf(overview({ ...nothing, has_connection: false, source: null, demo: false }));
  assert.equal(s.gate, "notConnected");
  assert.equal(s.canRun, false);
  assert.equal(opensOnSetup(s, true, false), false, "Set up would lead to a refusal");
});

test("only a demo shop is offered the sample, and only a demo shop may run it", () => {
  assert.equal(sourceStateOf(overview({ ...nothing, has_connection: false, source: null })).gate, "turnOn");
  assert.equal(sourceStateOf(overview()).canRun, true);
  assert.equal(sourceStateOf(overview({ demo: false })).canRun, false);
});

test("a recorded source: whose look and which day, old when the API says so, no check-up from here", () => {
  const s = sourceStateOf(overview({ source: manual, demo: false }));
  assert.deepEqual([s.recorded, s.observedOn, s.daysOld, s.old, s.canRun, s.gate], [true, "2026-11-10", 19, true, false, null]);
  assert.equal(sourceStateOf(overview({ source: { ...manual, days_old: 14, old: false } })).old, false);
  assert.equal(sourceStateOf(overview({ ...nothing, source: manual, demo: false })).gate, "firstLook");
});

test("no check-up yet, a first one that failed, one running", () => {
  const first = sourceStateOf(overview(nothing));
  assert.equal(first.gate, "noRun");
  assert.equal(opensOnSetup(first, true, false), true);
  assert.equal(opensOnSetup(first, false, false), false, "staff never land on Set up");
  const failed = sourceStateOf(overview({ ...nothing, has_run: true, last_run: run("failed", { error: "It stopped." }) }));
  assert.equal(failed.gate, "noRun");
  assert.equal(failed.failed.error, "It stopped.");
  const later = sourceStateOf(overview({ last_run: run("failed") }));
  assert.equal(later.gate, null, "what was found before is still there");
  assert.ok(later.failed);
  assert.equal(sourceStateOf(overview({ last_run: run("running") })).running.status, "running");
  assert.equal(sourceStateOf(overview()).running, null);
});

const at = (query, canManage = true) => { const p = new URLSearchParams(query); return readAddress((k) => p.get(k), canManage); };

test("the new look answers its own addresses and the classic ones WhatsApp and the search carry", () => {
  assert.equal(at("").page, null);
  assert.equal(at("tab=proof").page, "proof");
  assert.equal(at("tab=elsewhere").page, null);
  assert.deepEqual(at("view=proposals&p=abc&edit=1"), { page: "week", askId: "abc", edit: true });
  assert.equal(at("view=todo&finding=f1").page, "checks");
  for (const key of ["reviews", "reports", "settings"]) {
    assert.equal(at(`view=${key}`).page, key);
    assert.equal(at(`tab=${key}`).page, key);
  }
  assert.equal(at("view=settings", false).page, "week", "staff are not given Settings");
  assert.equal(at("tab=settings", false).page, "week");
});

test("the ask an address names comes first; an unknown one changes nothing", () => {
  const asks = [{ p: { id: "a" } }, { p: { id: "b" } }];
  assert.deepEqual(askFirst(asks, "b").map((x) => x.p.id), ["b", "a"]);
  assert.deepEqual(askFirst(asks, "z").map((x) => x.p.id), ["a", "b"]);
  assert.deepEqual(askFirst(asks, null).map((x) => x.p.id), ["a", "b"]);
});

test("the ask's own line writes the confirmed phone as people write it", () => {
  const p = { field: "phone", location: { id: "l" }, after: { text: "" } };
  const fact = { location_id: "l", key: "phone", value: { phone: "+97455550112" }, text: "", source: "sample", confirmed_by_name: "", confirmed_at: null, default: false };
  for (const lang of ["en", "ar"]) {
    const said = confirmedFor(p, [fact], lang).text;
    assert.equal(said, `+974${NB}5555${NB}0112`);
    assert.ok(T[lang].sampleConfirmedValue(said).includes(said));
    assert.ok(!/\+974\d{8}/.test(T[lang].sampleConfirmedValue(said)));
  }
  // The API's own words come first when it sends them.
  assert.equal(confirmedFor(p, [{ ...fact, text: `+974${NB}5555${NB}0199` }], "ar").text, `+974${NB}5555${NB}0199`);
  assert.equal(confirmedFor({ ...p, field: "whatsapp_link" }, [{ ...fact, key: "whatsapp" }], "en").text, `+974${NB}5555${NB}0112`);
});

test("a website ask closed as the owner's step keeps a receipt that says so", () => {
  const r = receiptOf({ id: "p", status: "expired", expire_reason: "owner_step", closed_at: "2026-11-29T08:00:00Z", proposed_at: "2026-11-20T08:00:00Z" });
  assert.deepEqual([r.kind, r.status, r.when], ["step", "step", "2026-11-29T08:00:00Z"]);
});

test("the states' words: the same keys in both languages, no AI words, counts that agree", () => {
  assert.deepEqual(Object.keys(T4.en), Object.keys(T4.ar));
  const flat = (o) => Object.values(o).flatMap((v) => (typeof v === "string" ? [v] : typeof v === "function" ? [] : flat(v)));
  for (const lang of ["en", "ar"]) {
    for (const text of flat(T4[lang])) assert.ok(!/\b(AI|smart|assistant|learns?|predicts?|notices?)\b/i.test(text), text);
  }
  for (const text of flat(T4.ar)) assert.match(text, /[؀-ۿ]/);
  assert.ok(T4.ar.recordedOld(15).includes(`15${NB}يوماً`));
  assert.equal(T4.ar.yours(2), "أمران لا يغيّرهما إلا أنت.");
  assert.equal(T4.en.yours(1), `1${NB}thing only you can change.`);
  assert.ok(T4.en.recordedOld(16).includes(`16${NB}days`));
});

test("the season ask has a short name of its own in both languages", () => {
  assert.equal(T.en.ownerName.season_due, "the season hours to confirm");
  assert.equal(T.ar.ownerName.season_due, "تأكيد ساعات الموسم");
  for (const lang of ["en", "ar"]) assert.ok(!/[:：]/.test(T[lang].ownerName.season_due));
});

test("with nothing decided, the foot speaks of decisions, so it never contradicts a changed count", () => {
  assert.equal(T.en.since(0), "Nothing was approved or marked done since last week.");
  assert.ok(!/change/i.test(T.en.since(0)));
  assert.match(T.ar.since(0), /يُوافَق/);
});

test("the bar's count agrees with its noun: none, one, two, a few, many", () => {
  const bar = (n, lang) => (n === 0 ? T[lang].noAsks : `${showsCount(n, lang) ? `${n} ` : ""}${T[lang].askWord(n)}`);
  assert.deepEqual([0, 1, 2, 3].map((n) => bar(n, "en")), ["No asks waiting", "1 ask waiting", "2 asks waiting", "3 asks waiting"]);
  assert.deepEqual([0, 1, 2, 3, 10, 11].map((n) => bar(n, "ar")),
    ["لا قرارات بانتظارك", "قرار واحد بانتظارك", "قراران بانتظارك", "3 قرارات بانتظارك", "10 قرارات بانتظارك", "11 قراراً بانتظارك"]);
});

test("a season is the owner's word: never counted as matching, on Proof", () => {
  const f = { id: "s", rule_id: "season_due", kind: "owner", status: "verified", last_seen_at: "2026-12-18T08:00:00Z" };
  const v = buildProof([], [f]);
  assert.equal(v.receipts.length, 1);
  assert.equal(v.matches, 0);
  assert.equal(buildProof([], [{ ...f, rule_id: "photos_few" }]).matches, 1);
});

test("the one open item is the ask card: a season in front, never a fan of one", () => {
  const week = readFileSync(new URL("./ThisWeek.tsx", import.meta.url), "utf8");
  assert.match(week, /const front = current \? null : owner\[0\] \?\? null;/);
  assert.match(week, /owner=\{behind\}/);
  assert.equal(T4.en.seasonDone, "My hours are set");
  assert.equal(T4.ar.seasonDone, "ساعاتي مضبوطة");
  for (const lang of ["en", "ar"]) assert.ok(!/check|الفحص/.test(T4[lang].seasonFoot), "no check sees a season's hours");
});
