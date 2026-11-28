// Which state a real business is in (agent P5): what its source is, whether a check-up may be
// started from here, and what a page draws before there is anything to show. Read from the overview
// alone, so every page of Discovery says the same thing. Also which page an address names, the
// classic `?view=` addresses included: WhatsApp asks and the workspace's search still carry them.
//
// Plain TypeScript with no React: `sourceState.test.mjs` runs it under `node --test`.

import { isRunning, readView } from "../discoveryLogic.ts";
import type { Overview, Run } from "../discoveryApi.ts";

/** Before there is anything to show: not connected (ALYR sets it up), a demo shop's sample to turn
 * on, ALYR's first look (a recorded source), or the first check-up not run yet. */
export type Gate = "notConnected" | "turnOn" | "firstLook" | "noRun";

export type SourceState = {
  kind: string;
  connected: boolean;
  demo: boolean;
  sample: boolean;
  /** Recorded by ALYR staff by hand: no check-up starts from here and no change is asked. */
  recorded: boolean;
  observedOn: string | null;
  daysOld: number | null;
  /** Recorded over 14 days ago (the API decides). */
  old: boolean;
  /** A check-up may be started from this workspace. */
  canRun: boolean;
  gate: Gate | null;
  running: Run | null;
  /** The last check-up, when it did not finish. */
  failed: Run | null;
};

export function sourceStateOf(o: Overview): SourceState {
  const kind = o.source?.kind ?? "";
  const sample = o.has_connection && kind === "sample";
  const recorded = o.has_connection && kind === "manual";
  const c = o.counts;
  // A first check-up that failed leaves nothing to show: the page as before it, plus the failure.
  const worked = o.last_run?.status === "done" || o.score !== null || c.open + c.skipped + c.owner_done + c.verified > 0;
  let gate: Gate | null = null;
  if (!o.has_connection) gate = o.demo ? "turnOn" : "notConnected";
  else if (!worked) gate = recorded ? "firstLook" : "noRun";
  return {
    kind, connected: o.has_connection, demo: o.demo, sample, recorded,
    observedOn: recorded ? o.source?.observed_on ?? null : null,
    daysOld: recorded ? o.source?.days_old ?? null : null,
    old: recorded && o.source?.old === true,
    // The made-up sample runs only in a shop ALYR marked as a demo shop (409 `sample_not_allowed`).
    canRun: o.has_connection && !recorded && (!sample || o.demo),
    gate,
    running: isRunning(o.last_run) ? o.last_run : null,
    failed: o.last_run?.status === "failed" ? o.last_run : null,
  };
}

/** Set up opens first for an owner or an admin whose business was never checked, and only where a
 * check-up can start: elsewhere Set up would lead to a refusal. */
export const opensOnSetup = (s: SourceState, canManage: boolean, hasRun: boolean): boolean => canManage && !hasRun && s.canRun;

// ── addresses ───────────────────────────────────────────

export const MORE_KEYS = ["reviews", "reports", "settings"] as const;
export type MoreKey = (typeof MORE_KEYS)[number];
export type PageKey = "week" | "checks" | "answers" | "proof" | "setup" | MoreKey;
export const PAGE_KEYS: readonly PageKey[] = ["week", "checks", "answers", "proof", "setup", ...MORE_KEYS];

export type Address = { page: PageKey | null; askId: string | null; edit: boolean };

/** What an address asks for. `tab` is this look's own; `view` is the classic one's. */
export function readAddress(get: (name: string) => string | null, canManage: boolean): Address {
  const tab = get("tab");
  const askId = get("p") || null;
  const edit = get("edit") === "1";
  if (tab && (PAGE_KEYS as readonly string[]).includes(tab)) {
    return { page: tab === "settings" && !canManage ? "week" : (tab as PageKey), askId, edit };
  }
  const view = get("view");
  if (!view) return { page: askId ? "week" : null, askId, edit };
  const read = readView(view, canManage);
  const page: PageKey = read === "todo" ? "checks" : read === "home" || read === "proposals" ? "week" : read;
  return { page, askId, edit };
}

/** The asks with the one an address names first; unchanged when it is not among them. */
export function askFirst<A extends { p: { id: string } }>(asks: readonly A[], id: string | null): A[] {
  const named = id ? asks.find((a) => a.p.id === id) : undefined;
  return named ? [named, ...asks.filter((a) => a !== named)] : [...asks];
}
