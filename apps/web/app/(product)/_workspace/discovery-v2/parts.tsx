// Small shared pieces of Discovery v2: avatars, the Volt highlighter, a keyboard hint, and the
// date and time helpers (the product's `_ui/format.ts`: Doha time, Western digits).

import type { ReactNode } from "react";
import { formatDate, formatTime } from "../../../_ui/format.ts";
import { Mark } from "../shellParts";
import type { D2Lang } from "./copy";
import type { Person, Tone } from "./adapter";

export const day = (iso: string | null | undefined, lang: D2Lang): string => (iso ? formatDate(iso, lang) : "");
export const time = (iso: string | null | undefined, lang: D2Lang): string => (iso ? formatTime(iso, lang, { clock: 24 }) : "");
/** «Thu 12 Nov 09:40», the prototype's date and time with no comma. */
export const dayTime = (iso: string | null | undefined, lang: D2Lang): string => (iso ? `${day(iso, lang)} ${time(iso, lang)}` : "");

/** The part of a sentence to decide, behind the Volt highlighter. Draws in once (not with reduced motion). */
export function Hl({ children, draw = true, off = false }: { children: ReactNode; draw?: boolean; off?: boolean }) {
  return <span className={`d2-hl${draw ? " d2-hl-in" : ""}${off ? " d2-hl-off" : ""}`}>{children}</span>;
}

/** A Latin or numeric run inside an Arabic sentence keeps its order. */
export const Ltr = ({ children }: { children: ReactNode }) => <bdi dir="ltr" className="d2-ltr">{children}</bdi>;

// A run that reads left to right inside Arabic: digits, Latin words and what holds them together
// (a time's colon, a range's dash, a phone number's plus and spaces, a percent, a question mark
// that belongs to an English question, the brackets of a Latin name such as «Nuqta Car Care (West Bay)»). It starts and ends on a letter, digit, «%», «?» or «!».
const LTR_RUN = /[A-Za-z0-9+#@][A-Za-z0-9+#@&'’:.,/%?!\-–_()[\]  ⁠]*[A-Za-z0-9%?!)\]]|[A-Za-z0-9]/g;
const ISOLATES = /[⁦-⁩]/g;

/** A sentence cut into its Arabic parts and its left-to-right runs (counts, dates, times, Latin
 * names, URLs). The directional isolates a copy string may carry are dropped: the <bdi> does it. */
export function bidiParts(text: string): { text: string; ltr: boolean }[] {
  const plain = text.replace(ISOLATES, "");
  const out: { text: string; ltr: boolean }[] = [];
  let at = 0;
  for (const m of plain.matchAll(LTR_RUN)) {
    const start = m.index ?? 0;
    // «(سجّلته ALYR بتاريخ 27 نوفمبر 2026)»: the bracket closes the Arabic's, so it stays with it.
    let run = m[0];
    while (run.endsWith(")") && run.split(")").length > run.split("(").length) run = run.slice(0, -1);
    if (start > at) out.push({ text: plain.slice(at, start), ltr: false });
    out.push({ text: run, ltr: true });
    at = start + run.length;
  }
  if (at < plain.length) out.push({ text: plain.slice(at), ltr: false });
  return out;
}

/** A sentence as the page draws it: in Arabic every count, date, time and Latin run sits in its own
 * <bdi> (so «95%», «Doha?» and «13:00–22:00» keep their order); English is drawn as it is. */
export function Say({ lang, children }: { lang: D2Lang; children: string | null | undefined }) {
  const text = children ?? "";
  if (lang !== "ar" || !text) return <>{text}</>;
  return <>{bidiParts(text).map((p, i) => (p.ltr ? <bdi key={i} dir="ltr">{p.text}</bdi> : <span key={i}>{p.text}</span>))}</>;
}

export function Kbd({ children, onCarbon = false }: { children: ReactNode; onCarbon?: boolean }) {
  return <kbd className={`d2-kbd${onCarbon ? " d2-kbd-carbon" : ""}`} aria-hidden="true">{children}</kbd>;
}

export function Av({ person, tone, size, tip }: { person?: Person; tone?: Tone | "you" | "alyr"; size?: "md" | "sm"; tip?: string }) {
  const t = tone ?? person?.tone ?? "n";
  const cls = `d2-av d2-av-${t}${size ? ` d2-av-${size}` : ""}`;
  if (t === "alyr") return <span className={cls} data-tip={tip} aria-hidden={tip ? undefined : true}><Mark /></span>;
  if (t === "you") {
    return (
      <span className={cls} aria-hidden="true">
        <svg className="d2-i" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 12a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM4 21a8 8 0 0 1 16 0" /></svg>
      </span>
    );
  }
  return <span className={cls} data-tip={tip} aria-hidden={tip ? undefined : true}>{person?.initial ?? ""}</span>;
}

export function Avs({ people, size, tips }: { people: readonly Person[]; size?: "md" | "sm"; tips?: (p: Person) => string }) {
  if (!people.length) return null;
  return <span className="d2-avs">{people.map((p) => <Av key={p.name} person={p} size={size} tip={tips?.(p)} />)}</span>;
}
