"use client";

// This week on the shop's real Discovery API: reads the overview (with the loop's `asks` block, at
// most three open asks, and the `checks` block with the check-up before), the changes of the last
// days, the checks, the team (for who may approve) and the facts of the first ask's place, builds
// the view, and passes the real endpoints as actions. Nothing here invents a value: what the API
// does not send yet is simply absent (adapter.ts `Extras`).

import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { discovery } from "../discoveryApi";
import { sayError, viewHref } from "../discoveryLogic";
import { buildThisWeek, type ThisWeekView } from "./adapter";
import { discovery2 } from "./api2";
import type { D2Lang } from "./copy";
import { ThisWeek, type ThisWeekActions } from "./ThisWeek";
import { ErrorState, LoadingState } from "./States";
import { oneDay } from "./logic";
import { askFirst } from "./sourceState";
import { focusFor, ownRecords, type OwnRecordsView } from "./ownLogic";

type Load = { kind: "loading" } | { kind: "error"; message: string } | { kind: "ready"; view: ThisWeekView; now: number; own: OwnRecordsView | null };

export type WeekHrefs = { checks: string; proof: string; reports: string; settings: string };

/** `tabs`: Discovery v2's tabs (U2), drawn above the brief; `notice`: whose look is shown, a check-up
 * that is going or one that did not finish; `finished` moves when a check-up ends (read again). */
export function LiveThisWeek({ lang, onSearch, tabs, notice, hrefs, canManage, finished, askId, edit, onClosedAsk, onCount }: {
  lang: D2Lang; onSearch?: () => void; tabs?: ReactNode; notice?: ReactNode; hrefs: WeekHrefs;
  canManage: boolean; finished: number;
  /** The ask an address names (WhatsApp's link), and whether to open its "Change it". */
  askId: string | null; edit: boolean;
  /** The named ask was already decided: its receipt is on Proof. */
  onClosedAsk: () => void;
  /** The open asks left (the tab's count), each time it changes. */
  onCount?: (count: number) => void;
}) {
  const [load, setLoad] = useState<Load>({ kind: "loading" });

  // The named ask is looked for once: after a decision in this visit the page stays where it is.
  const settled = useRef(false);

  const read = useCallback(async () => {
    try {
      const [plus, recent, checks, team, open] = await Promise.all([
        discovery2.overview(lang),
        discovery.proposals(lang, { status: "done" }),
        discovery.checks(lang).catch(() => null),
        discovery.team().catch(() => null),
        discovery.findings(lang, { status: "open" }).then((a) => a.items).catch(() => undefined),
      ]);
      // An API without the loop's `asks` block: every waiting proposal, as before.
      const waiting = plus.asks ? [] : (await discovery.proposals(lang, { status: "proposed" })).items;
      const asked = plus.asks ? plus.asks.open.flatMap((i) => (i.kind === "proposal" ? [i.proposal] : [])) : waiting.filter((p) => p.status === "proposed");
      // The ask in front: the one the address names, else the API's first.
      const first = asked.find((p) => p.id === askId) ?? asked[0];
      // ALYR's own records, with the last 4 of the weekday the first ask changes when it is an hours ask.
      const [facts, fp] = await Promise.all([
        first?.location ? discovery.facts(lang, first.location.id).catch(() => []) : Promise.resolve([]),
        discovery.firstParty(lang, first?.field === "hours" ? first.id : undefined).catch(() => null),
      ]);
      const now = Date.now();
      const firstParty = Object.fromEntries((first ? [first] : []).flatMap((p) => {
        const focus = focusFor(fp, p, oneDay(p));
        return focus ? [[p.id, focus]] : [];
      }));
      const view = buildThisWeek({ overview: plus.overview, asks: plus.asks, block: plus.checks, waiting, recent: recent.items, checks, facts, team, open, now, lang, extras: { firstParty } });
      setLoad({ kind: "ready", now, own: ownRecords(fp), view: { ...view, asks: askFirst(view.asks, askId) } });
      if (askId && !view.asks.some((a) => a.p.id === askId) && !settled.current) {
        const named = await discovery.proposal(lang, askId).catch(() => null);
        if (named && named.status !== "proposed") onClosedAsk();
      }
      settled.current = true;
    } catch (error) {
      setLoad({ kind: "error", message: sayError(error, lang) });
    }
  }, [lang, askId, onClosedAsk]);

  useEffect(() => {
    const start = setTimeout(() => { void read(); }, 0);
    return () => clearTimeout(start);
  }, [read, finished]);

  if (load.kind === "loading") return <LoadingState lang={lang} />;
  if (load.kind === "error") return <ErrorState lang={lang} message={load.message} onRetry={() => { setLoad({ kind: "loading" }); void read(); }} />;

  const actions: ThisWeekActions = {
    approve: (p) => discovery.approve(lang, p.id, p.change_hash),
    // "Not now": back after 14 days, only if a check still finds it (the loop).
    decline: (p) => discovery.decline(lang, p.id, "not_now"),
    undo: (p) => discovery.undo(lang, p.id),
    read: (p) => discovery.proposal(lang, p.id),
    skip: canManage ? async (f) => { await discovery.setStatus(lang, f.id, "skipped"); } : undefined,
    markDone: canManage ? async (f) => { await discovery.setStatus(lang, f.id, "owner_done"); } : undefined,
    // A quiet read after each decision: the counts and the asks are the API's again.
    refresh: () => { void read(); },
    changeAfter: (p, after) => discovery.change(lang, p.id, p.change_hash, after),
    onSearch,
    hrefs: { checks: hrefs.checks, changes: hrefs.proof, reports: hrefs.reports, settings: hrefs.settings, classic: `${viewHref("home")}?ui=1` },
    sayError: (error) => sayError(error, lang),
  };
  return <ThisWeek lang={lang} view={load.view} actions={actions} now={load.now} tabs={tabs} notice={notice} initial={{ edit: edit && !!askId && load.view.asks[0]?.p.id === askId }} onCount={onCount} own={load.own} />;
}
