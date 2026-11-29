// Delivery-app hours and the hours of a season (plan item 1.5): what the API answers, parsed, and the
// week an owner types. Plain TypeScript with no React, so `gulf.test.mjs` runs it under `node --test`.
// A field the API leaves out becomes an empty list or a null, never a made-up value.

import { DAYS, DiscoveryError, errorFrom, type DayKey } from "../discoveryApi.ts";
import { normalizeTime, type DayDraft, type HoursDraft } from "../discoveryLogic.ts";
import type { D2Lang } from "./copy.ts";

type Rec = Record<string, unknown>;
const rec = (v: unknown): Rec => (v && typeof v === "object" && !Array.isArray(v) ? (v as Rec) : {});
const arr = (v: unknown): unknown[] => (Array.isArray(v) ? v : []);
const str = (v: unknown): string => (typeof v === "string" ? v : "");

/** A whole week, or only the days of an Eid or National Day. */
export type Week = Partial<Record<DayKey, [string, string] | null>>;
export type GulfPlace = { id: string; name: string; nameAr: string; area: string };
export type AppRecord = { app: string; hours: Week | null; hoursText: string; recordedText: string; old: boolean };
export type AppHours = { checked: boolean; today: string; freshDays: number; apps: { key: string; label: string }[]; places: (GulfPlace & { hoursConfirmed: boolean; apps: AppRecord[] })[] };
export type SeasonAnswer = { same: boolean; hours: Week | null; hoursText: string; lastDay: string | null };
export type Season = { season: string; year: number; name: string; text: string; firstDay: string; needsLastDay: boolean; wholeWeek: boolean; open: boolean; asked: boolean; confirmed: Record<string, SeasonAnswer> };
export type Seasons = { places: GulfPlace[]; seasons: Season[] };

const week = (v: unknown): Week | null => {
  const r = rec(v);
  if (!DAYS.some((d) => d in r)) return null;
  const out = {} as Week;
  for (const d of DAYS) {
    if (!(d in r)) continue;
    const span = arr(r[d]).map(str);
    out[d] = span.length === 2 && span[0] && span[1] ? [span[0], span[1]] : null;
  }
  return out;
};
const place = (v: unknown): GulfPlace[] => {
  const p = rec(v);
  const id = str(p.id);
  return id ? [{ id, name: str(p.name), nameAr: str(p.name_ar), area: str(p.area) }] : [];
};

export function parseAppHours(raw: unknown): AppHours {
  const r = rec(raw);
  return {
    checked: r.checked === true,
    today: str(r.today),
    freshDays: typeof r.fresh_days === "number" ? r.fresh_days : 30,
    apps: arr(r.apps).flatMap((a) => { const v = rec(a); const key = str(v.key); return key ? [{ key, label: str(v.label) || key }] : []; }),
    places: arr(r.places).flatMap((p) => place(p).map((one) => ({
      ...one,
      hoursConfirmed: rec(p).hours_confirmed === true,
      apps: arr(rec(p).apps).flatMap((a) => {
        const v = rec(a);
        const app = str(v.app);
        return app ? [{ app, hours: week(v.hours), hoursText: str(v.hours_text), recordedText: str(v.recorded_text), old: v.old === true }] : [];
      }),
    }))),
  };
}

export function parseSeasons(raw: unknown): Seasons {
  const r = rec(raw);
  return {
    places: arr(r.places).flatMap(place),
    seasons: arr(r.seasons).flatMap((s) => {
      const v = rec(s);
      const season = str(v.season);
      if (!season || typeof v.year !== "number") return [];
      const confirmed: Record<string, SeasonAnswer> = {};
      for (const [id, c] of Object.entries(rec(v.confirmed))) {
        const one = rec(c);
        confirmed[id] = { same: one.same === true, hours: week(one.hours), hoursText: str(one.hours_text), lastDay: str(one.last_day) || null };
      }
      return [{ season, year: v.year, name: str(v.name), text: str(v.text), firstDay: str(v.first_day), needsLastDay: v.needs_last_day === true, wholeWeek: v.whole_week === true, open: v.open === true, asked: v.asked === true, confirmed }];
    }),
  };
}

// ── the week as it is typed ────────────────────────────

/** The seven rows, from a recorded week (its "24:00" shown as 00:00, the way an app writes it) or empty. */
export function weekDraft(value: Week | null): HoursDraft {
  const out = {} as HoursDraft;
  for (const d of DAYS) {
    const span = value?.[d];
    out[d] = span ? { closed: false, open: span[0], close: span[1] === "24:00" ? "00:00" : span[1] } : { closed: !!value && d in value, open: "", close: "" };
  }
  return out;
}

/** The first day's hours on every day. */
export const spread = (draft: HoursDraft, first: DayKey = DAYS[0]): HoursDraft => {
  const out = {} as HoursDraft;
  for (const d of DAYS) out[d] = { ...draft[first] };
  return out;
};

/** One row of the form: a weekday, and its date when the form is about a few days. */
export type Row = { day: DayKey; date: string | null };
export const WEEK_ROWS: readonly Row[] = DAYS.map((day) => ({ day, date: null }));

/** The days from the first to the last: each with its date, or the seven weekdays when it is a week or more. */
export function dayRows(first: string, last: string): Row[] {
  const start = Date.parse(`${first}T12:00:00Z`), end = Date.parse(`${last}T12:00:00Z`);
  if (Number.isNaN(start) || Number.isNaN(end) || end < start) return [];
  const count = Math.round((end - start) / 86_400_000) + 1;
  if (count > 7) return [...WEEK_ROWS];
  return Array.from({ length: count }, (_, i) => {
    const at = new Date(start + i * 86_400_000);
    return { day: DAYS[(at.getUTCDay() + 1) % 7], date: at.toISOString().slice(0, 10) };
  });
}

export type WeekErrors = Partial<Record<DayKey, "time" | "same">> & { all?: true };

const span = (row: DayDraft): [string, string] | "time" | "same" => {
  const open = normalizeTime(row.open), close = normalizeTime(row.close);
  if (open === null || close === null) return "time";
  return open === close ? "same" : [open, close];
};

/** The week as the API takes it, or what is wrong with each day. Closing may be after midnight (18:00 to 02:00). */
export function weekValue(draft: HoursDraft, rows: readonly Row[] = WEEK_ROWS): { value: Week | null; errors: WeekErrors } {
  const days = rows.map((r) => r.day);
  const value = {} as Week;
  const errors: WeekErrors = {};
  for (const d of days) {
    if (draft[d].closed) { value[d] = null; continue; }
    const got = span(draft[d]);
    if (typeof got === "string") errors[d] = got; else value[d] = got;
  }
  // A whole week closed is not a week; closed on the days of an Eid is an answer.
  if (rows === WEEK_ROWS && days.every((d) => draft[d].closed)) errors.all = true;
  return { value: Object.keys(errors).length ? null : value, errors };
}

/** A day so many days from an ISO day, as an ISO day; "" when it is not one. */
export function shiftDay(iso: string, days: number): string {
  const at = Date.parse(`${iso}T12:00:00Z`);
  return Number.isNaN(at) ? "" : new Date(at + days * 86_400_000).toISOString().slice(0, 10);
}

// ── calling ────────────────────────────────────────────

async function call<T>(path: string, parse: (raw: unknown) => T, body?: unknown): Promise<T> {
  let response: Response;
  try {
    response = await fetch(`/api/discovery${path}`, {
      method: body === undefined ? "GET" : "POST", cache: "no-store",
      headers: body === undefined ? undefined : { "content-type": "application/json" },
      body: body === undefined ? undefined : JSON.stringify(body),
    });
  } catch {
    throw new DiscoveryError(0, "offline", "offline");
  }
  if (!response.ok) throw errorFrom(response.status, await response.json().catch(() => ({})), response.headers.get("retry-after"));
  return parse(await response.json().catch(() => ({})));
}

/** Owner and admin only (the agent role is refused with 403). */
export const gulf = {
  appHours: (lang: D2Lang) => call(`/app-hours?lang=${lang}`, parseAppHours),
  setAppHours: (lang: D2Lang, body: { location_id: string; app: string; looked_on: string; hours: Week | null }) => call(`/app-hours?lang=${lang}`, parseAppHours, body),
  seasons: (lang: D2Lang) => call(`/seasons?lang=${lang}`, parseSeasons),
  setSeasonHours: (lang: D2Lang, body: { location_id: string; season: string; year: number; same: boolean; hours: Week | null; last_day: string | null }) => call(`/season-hours?lang=${lang}`, parseSeasons, body),
};
