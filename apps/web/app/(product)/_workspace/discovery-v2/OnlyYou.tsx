"use client";

// "N more things only you can change": what ALYR does not change for the owner. ALYR never writes
// to an owner's own website (DECISIONS #8), so a website difference is a step the owner takes: the
// exact text to put on the page, a Copy button, and "I changed it" (the next check looks). Another
// owner's task (claim the listing, add photos) says what is needed in the API's words.
//
// Folded (agent P3): one line per thing, with where the step is taken; a press opens that one step.
// The list stays short however many there are, and the asks above it keep the page's focus.

import { useState } from "react";
import type { Finding } from "../discoveryApi";
import type { OnlyYou } from "./adapter";
import { T, type D2Lang } from "./copy";
import { T3 } from "./copy3";
import { T4 } from "./copy4";
import { Ic } from "./icons";
import { Val } from "./frame";
import { Ltr, Say } from "./parts";

export function OnlyYouList({ lang, items, busyId, onDone, recorded = false, only = false }: {
  lang: D2Lang;
  items: OnlyYou[];
  busyId: string | null;
  /** Absent for staff: the owner or an admin marks it done. */
  onDone?: (f: Finding) => void;
  /** A source ALYR recorded: each step shows what was written down and which day. */
  recorded?: boolean;
  /** Nothing is asked: these are all there is, so they are not "more". */
  only?: boolean;
}) {
  const t = T[lang];
  const t3 = T3[lang];
  // Staff neither change nor mark these: the same list, said as the owner's.
  const t4 = T4[lang];
  const staff = !onDone;
  const [copied, setCopied] = useState<string | null>(null);
  const [open, setOpen] = useState<string | null>(null);
  const [all, setAll] = useState(false);
  if (!items.length) return null;
  const shown = all ? items : items.slice(0, 4);
  const copy = async (key: string, text: string) => {
    try { await navigator.clipboard.writeText(text); setCopied(key); } catch { setCopied(null); }
  };
  return (
    <section className="d2-onlyyou" aria-labelledby="d2-onlyyou-title">
      <h2 className="d2-section" id="d2-onlyyou-title"><Say lang={lang}>{staff ? t4.ownersSteps : only ? t4.yourSteps : t.onlyYou(items.length)}</Say></h2>
      <p className="d2-small d2-muted d2-onlyyou-sub"><Say lang={lang}>{staff ? t4.ownersSub : recorded ? t4.onlyYouSubRecorded : t.onlyYouSub}</Say></p>
      <ul className="d2-fold">
        {shown.map(({ f, steps }) => {
          const isOpen = open === f.id;
          const bodyId = `d2-fold-${f.id}`;
          return (
            <li key={f.id}>
              <div className="d2-fold-row">
                <span className="d2-fold-t"><span className="d2-what"><Say lang={lang}>{f.title}</Say></span>{f.location?.name ? <span className="d2-onlyyou-place"> · <Say lang={lang}>{f.location.name}</Say></span> : null}</span>
                <span className="d2-fold-tag"><Ic name={steps.length ? "globe" : "person"} size="xs" />{staff ? (steps.length ? t4.ownersWebsite : t4.ownersTag) : steps.length ? t3.stepWebsite : t3.stepYourself}</span>
                <button className="d2-btn d2-btn-quiet d2-btn-sm d2-fold-tg" type="button" aria-expanded={isOpen} aria-controls={bodyId} onClick={() => setOpen(isOpen ? null : f.id)}>
                  {isOpen ? t3.stepHide : t3.stepShow}<Ic name="down" size="xs" />
                </button>
              </div>
              <div className="d2-fold-body" id={bodyId} hidden={!isOpen}>
                <div>
                  {steps.length ? steps.map((s, i) => {
                    const key = `${f.id}-${i}`;
                    return (
                      <div className="d2-step" key={key}>
                        <span className="d2-step-k"><Ic name="person" size="xs" /><Say lang={lang}>{`${staff ? t4.ownersOwn : t.onWebsite} · ${s.field_label}`}</Say></span>
                        <div className="d2-copyrow">
                          <span className="d2-copy-lab">{t.exactText}</span>
                          <code className="d2-copytext"><Ltr>{s.after.text}</Ltr></code>
                          <button className="d2-btn d2-btn-quiet d2-btn-sm" type="button" onClick={() => void copy(key, s.after.text)} aria-label={t.copyAria(s.field_label)}>
                            <Ic name={copied === key ? "check" : "file"} size="xs" />{copied === key ? t.copied : t.copy}
                          </button>
                        </div>
                      </div>
                    );
                  }) : (
                    <div className="d2-step">
                      <span className="d2-step-k"><Ic name="person" size="xs" />{staff ? t4.ownersOwn : t.onYourOwn}</span>
                      {f.what_is_needed ? <p className="d2-small"><Say lang={lang}>{f.what_is_needed}</Say></p> : null}
                    </div>
                  )}
                  {recorded && f.evidence.length ? (
                    <div className="d2-step">
                      <span className="d2-step-k"><Ic name="eye" size="xs" />{t4.evidence}</span>
                      <ul className="d2-evlines">
                        {f.evidence.map((e, i) => <li key={`${e.label}-${i}`}>{e.sentence ? <Say lang={lang}>{e.sentence}</Say> : <><Say lang={lang}>{e.label}</Say>{": "}<Val text={e.value} /></>} <span className="d2-muted">· <Say lang={lang}>{e.where}</Say></span></li>)}
                      </ul>
                    </div>
                  ) : null}
                </div>
                {onDone ? null : <p className="d2-small d2-muted">{t4.ownerMarks}</p>}
                {onDone ? (
                  <button className="d2-btn d2-btn-line d2-btn-sm" type="button" disabled={busyId !== null} onClick={() => onDone(f)}>{f.rule_id === "season_due" ? t4.seasonDone : t.markChanged}</button>
                ) : null}
              </div>
            </li>
          );
        })}
      </ul>
      {items.length > 4 ? (
        <button className="d2-btn d2-btn-quiet d2-btn-sm d2-onlyyou-more" type="button" aria-expanded={all} onClick={() => setAll((v) => !v)}>
          <Ic name="down" size="xs" /><Say lang={lang}>{all ? t.showFewer : t.showAll(items.length)}</Say>
        </button>
      ) : null}
    </section>
  );
}
