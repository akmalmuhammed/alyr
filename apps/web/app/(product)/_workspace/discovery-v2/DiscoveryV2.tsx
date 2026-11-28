"use client";

// Discovery v2 in the workspace: This week · Checks · Answers · Proof as tabs (a segmented
// control), Set up (the kind of business), and Reviews · Reports · Settings beside the tabs. The page
// shown is in the address, so a tab can be linked and opened in a new tab. The overview is read once
// here: the tabs' count, ALYR's bar, and the state the business is in (`sourceState.ts`), which every
// page then says the same way. Before there is anything to show, This week and Checks are that state
// (`Gate.tsx`). A business that was never checked and whose kind was never chosen opens on Set up
// (owner and admin, where a check-up can start); everyone else opens on This week.

import { useCallback, useEffect, useState, type ReactNode } from "react";
import { discovery } from "../discoveryApi";
import { sayError } from "../discoveryLogic";
import { AgentBar } from "./AgentBar";
import { discovery2 } from "./api2";
import type { D2Lang } from "./copy";
import { LoadingScreen, Tabs } from "./frame";
import { FailedNote, GateScreen, RecordedNote, RunNote } from "./Gate";
import { LiveAnswers, LiveChecks, LiveProof, LiveSetup } from "./LiveScreens";
import { LiveThisWeek } from "./LiveThisWeek";
import { MoreNav, MoreScreen } from "./MoreScreens";
import { T4 } from "./copy4";
import { MORE_KEYS, opensOnSetup, sourceStateOf, type Address, type MoreKey, type PageKey, type SourceState } from "./sourceState";
import { useCheckUp } from "./useCheckUp";

/** The address of a page of Discovery v2. This week is the plain section address. */
export const pageHref = (page: PageKey) => (page === "week" ? "/app/discovery" : `/app/discovery?tab=${page}`);

export function DiscoveryV2({ lang, address, go, canManage, onSearch }: {
  lang: D2Lang;
  /** `page` is null when the address names none: it is worked out once the overview is read. */
  address: Address;
  go: (page: PageKey) => void;
  canManage: boolean;
  onSearch?: () => void;
}) {
  const { page, askId, edit } = address;
  const [waiting, setWaiting] = useState(0);
  const [nextCheckAt, setNextCheckAt] = useState<string | null>(null);
  const [hasRun, setHasRun] = useState(true);
  const [source, setSource] = useState<SourceState | null>(null);
  const [ready, setReady] = useState(false);
  const [turningOn, setTurningOn] = useState(false);
  const [turnOnError, setTurnOnError] = useState("");

  // Read again after a decision or a check-up: the count, the bar and the state are the API's.
  const recount = useCallback(async (): Promise<SourceState | null> => {
    try {
      const plus = await discovery2.overview(lang);
      const state = sourceStateOf(plus.overview);
      // The open asks (at most three, the loop), not every proposal waiting behind them.
      // A source ALYR recorded asks nothing.
      setWaiting(state.recorded ? 0 : plus.asks ? plus.asks.open.length : plus.overview.proposals?.waiting ?? 0);
      setNextCheckAt(state.recorded ? null : plus.asks?.nextCheckAt ?? null);
      setHasRun(plus.overview.has_run);
      setSource(state);
      return state;
    } catch { return null; /* the page itself says what went wrong */ }
  }, [lang]);
  const refresh = useCallback(async () => { await recount(); }, [recount]);
  const checkup = useCheckUp(lang, source?.running ?? null, refresh);

  /** Set up first, once, for a business never checked whose kind was never chosen. */
  const maybeSetup = useCallback(async (state: SourceState | null, ran: boolean) => {
    if (!state || !opensOnSetup(state, canManage, ran)) return false;
    const mine = await discovery2.pack(lang).catch(() => null);
    return !!mine && !mine.chosen;
  }, [canManage, lang]);

  useEffect(() => {
    let live = true;
    (async () => {
      const state = await recount();
      if (!live) return;
      if (page === null && state && state.gate === "noRun" && !state.failed && !state.running && await maybeSetup(state, false)) {
        // Opens on Set up once, through the address, so the tabs work as usual afterwards.
        if (live) { setReady(true); go("setup"); }
        return;
      }
      if (live) setReady(true);
    })();
    return () => { live = false; };
    // The opening page is worked out once per language; `page` and `go` are read, not watched.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [recount, maybeSetup]);

  const shown: PageKey = page ?? "week";
  // Each page change reads the count again: a check-up or a decision elsewhere may have changed it.
  useEffect(() => {
    if (shown === "week") return;
    const id = setTimeout(() => { void recount(); }, 0);
    return () => clearTimeout(id);
  }, [shown, recount]);

  const turnOn = useCallback(async () => {
    setTurningOn(true);
    setTurnOnError("");
    try {
      await discovery.setConnection("sample", true);
      const state = await recount();
      if (await maybeSetup(state, false)) go("setup");
    } catch (e) {
      setTurnOnError(sayError(e, lang));
    } finally {
      setTurningOn(false);
    }
  }, [recount, maybeSetup, go, lang]);
  const toProof = useCallback(() => go("proof"), [go]);

  const more = (MORE_KEYS as readonly string[]).includes(shown) ? (shown as MoreKey) : null;
  const onboarding = shown === "setup" && !hasRun && !!source?.canRun;
  const tabs = onboarding ? null : (
    <div className="d2s-tabsrow">
      <Tabs lang={lang} current={shown === "setup" || more ? null : (shown as "week" | "checks" | "answers" | "proof")} waiting={waiting} hrefOf={pageHref} onGo={go} />
      <MoreNav lang={lang} current={more} canManage={canManage} hrefOf={pageHref} />
    </div>
  );
  const foot = useCallback((toast: ReactNode) => (
    <AgentBar lang={lang} asks={waiting} latest="" nextCheckAt={nextCheckAt} onSearch={onSearch ?? (() => {})} onAsks={() => go("week")} toast={toast} />
  ), [lang, waiting, nextCheckAt, onSearch, go]);

  if (!ready) return <LoadingScreen lang={lang} tabs={page === null ? undefined : tabs} />;

  if (source?.gate && (shown === "week" || shown === "checks")) {
    return <GateScreen lang={lang} gate={source.gate} source={source} checkup={checkup} canManage={canManage} tabs={tabs} foot={foot(null)} onTurnOn={() => void turnOn()} turningOn={turningOn} error={turnOnError} />;
  }
  const recorded = <RecordedNote lang={lang} source={source} />;
  // A check-up that did not finish, until the next one is going; the button only where one may start.
  const failed = source?.failed && !checkup.run
    ? <FailedNote lang={lang} run={source.failed} action={source.canRun ? <button className="d2-btn d2-btn-line d2-btn-sm" type="button" onClick={() => void checkup.start()} disabled={checkup.starting}>{T4[lang].tryAgain}</button> : null} />
    : null;
  if (more) return <MoreScreen key={more} lang={lang} page={more} tabs={tabs} foot={foot(null)} source={source} />;
  switch (shown) {
    case "checks":
      return <LiveChecks lang={lang} tabs={tabs} foot={foot} source={source} checkup={checkup} notice={<>{recorded}{failed}</>} hrefs={{
        week: pageHref("week"), setup: canManage ? pageHref("setup") : null,
        connections: canManage && source?.sample ? "/app/connections" : null,
      }} />;
    case "answers":
      return <LiveAnswers lang={lang} tabs={tabs} foot={foot} sample={!!source?.sample} />;
    case "proof":
      return <LiveProof lang={lang} tabs={tabs} foot={foot} source={source} notice={recorded} onChanged={() => void recount()} />;
    case "setup":
      return <LiveSetup lang={lang} canManage={canManage} tabs={tabs} source={source} onTurnOn={() => void turnOn()} turningOn={turningOn} onDone={() => { void recount(); go("checks"); }} />;
    default:
      return <LiveThisWeek lang={lang} onSearch={onSearch} tabs={tabs} canManage={canManage} finished={checkup.finished} askId={askId} edit={edit} onClosedAsk={toProof} onCount={setWaiting}
        notice={<>{recorded}{failed}<RunNote lang={lang} checkup={checkup} recorded={!!source?.recorded} />{checkup.error ? <p className="d2s-error" role="alert">{checkup.error}</p> : null}</>}
        hrefs={{ checks: pageHref("checks"), proof: pageHref("proof"), reports: pageHref("reports"), settings: canManage ? pageHref("settings") : pageHref("week") }} />;
  }
}
