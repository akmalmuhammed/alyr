"use client";

// The Gulf forms (plan item 1.5). `SeasonHours` is the hours of the season on This week's season card
// (its `hours` slot): "My hours are set" stays the card's one way to answer, and writing the hours down
// for every place answers it too, as the same finding. `GulfHours` is on Set up: the season hours kept
// so far, and the hours shown on each delivery app, typed by the owner with the day they looked. Owner
// and admin only. Every save is an outlined button: the screen's one Volt button stays its own. Nothing
// here changes anything outside ALYR.

import { useEffect, useId, useState, type ReactNode } from "react";
import { sayError, type HoursDraft } from "../discoveryLogic";
import type { D2Lang } from "./copy";
import { StatePill } from "./frame";
import { TG } from "./gulfCopy";
import { Say, day } from "./parts";
import { gulf, WEEK_ROWS, dayRows, shiftDay, spread, weekDraft, weekValue, type AppHours, type GulfPlace, type Row, type Season, type Seasons, type Week, type WeekErrors } from "./gulfLogic";
import "./gulf.css";

const nameOf = (p: GulfPlace, lang: D2Lang) => {
  const name = (lang === "ar" && p.nameAr) || p.name;
  return p.area ? `${name} · ${p.area}` : name;
};

const keyOf = (s: Season) => `${s.season}-${s.year}`;

/** The days (a week, or an Eid's or National Day's own), each closed or with two times, and one button. */
function WeekForm({ lang, rows = WEEK_ROWS, start, submit, onSave, onCancel, children }: {
  lang: D2Lang; rows?: readonly Row[]; start: Week | null; submit: string; onSave: (week: Week) => Promise<void>; onCancel: () => void; children?: ReactNode;
}) {
  const t = TG[lang];
  const uid = useId();
  const [draft, setDraft] = useState<HoursDraft>(() => weekDraft(start));
  const [errors, setErrors] = useState<WeekErrors>({});
  const [failed, setFailed] = useState("");
  const [busy, setBusy] = useState(false);
  const save = async () => {
    const { value, errors: found } = weekValue(draft, rows);
    setErrors(found);
    setFailed("");
    if (!value) return;
    setBusy(true);
    try { await onSave(value); } catch (e) { setFailed(sayError(e, lang) || t.failed); setBusy(false); }
  };
  return (
    <form className="d2g-form" noValidate onSubmit={(e) => { e.preventDefault(); void save(); }}>
      {children}
      {rows.length ? <fieldset className="d2g-days">
        <legend className="d2s-gm-lab">{rows.length === 1 ? t.dayLabel : rows === WEEK_ROWS ? t.weekLabel : t.daysLabel}</legend>
        <p className="d2g-small">{t.weekHint}</p>
        {rows.map(({ day: d, date }, i) => {
          const row = draft[d];
          const name = date ? day(`${date}T12:00:00Z`, lang) : t.days[d];
          const error = errors[d];
          const set = (patch: Partial<typeof row>) => setDraft((all) => ({ ...all, [d]: { ...all[d], ...patch } }));
          const time = (key: "open" | "close", label: string) => (
            <input className="d2g-in" type="text" inputMode="numeric" autoComplete="off" maxLength={5} dir="ltr" aria-label={label} placeholder={key === "open" ? "10:00" : "23:00"}
              disabled={row.closed} value={row[key]} aria-invalid={error ? true : undefined} aria-describedby={error ? `${uid}-${d}` : undefined} onChange={(e) => set({ [key]: e.target.value })} />
          );
          return (
            <div key={d}>
              <div className="d2g-day">
                <span className="d2g-hours"><Say lang={lang}>{name}</Say></span>
                <label className="d2g-check"><input type="checkbox" checked={row.closed} onChange={(e) => set({ closed: e.target.checked })} /><span>{t.closed}</span></label>
                {time("open", t.opensOn(name))}
                {time("close", t.closesOn(name))}
              </div>
              {error ? <p id={`${uid}-${d}`} className="d2g-err" role="alert">{error === "same" ? t.sameTime : t.badTime}</p> : null}
              {i === 0 && rows.length > 1 ? <p className="d2g-spread"><button className="d2-btn d2-btn-line d2-btn-sm" type="button" onClick={() => setDraft((all) => spread(all, d))}>{t.spread(t.days[d])}</button></p> : null}
            </div>
          );
        })}
      </fieldset> : null}
      {errors.all ? <p className="d2g-err" role="alert">{t.allClosed}</p> : null}
      {failed ? <p className="d2g-err" role="alert">{failed}</p> : null}
      <div className="d2g-answer">
        <button className="d2-btn d2-btn-line" type="submit" disabled={busy || !rows.length}>{busy ? t.saving : submit}</button>
        <button className="d2-btn d2-btn-text" type="button" disabled={busy} onClick={onCancel}>{t.cancel}</button>
      </div>
    </form>
  );
}

function DayField({ label, hint, value, min, max, onChange }: { label: string; hint?: string; value: string; min: string; max: string; onChange: (value: string) => void }) {
  const id = useId();
  return (
    <div className="d2g-field">
      <label className="d2s-gm-lab" htmlFor={id}>{label}</label>
      <input id={id} className="d2g-in d2g-date" type="date" dir="ltr" required value={value} min={min} max={max} onChange={(e) => onChange(e.target.value)} aria-describedby={hint ? `${id}-hint` : undefined} />
      {hint ? <p id={`${id}-hint`} className="d2g-small">{hint}</p> : null}
    </div>
  );
}

// ── the hours of a season ──────────────────────────────

function SeasonRow({ lang, season, place, showPlace, onSaved }: { lang: D2Lang; season: Season; place: GulfPlace; showPlace: boolean; onSaved: (next: Seasons) => void }) {
  const t = TG[lang];
  const answer = season.confirmed[place.id];
  // Ramadan is a week; an Eid its own days, once the last is given; National Day its one day.
  const [open, setOpen] = useState(false);
  const [lastDay, setLastDay] = useState(answer?.lastDay ?? "");
  const rows = season.wholeWeek ? WEEK_ROWS : dayRows(season.firstDay, season.needsLastDay ? lastDay : season.firstDay);
  const [busy, setBusy] = useState(false);
  const [note, setNote] = useState("");
  const [failed, setFailed] = useState("");
  const send = async (same: boolean, hours: Week | null) => {
    onSaved(await gulf.setSeasonHours(lang, { location_id: place.id, season: season.season, year: season.year, same, hours, last_day: !same && season.needsLastDay ? lastDay || null : null }));
    setOpen(false);
    setNote(t.seasonSaved);
  };
  const keepSame = async () => {
    setBusy(true);
    setFailed("");
    try { await send(true, null); } catch (e) { setFailed(sayError(e, lang) || t.failed); }
    setBusy(false);
  };
  return (
    <li className="d2s-gm-row">
      <div className="d2s-gm-head">
        <span className="d2g-place">{showPlace ? <bdi>{nameOf(place, lang)}</bdi> : season.name}</span>
        {answer ? <StatePill tone="ok">{t.answered}</StatePill> : season.asked ? <StatePill tone="warn">{t.asked}</StatePill> : null}
      </div>
      {answer ? <p className="d2g-hours">{answer.hoursText}</p> : null}
      {open ? (
        <WeekForm lang={lang} rows={rows} start={answer?.hours ?? null} submit={t.seasonSave} onSave={(week) => send(false, week)} onCancel={() => setOpen(false)}>
          {season.needsLastDay ? <DayField label={t.lastDay} hint={t.lastDayHint} value={lastDay} min={season.firstDay} max={shiftDay(season.firstDay, 13)} onChange={setLastDay} /> : null}
        </WeekForm>
      ) : season.open ? (
        <div className="d2g-answer">
          {answer?.same ? null : <button className="d2-btn d2-btn-line" type="button" disabled={busy} onClick={() => void keepSame()}>{busy ? t.saving : t.same}</button>}
          <button className="d2-btn d2-btn-line" type="button" disabled={busy} onClick={() => { setNote(""); setOpen(true); }}>{answer && !answer.same ? t.changeAgain : t.change}</button>
        </div>
      ) : null}
      {failed ? <p className="d2g-err" role="alert">{failed}</p> : null}
      <p className="d2g-small" role="status">{note}</p>
    </li>
  );
}

// ── delivery apps ──────────────────────────────────────

function AppRow({ lang, data, place, app, label, onSaved }: { lang: D2Lang; data: AppHours; place: AppHours["places"][number]; app: string; label: string; onSaved: (next: AppHours) => void }) {
  const t = TG[lang];
  const kept = place.apps.find((a) => a.app === app);
  const [open, setOpen] = useState(false);
  const [day, setDay] = useState(data.today);
  const [busy, setBusy] = useState(false);
  const [note, setNote] = useState("");
  const [failed, setFailed] = useState("");
  const send = async (hours: Week | null, lookedOn: string) => {
    onSaved(await gulf.setAppHours(lang, { location_id: place.id, app, looked_on: lookedOn, hours }));
    setOpen(false);
    setNote(hours ? t.appSaved : t.appRemoved);
  };
  const remove = async () => {
    setBusy(true);
    setFailed("");
    try { await send(null, data.today); } catch (e) { setFailed(sayError(e, lang) || t.failed); }
    setBusy(false);
  };
  return (
    <div className="d2g-app">
      <div className="d2s-gm-head">
        <span className="d2g-name"><bdi>{label}</bdi></span>
        <span className={`d2s-gm-now${kept?.old ? " d2g-old" : ""}`}>{kept ? (kept.old ? t.old(data.freshDays) : kept.recordedText) : t.notRecorded}</span>
      </div>
      {kept ? <p className="d2g-hours">{kept.hoursText}</p> : null}
      {open ? (
        <WeekForm lang={lang} start={kept?.hours ?? null} submit={t.saveApp(label)} onSave={(week) => send(week, day)} onCancel={() => setOpen(false)}>
          <DayField label={t.lookedOn} value={day} min={shiftDay(data.today, -data.freshDays)} max={data.today} onChange={setDay} />
        </WeekForm>
      ) : (
        <div className="d2g-answer">
          <button className="d2-btn d2-btn-line" type="button" disabled={busy} aria-label={t.about(kept ? t.recordAgain : t.record, label)} onClick={() => { setNote(""); setOpen(true); }}>{kept ? t.recordAgain : t.record}</button>
          {kept ? <button className="d2-btn d2-btn-line" type="button" disabled={busy} aria-label={t.about(t.remove, label)} onClick={() => void remove()}>{busy ? t.saving : t.remove}</button> : null}
        </div>
      )}
      {failed ? <p className="d2g-err" role="alert">{failed}</p> : null}
      <p className="d2g-small" role="status">{note}</p>
    </div>
  );
}

// ── the two cards ──────────────────────────────────────

export function GulfCards({ lang, apps, seasons, onApps, onSeasons }: { lang: D2Lang; apps: AppHours | null; seasons: Seasons | null; onApps: (next: AppHours) => void; onSeasons: (next: Seasons) => void }) {
  const t = TG[lang];
  return (
    <>
      {seasons && seasons.seasons.length && seasons.places.length ? (
        <section className="d2s-gm d2s-card" aria-labelledby="d2g-season-title">
          <header><h2 id="d2g-season-title">{t.seasonTitle}</h2><p>{t.seasonSub}</p></header>
          {seasons.seasons.map((s) => (
            <div key={`${s.season}-${s.year}`} className="d2g-group" role="group" aria-label={s.text}>
              <p className="d2g-hours">{s.text}</p>
              <ul className="d2s-gm-list">
                {seasons.places.map((p) => <SeasonRow key={p.id} lang={lang} season={s} place={p} showPlace={seasons.places.length > 1} onSaved={onSeasons} />)}
              </ul>
            </div>
          ))}
        </section>
      ) : null}
      {apps && apps.checked && apps.places.length ? (
        <section className="d2s-gm d2s-card" aria-labelledby="d2g-apps-title">
          <header><h2 id="d2g-apps-title">{t.appsTitle}</h2><p>{t.appsSub(apps.freshDays)}</p></header>
          <ul className="d2s-gm-list">
            {apps.places.map((p) => (
              <li key={p.id} className="d2s-gm-row">
                {apps.places.length > 1 ? <span className="d2g-place"><bdi>{nameOf(p, lang)}</bdi></span> : null}
                {p.hoursConfirmed ? null : <p className="d2g-small">{t.needHours}</p>}
                <div className="d2g-apps">
                  {apps.apps.map((a) => <AppRow key={a.key} lang={lang} data={apps} place={p} app={a.key} label={a.label} onSaved={onApps} />)}
                </div>
              </li>
            ))}
          </ul>
        </section>
      ) : null}
    </>
  );
}

/** The season card's `hours` slot: the hours of the season being asked about, written down per place. */
export function SeasonHours({ lang, onAnswered }: { lang: D2Lang; onAnswered: () => void }) {
  const [data, setData] = useState<Seasons | null>(null);
  useEffect(() => {
    let alive = true;
    gulf.seasons(lang).then((v) => { if (alive) { setData(v); setKeys(v.seasons.filter((s) => s.asked).map(keyOf)); } }).catch(() => undefined);
    return () => { alive = false; };
  }, [lang]);
  // What was asked when the card opened stays on it, with its answer, until the card closes.
  const [keys, setKeys] = useState<string[]>([]);
  const asked = data?.seasons.filter((s) => s.asked || keys.includes(keyOf(s))) ?? [];
  if (!data || !asked.length) return null;
  const saved = (next: Seasons) => { setData(next); if (!next.seasons.some((s) => s.asked)) onAnswered(); };
  return (
    <>
      {asked.map((s) => (
        <ul key={`${s.season}-${s.year}`} className="d2s-gm-list" aria-label={s.text}>
          {data.places.map((p) => <SeasonRow key={p.id} lang={lang} season={s} place={p} showPlace={data.places.length > 1} onSaved={saved} />)}
        </ul>
      ))}
    </>
  );
}

export function GulfHours({ lang, canManage }: { lang: D2Lang; canManage: boolean }) {
  const [apps, setApps] = useState<AppHours | null>(null);
  const [seasons, setSeasons] = useState<Seasons | null>(null);
  useEffect(() => {
    if (!canManage) return;
    let alive = true;
    gulf.appHours(lang).then((v) => { if (alive) setApps(v); }).catch(() => undefined);
    gulf.seasons(lang).then((v) => { if (alive) setSeasons(v); }).catch(() => undefined);
    return () => { alive = false; };
  }, [lang, canManage]);
  if (!canManage) return null;
  return <GulfCards lang={lang} apps={apps} seasons={seasons} onApps={setApps} onSeasons={setSeasons} />;
}
