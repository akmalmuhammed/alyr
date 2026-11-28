"use client";

// What a page of Discovery draws for a real business (agent P5), beside or instead of its content:
// the whole page before there is anything to show (not connected, a demo shop's sample to turn on,
// ALYR's first look, the first check-up), the note that says ALYR recorded what is shown, a check-up
// that is running, and one that did not finish. Every state says only what is true, and only a step
// that works is a button.

import { useEffect, useState, type ReactNode } from "react";
import { discovery, type Run } from "../discoveryApi";
import { inOrder, stepText } from "../discoveryLogic";
import { CheckingCard } from "./Checks";
import type { D2Lang } from "./copy";
import { T4 } from "./copy4";
import { ScreenFrame, SkeletonGroups } from "./frame";
import { Ic } from "./icons";
import { Say, day } from "./parts";
import type { Gate, SourceState } from "./sourceState";
import type { CheckUp } from "./useCheckUp";

/** "2026-11-10" as the reader writes it: noon of that day, so no time zone moves it. */
export const observedDay = (iso: string | null, lang: D2Lang): string => (iso ? day(`${iso}T12:00:00Z`, lang) : "");

/** Whose look is shown and which day it was; over 14 days old says so. Nothing for any other source. */
export function RecordedNote({ lang, source }: { lang: D2Lang; source: SourceState | null }) {
  if (!source?.recorded) return null;
  const t = T4[lang];
  return (
    <div className="d2-note" role="note">
      <span className="d2-note-tag"><Ic name="eye" size="xs" />{t.recordedTag}</span>
      <p><Say lang={lang}>{t.recordedText(observedDay(source.observedOn, lang))}</Say>{source.old && source.daysOld !== null ? <> <b><Say lang={lang}>{t.recordedOld(source.daysOld)}</Say></b></> : null}</p>
    </div>
  );
}

/** A check-up that is going, wherever it was started; slow after four minutes. */
export function RunNote({ lang, checkup, recorded }: { lang: D2Lang; checkup: CheckUp; recorded: boolean }) {
  if (!checkup.run) return null;
  const t = T4[lang];
  return (
    <>
      <CheckingCard lang={lang} run={checkup.run} recorded={recorded} />
      {checkup.slow ? (
        <div className="d2-note" role="status">
          <p><b>{t.slowTitle}</b> {t.slowText}</p>
          <button className="d2-btn d2-btn-line d2-btn-sm" type="button" onClick={checkup.look}><Ic name="refresh" size="sm" />{t.lookAgain}</button>
        </div>
      ) : null}
    </>
  );
}

/** The last check-up did not finish: what stopped it, that nothing changed, and what ran before. */
export function FailedNote({ lang, run, action }: { lang: D2Lang; run: Run | null; action?: ReactNode }) {
  const t = T4[lang];
  const id = run?.id ?? "";
  // The overview's run carries no steps: the log is read once, when this shows.
  const [detail, setDetail] = useState<Run | null>(null);
  useEffect(() => {
    if (!id) return;
    let live = true;
    discovery.run(lang, id).then((r) => { if (live) setDetail(r); }).catch(() => { /* the sentence stands without its log */ });
    return () => { live = false; };
  }, [id, lang]);
  if (!run) return null;
  const read = detail?.id === run.id ? detail : null;
  const reason = read?.error ?? run.error;
  const steps = inOrder(read?.steps ?? run.steps);
  return (
    <section className="d2-note d2-note-bad" role="alert">
      <div className="d2-note-main">
        <p><b><Ic name="alert" size="sm" />{t.failedTitle}</b> {t.failedText}</p>
        {reason ? <p><Say lang={lang}>{t.reason(reason)}</Say></p> : null}
        {steps.length ? (
          <details className="d2-log">
            <summary>{t.failedLog}</summary>
            <ol>
              {steps.map((step) => {
                const said = stepText(step, lang);
                return <li key={step.seq} dir={said.foreign ? "ltr" : undefined} lang={said.foreign ? "en" : undefined}>{said.text}{step.ok ? null : <> · {t.stepNotDone}</>}</li>;
              })}
            </ol>
          </details>
        ) : null}
      </div>
      {action}
    </section>
  );
}

export type GateProps = {
  lang: D2Lang;
  gate: Gate;
  source: SourceState;
  checkup: CheckUp;
  canManage: boolean;
  tabs: ReactNode;
  foot?: ReactNode;
  /** A demo shop's sample (owner or admin). */
  onTurnOn: () => void;
  turningOn: boolean;
  error: string;
};

/** The whole page before there is anything to show. */
export function GateScreen({ lang, gate, source, checkup, canManage, tabs, foot, onTurnOn, turningOn, error }: GateProps) {
  const t = T4[lang];
  const [title, text] = {
    notConnected: [t.notConnectedTitle, t.notConnectedText],
    turnOn: [t.turnOnTitle, t.turnOnText],
    firstLook: [t.firstLookTitle, t.firstLookText],
    noRun: [t.noRunTitle, t.noRunText],
  }[gate];
  const running = !!checkup.run;
  const said = error || checkup.error;
  return (
    <ScreenFrame lang={lang} foot={foot}>
      {tabs}
      <RecordedNote lang={lang} source={source} />
      <section className="d2-brief">
        <h1 className="d2-display"><Say lang={lang}>{title}</Say></h1>
        <p className="d2-sub"><Say lang={lang}>{text}</Say></p>
        {gate === "turnOn" && !canManage ? <p className="d2-sub">{t.turnOnAgent}</p> : null}
        {gate === "turnOn" && canManage ? (
          <div className="d2s-actions"><button className="d2-btn d2-btn-approve" type="button" onClick={onTurnOn} disabled={turningOn}>{t.turnOn}</button></div>
        ) : null}
        {gate === "noRun" && !running && source.canRun ? (
          <div className="d2s-actions"><button className="d2-btn d2-btn-approve" type="button" onClick={() => void checkup.start()} disabled={checkup.starting}>{source.failed ? t.tryAgain : t.run}</button></div>
        ) : null}
        {said ? <p className="d2s-error" role="alert"><Say lang={lang}>{said}</Say></p> : null}
      </section>
      {running ? <><RunNote lang={lang} checkup={checkup} recorded={source.recorded} /><SkeletonGroups /></> : <FailedNote lang={lang} run={source.failed} />}
      {running ? null : (
        <ul className="d2-slots" aria-label={t.slotsLabel}>
          {t.slots.map((slot) => <li key={slot}><span className="d2-slot-dot" aria-hidden="true" />{slot}</li>)}
        </ul>
      )}
    </ScreenFrame>
  );
}
