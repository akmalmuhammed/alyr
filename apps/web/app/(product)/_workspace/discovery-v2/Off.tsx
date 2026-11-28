"use client";

// Discovery where it is not switched on (agent P5): what it is, that nothing happens while it is off,
// and the one step for the person who may take it. The shell draws it instead of its own one line.

import Link from "next/link";
import { T as DISCOVERY } from "../discoveryCopy";
import type { SectionProps } from "../sectionRegistry";
import { T4 } from "./copy4";
import { ScreenFrame } from "./frame";
import { Say } from "./parts";

export default function DiscoveryOff({ ws }: SectionProps) {
  const t = T4[ws.lang];
  const manage = ws.state.can_manage;
  return (
    <ScreenFrame lang={ws.lang}>
      <section className="d2-brief">
        <h1 className="d2-display">{t.offTitle}</h1>
        <p className="d2-sub"><Say lang={ws.lang}>{t.offText}</Say></p>
        {manage
          ? <div className="d2s-actions"><Link className="d2-btn d2-btn-line" href="/app/products">{DISCOVERY[ws.lang].seeProducts}</Link></div>
          : <p className="d2-sub">{t.offStaff}</p>}
      </section>
    </ScreenFrame>
  );
}
