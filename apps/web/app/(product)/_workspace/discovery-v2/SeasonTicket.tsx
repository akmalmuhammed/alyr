// The season ask as the one ask card (agent P5): Ramadan, Eid or Qatar National Day is close, and the
// owner says their hours are set. Nothing on a public page shows that, so nothing here promises a check:
// the owner's word closes it for this season. `hours` is the one place for hours kept per season (agent
// L): drawn under the season's date, above the actions' foot, when it is there.

import type { ReactNode } from "react";
import type { Finding } from "../discoveryApi";
import { T, type D2Lang } from "./copy";
import { T4 } from "./copy4";
import { SourceTile, Val } from "./frame";
import { Ic } from "./icons";
import { Say } from "./parts";

export function SeasonTicket({ f, lang, index, of, busy, peeks, hours, onDone, onSkip }: {
  f: Finding;
  lang: D2Lang;
  index: number;
  of: number;
  busy: boolean;
  /** The edges of the cards behind it. */
  peeks: number;
  /** Hours kept for this season, when the product keeps them. */
  hours?: ReactNode;
  /** Absent for staff: the owner or an admin says it. */
  onDone?: () => void;
  onSkip?: () => void;
}) {
  const t = T[lang];
  const t4 = T4[lang];
  return (
    <div className="d2-stack" data-peeks={peeks}>
      <article className="d2-ticket d2-cut" id="d2-ask" aria-labelledby="d2-ask-title" tabIndex={-1}>
        <header className="d2-t-meta">
          <span className="d2-kind"><span className="d2-sq" aria-hidden="true" />{t.needsYou}</span>
          <span className="d2-dot" aria-hidden="true">·</span><span><Say lang={lang}>{t.askOf(index, of)}</Say></span>
        </header>
        <div className="d2-t-body">
          <div className="d2-t-text">
            <div className="d2-before">
              <h2 className="d2-t-lead" id="d2-ask-title"><Say lang={lang}>{f.title}</Say></h2>
              <p className="d2-t-support"><Say lang={lang}>{f.what_is_needed || f.why}</Say></p>
              {f.what_happens ? <p className="d2-small d2-muted d2-season-note"><Say lang={lang}>{f.what_happens}</Say></p> : null}
              {onDone || onSkip ? (
                <div className="d2-t-actions d2-t-actions-main">
                  {onDone ? <button className="d2-btn d2-btn-approve d2-cut-control" type="button" disabled={busy} onClick={onDone}>{t4.seasonDone}</button> : null}
                  {onSkip ? <button className="d2-btn d2-btn-text" type="button" disabled={busy} onClick={onSkip}>{t.notNow}</button> : null}
                </div>
              ) : null}
            </div>
          </div>
          <div className="d2-season">
            <span className="d2-season-k"><Ic name="calendar" size="sm" />{t4.seasonDate}</span>
            {f.evidence.map((ev, i) => (
              <div className="d2-season-card" key={`${ev.label}-${i}`}>
                <b className="d2-season-v"><Val text={ev.value} /></b>
                <span className="d2-season-src"><SourceTile where={ev.where} /><span><Say lang={lang}>{ev.where}</Say></span></span>
              </div>
            ))}
            {/* The one place for a season's stored hours (agent L). */}
            {hours}
          </div>
        </div>
        <footer className="d2-t-receipt"><Ic name="lock" size="sm" /><span><Say lang={lang}>{onDone ? t4.seasonFoot : t4.ownerMarks}</Say></span></footer>
      </article>
      {peeks > 0 ? <div className="d2-peek d2-peek-1 d2-cut" aria-hidden="true" /> : null}
      {peeks > 1 ? <div className="d2-peek d2-peek-2 d2-cut" aria-hidden="true" /> : null}
    </div>
  );
}
