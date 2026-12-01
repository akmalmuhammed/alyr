"use client";

// Checks, Proof, Answers and Set up on the shop's real Discovery API (workstream U2). Each reads
// what it draws, builds its view with the pure builders in screens.ts and passes the real
// endpoints as actions. Nothing here invents a value: what the API does not send is absent.

import { useCallback, useEffect, useRef, useState, type ReactNode } from "react";
import { discovery, type Fact, type Finding, type FirstPartyAnswer, type Place, type Proposal, type Run, type TeamMember } from "../discoveryApi";
import { sayError } from "../discoveryLogic";
import { approversOf } from "./adapter";
import { discovery2, type AnswersAnswer, type Pack } from "./api2";
import { T } from "./copy";
import { T2 } from "./copy2";
import type { D2Lang } from "./copy";
import { Answers } from "./Answers";
import { Checks, type ChecksHrefs } from "./Checks";
import { ErrorScreen, LoadingScreen } from "./frame";
import { GoogleMapsLink } from "./GoogleMapsLink";
import { GulfHours } from "./GulfHours";
import { Proof } from "./Proof";
import { Setup, type Choice, type SetupStage } from "./Setup";
import { buildAnswers, buildChecks, buildProof, knownFacts, type ChecksView, type ChangeReceipt, type ProofView } from "./screens";
import { Toast, type ToastData } from "./Toast";
import { whereOf, beforeAfter } from "./logic";
import { T4 } from "./copy4";
import { Ic } from "./icons";
import { Say, day } from "./parts";
import type { SourceState } from "./sourceState";
import type { CheckUp } from "./useCheckUp";

/** The foot of a page: ALYR's bar, with a toast in its lane when there is one. */
export type Foot = (toast: ReactNode) => ReactNode;
type Load<V> = { kind: "loading" } | { kind: "error"; message: string } | { kind: "ready"; value: V };

const POLL_MS = 2000;
const MAX_POLLS = 90;

/** Why no check-up starts from here, and the one step that works (a demo shop's sample). */
function SetupNote({ lang, source, canManage, onTurnOn, turningOn }: { lang: D2Lang; source: SourceState; canManage: boolean; onTurnOn: () => void; turningOn: boolean }) {
  if (source.canRun) return null;
  const t4 = T4[lang];
  return (
    <div className="d2s-nosource" role="note">
      <span className="d2s-caution-ic"><Ic name={source.recorded ? "eye" : "alert"} size="sm" /></span>
      <div><b>{source.recorded ? t4.recordedTag : T2[lang].noSourceTitle}</b><p>{source.recorded ? <><Say lang={lang}>{t4.recordedText(source.observedOn ? day(`${source.observedOn}T12:00:00Z`, lang) : "")}</Say>{source.old && source.daysOld !== null ? <> <Say lang={lang}>{t4.recordedOld(source.daysOld)}</Say></> : null} </> : null}<Say lang={lang}>{source.recorded ? t4.setupRecorded : source.demo ? t4.setupTurnOn : t4.setupNotConnected}</Say></p></div>
      {source.gate === "turnOn" && canManage ? <button className="d2-btn d2-btn-line d2-btn-sm" type="button" onClick={onTurnOn} disabled={turningOn}>{t4.turnOn}</button> : null}
    </div>
  );
}

/** Read a check-up until it is done or failed (at most three minutes). */
async function untilFinished(lang: D2Lang, run: Run, onStep: (run: Run) => void, stopped: () => boolean): Promise<Run> {
  let current = run;
  for (let i = 0; i < MAX_POLLS && (current.status === "queued" || current.status === "running"); i++) {
    await new Promise((done) => setTimeout(done, POLL_MS));
    if (stopped()) return current;
    try { current = await discovery.run(lang, run.id); onStep(current); } catch { /* the next read tries again */ }
  }
  return current;
}

function useToast() {
  const [toast, setToast] = useState<ToastData | null>(null);
  const timer = useRef<ReturnType<typeof setTimeout> | null>(null);
  const show = useCallback((title: string, body: string) => {
    if (timer.current) clearTimeout(timer.current);
    setToast({ id: Date.now(), title, body, undo: false });
    timer.current = setTimeout(() => setToast(null), 8000);
  }, []);
  useEffect(() => () => { if (timer.current) clearTimeout(timer.current); }, []);
  return { toast, show, hide: () => setToast(null) };
}

// ── Checks ─────────────────────────────────────────────

export function LiveChecks({ lang, tabs, foot, hrefs, source, checkup, notice }: { lang: D2Lang; tabs: ReactNode; foot: Foot; hrefs: ChecksHrefs; source: SourceState | null; checkup: CheckUp; notice?: ReactNode }) {
  const t2 = T2[lang];
  const [load, setLoad] = useState<Load<ChecksView>>({ kind: "loading" });
  const [own, setOwn] = useState<FirstPartyAnswer | null>(null);
  const [nextCheck, setNextCheck] = useState<string | null>(null);
  const { toast, show, hide } = useToast();
  const alive = useRef(true);
  useEffect(() => { alive.current = true; return () => { alive.current = false; }; }, []);

  const read = useCallback(async (): Promise<ChecksView | null> => {
    try {
      const [plus, checks, findings, packs, waiting, fp] = await Promise.all([
        discovery2.overview(lang),
        discovery.checks(lang).catch(() => null),
        discovery.findings(lang, { status: "open" }).catch(() => ({ items: [] })),
        discovery2.packs(lang).catch((): Pack[] => []),
        discovery.proposals(lang, { status: "proposed" }).catch(() => ({ items: [] as Proposal[] })),
        discovery.firstParty(lang).catch(() => null),
      ]);
      const view = buildChecks({ checks, findings: findings.items, packs, block: plus.checks, waiting: waiting.items, titles: { core: t2.groupCore, own: t2.groupOwn }, lang });
      if (alive.current) { setOwn(fp); setNextCheck(plus.asks?.nextCheckAt ?? null); setLoad({ kind: "ready", value: view }); }
      return view;
    } catch (e) {
      if (alive.current) setLoad({ kind: "error", message: sayError(e, lang) });
      return null;
    }
  }, [lang, t2]);

  useEffect(() => {
    const start = setTimeout(() => { void read(); }, 0);
    return () => clearTimeout(start);
  }, [read]);

  // A check-up that ended while the page was open: its results, said once.
  const seen = useRef(checkup.finished);
  useEffect(() => {
    if (checkup.finished === seen.current) return;
    seen.current = checkup.finished;
    const ended = checkup.last;
    const take = setTimeout(() => {
      void read().then((view) => {
        if (alive.current && ended?.status === "done" && view?.tally) show(t2.checkingDone, t2.checkingDoneBody(view.tally.matched, view.tally.measured));
      });
    }, 0);
    return () => clearTimeout(take);
  }, [checkup.finished, checkup.last, read, show, t2]);

  if (load.kind === "loading") return <LoadingScreen lang={lang} tabs={tabs} />;
  if (load.kind === "error") return <ErrorScreen lang={lang} tabs={tabs} message={load.message} onRetry={() => { setLoad({ kind: "loading" }); void read(); }} />;
  return (
    <Checks lang={lang} view={load.value} own={own} tabs={tabs} hrefs={hrefs} nextCheckAt={nextCheck} run={checkup.run} onCheckAgain={() => void checkup.start()} busy={checkup.starting} error={checkup.error}
      canRun={source?.canRun ?? false} recorded={source?.recorded ?? false} sample={source?.sample ?? false} notice={notice}
      foot={foot(toast ? <Toast toast={toast} lang={lang} onUndo={() => {}} onDismiss={hide} /> : null)} />
  );
}

// ── Proof ──────────────────────────────────────────────

type ProofData = { proposals: Proposal[]; done: Finding[]; team: TeamMember[] | null; sourceKind: string };

export function LiveProof({ lang, tabs, foot, onChanged, source, notice }: { lang: D2Lang; tabs: ReactNode; foot: Foot; onChanged?: () => void; source: SourceState | null; notice?: ReactNode }) {
  const [load, setLoad] = useState<Load<ProofData>>({ kind: "loading" });
  const [busy, setBusy] = useState<string | null>(null);
  const { toast, show, hide } = useToast();

  const read = useCallback(async () => {
    try {
      const [plus, all, done, team] = await Promise.all([
        discovery2.overview(lang),
        discovery.proposals(lang, { status: "all" }),
        discovery.findings(lang, { status: "done" }).catch(() => ({ items: [] })),
        discovery.team().catch(() => null),
      ]);
      setLoad({ kind: "ready", value: { proposals: all.items, done: done.items, team, sourceKind: plus.overview.source?.kind ?? "" } });
    } catch (e) {
      setLoad({ kind: "error", message: sayError(e, lang) });
    }
  }, [lang]);

  useEffect(() => {
    const start = setTimeout(() => { void read(); }, 0);
    return () => clearTimeout(start);
  }, [read]);

  if (load.kind === "loading") return <LoadingScreen lang={lang} tabs={tabs} />;
  if (load.kind === "error") return <ErrorScreen lang={lang} tabs={tabs} message={load.message} onRetry={() => { setLoad({ kind: "loading" }); void read(); }} />;
  const data = load.value;
  const view: ProofView = buildProof(data.proposals, data.done);
  const undo = async (r: ChangeReceipt) => {
    if (busy) return;
    setBusy(r.id);
    try {
      const next = await discovery.undo(lang, r.p.id);
      setLoad({ kind: "ready", value: { ...data, proposals: data.proposals.map((p) => (p.id === next.id ? next : p)) } });
      show(T[lang].toastUndone, T[lang].toastUndoneBody(beforeAfter(r.p, lang).before, whereOf(r.p.target, data.sourceKind)));
      onChanged?.();
    } catch (e) {
      show(T[lang].toastUndone, sayError(e, lang));
    } finally {
      setBusy(null);
    }
  };
  return (
    <Proof lang={lang} view={view} tabs={tabs} people={approversOf(data.team)} sourceKind={data.sourceKind} onUndo={(r) => void undo(r)} busyId={busy} notice={notice} sample={source?.sample ?? false}
      foot={foot(toast ? <Toast toast={toast} lang={lang} onUndo={() => {}} onDismiss={hide} /> : null)} />
  );
}

// ── Answers ────────────────────────────────────────────

export function LiveAnswers({ lang, tabs, foot, sample }: { lang: D2Lang; tabs: ReactNode; foot: Foot; sample: boolean }) {
  const [load, setLoad] = useState<Load<AnswersAnswer>>({ kind: "loading" });
  const [nextCheckAt, setNextCheckAt] = useState<string | null>(null);
  const read = useCallback(async () => {
    try {
      const [answers, plus] = await Promise.all([discovery2.answers(lang), discovery2.overview(lang).catch(() => null)]);
      setNextCheckAt(plus?.asks?.nextCheckAt ?? null);
      setLoad({ kind: "ready", value: answers });
    }
    catch (e) { setLoad({ kind: "error", message: sayError(e, lang) }); }
  }, [lang]);
  useEffect(() => {
    const start = setTimeout(() => { void read(); }, 0);
    return () => clearTimeout(start);
  }, [read]);
  if (load.kind === "loading") return <LoadingScreen lang={lang} tabs={tabs} />;
  if (load.kind === "error") return <ErrorScreen lang={lang} tabs={tabs} message={load.message} onRetry={() => { setLoad({ kind: "loading" }); void read(); }} />;
  return <Answers lang={lang} view={buildAnswers(load.value)} api={load.value} tabs={tabs} foot={foot(null)} nextCheckAt={nextCheckAt} sample={sample} />;
}

// ── Set up ─────────────────────────────────────────────

type SetupData = { packs: Pack[]; saved: Choice; chosen: boolean; place: Place | null; facts: Fact[]; sourceKind: string };

export function LiveSetup({ lang, canManage, onDone, tabs, source, onTurnOn, turningOn }: { lang: D2Lang; canManage: boolean; onDone: () => void; tabs?: ReactNode; source: SourceState | null; onTurnOn: () => void; turningOn: boolean }) {
  const t2 = T2[lang];
  const [load, setLoad] = useState<Load<SetupData>>({ kind: "loading" });
  const [choice, setChoice] = useState<Choice>({ family: null, trade: null });
  const [stage, setStage] = useState<SetupStage>("idle");
  const [error, setError] = useState("");
  const [saved, setSaved] = useState(false);
  const alive = useRef(true);
  useEffect(() => { alive.current = true; return () => { alive.current = false; }; }, []);

  const read = useCallback(async () => {
    try {
      const [packs, plus, places] = await Promise.all([discovery2.packs(lang), discovery2.overview(lang), discovery.places().catch((): Place[] => [])]);
      // The agent role may not read the business's pack (403): it sees the pack of the last check.
      const mine = canManage ? await discovery2.pack(lang).catch(() => null) : null;
      const saved: Choice = mine ? { family: mine.family, trade: mine.trade } : { family: plus.checks?.family ?? null, trade: plus.checks?.trade ?? null };
      const place = places[0] ?? null;
      const facts = place ? await discovery.facts(lang, place.id).catch((): Fact[] => []) : [];
      setChoice(saved);
      setLoad({ kind: "ready", value: { packs, saved, chosen: !!mine?.chosen, place, facts, sourceKind: plus.overview.source?.kind ?? "" } });
    } catch (e) {
      setLoad({ kind: "error", message: sayError(e, lang) });
    }
  }, [lang, canManage]);

  useEffect(() => {
    const start = setTimeout(() => { void read(); }, 0);
    return () => clearTimeout(start);
  }, [read]);

  // Where no check-up starts from here, the kind is kept and nothing else happens.
  const saveOnly = !!source && !source.canRun;
  const saveKind = useCallback(async () => {
    if (load.kind !== "ready" || !choice.family || stage !== "idle") return;
    setError("");
    setSaved(false);
    setStage("saving");
    try {
      await discovery2.setPack(lang, choice.family, choice.trade);
      if (alive.current) setSaved(true);
    } catch (e) {
      setError(sayError(e, lang) || t2.saveFailed);
    } finally {
      setStage("idle");
    }
  }, [load, choice, stage, lang, t2]);

  const checkNow = useCallback(async () => {
    if (load.kind !== "ready" || !choice.family || (stage !== "idle" && stage !== "done")) return;
    setError("");
    setStage("saving");
    try {
      const data = load.value;
      if (!data.chosen || data.saved.family !== choice.family || data.saved.trade !== choice.trade) await discovery2.setPack(lang, choice.family, choice.trade);
      const started = await discovery.startRun(lang);
      setStage(started.status === "queued" ? "queued" : "running");
      const done = await untilFinished(lang, started, (r) => { if (alive.current) setStage(r.status === "queued" ? "queued" : "running"); }, () => !alive.current);
      if (!alive.current) return;
      if (done.status === "done") { setStage("done"); onDone(); }
      else { setStage("idle"); setError(t2.runFailed); }
    } catch (e) {
      setStage("idle");
      setError(sayError(e, lang) || t2.saveFailed);
    }
  }, [load, choice, stage, lang, onDone, t2]);

  if (load.kind === "loading") return <LoadingScreen lang={lang} tabs={tabs} />;
  if (load.kind === "error") return <ErrorScreen lang={lang} tabs={tabs} message={load.message} onRetry={() => { setLoad({ kind: "loading" }); void read(); }} />;
  const data = load.value;
  return (
    <Setup lang={lang} packs={data.packs} choice={choice} onChoose={(next) => { setSaved(false); setChoice(next); }} canManage={canManage} tabs={tabs}
      google={<><GoogleMapsLink lang={lang} canManage={canManage} /><GulfHours lang={lang} canManage={canManage} /></>}
      known={knownFacts({ place: data.place, facts: data.facts, sourceKind: data.sourceKind, lang })}
      stage={stage} error={error} onCheckNow={() => void (saveOnly ? saveKind() : checkNow())}
      note={source ? <SetupNote lang={lang} source={source} canManage={canManage} onTurnOn={onTurnOn} turningOn={turningOn} /> : null} noSource={!!source && !source.connected} recorded={!!source?.recorded} saveOnly={saveOnly} saved={saved} />
  );
}
