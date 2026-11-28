"use client";

// Reviews, Reports and Settings in the new look (agent P5): the owner's other three pages, so nothing
// an owner could reach before is lost now that this look is the default. Each has this look's frame,
// tabs and brief; the body is the same component the classic page draws (the rules, the requests and
// the refusals stay one piece of code), dressed with this look's tokens in more.css.

import Link from "next/link";
import type { ReactNode } from "react";
import { ToastLayer, useToasts } from "../CatalogUi";
import { DiscoveryReports } from "../DiscoveryReports";
import { DiscoveryReviews } from "../DiscoveryReviews";
import { DiscoverySettings } from "../DiscoverySettings";
import { T } from "../discoveryCopy";
import { RecordedContext } from "../discoveryUi";
import type { D2Lang } from "./copy";
import { T4 } from "./copy4";
import { ScreenFrame } from "./frame";
import { RecordedNote } from "./Gate";
import { Say } from "./parts";
import { MORE_KEYS, type MoreKey, type SourceState } from "./sourceState";
import "../discovery.css";
import "./more.css";

/** The quiet links beside the tabs. Settings is for the owner and an admin only. */
export function MoreNav({ lang, current, canManage, hrefOf }: { lang: D2Lang; current: MoreKey | null; canManage: boolean; hrefOf: (key: MoreKey) => string }) {
  const t = T4[lang];
  return (
    <nav className="d2-more-nav" aria-label={t.moreLabel}>
      {MORE_KEYS.filter((key) => key !== "settings" || canManage).map((key) => (
        <Link key={key} href={hrefOf(key)} aria-current={current === key ? "page" : undefined}>{t.more[key]}</Link>
      ))}
    </nav>
  );
}

export function MoreScreen({ lang, page, tabs, foot, source }: { lang: D2Lang; page: MoreKey; tabs: ReactNode; foot?: ReactNode; source: SourceState | null }) {
  const t = T4[lang];
  const words = T[lang];
  const { toasts, push, dismiss } = useToasts();
  return (
    <ScreenFrame lang={lang} foot={foot}>
      {tabs}
      <RecordedNote lang={lang} source={source} />
      <section className="d2-brief">
        <h1 className="d2-display">{t.moreTitle[page]}</h1>
        <p className="d2-sub"><Say lang={lang}>{page === "settings" && source?.recorded ? t.settingsRecorded : t.moreSub[page]}</Say></p>
        {source?.sample ? <p className="d2-sub">{t.sampleLine}</p> : null}
      </section>
      <div className="d2-more ct dv">
        <RecordedContext.Provider value={!!source?.recorded}>
          {page === "reviews" ? <DiscoveryReviews lang={lang} /> : page === "reports" ? <DiscoveryReports lang={lang} /> : <DiscoverySettings lang={lang} push={push} />}
        </RecordedContext.Provider>
      </div>
      <ToastLayer toasts={toasts} dismiss={dismiss} lang={lang} undoWord={words.undo} dismissWord={words.dismiss} />
    </ScreenFrame>
  );
}
