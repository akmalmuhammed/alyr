"use client";

// The workspace's Discovery section, in the redesigned look (Discovery 2.0): the section's default
// (the founder, 29 Nov 2026), drawn by the new shell; `?ui=1` goes back to the classic look and is
// remembered on the device (uiChoice.ts, sectionRegistry.ts). The page (This week, Checks, Answers,
// Proof, Set up, Reviews, Reports, Settings) is `?tab=` in the address; the classic `?view=` addresses
// WhatsApp and the workspace's search carry lead to the same pages. Search opens the shell's own
// palette (Ctrl K is the workspace's).

import { Suspense, useCallback } from "react";
import { useRouter, useSearchParams } from "next/navigation";
import type { SectionProps } from "../sectionRegistry";
import { DiscoveryV2, pageHref } from "./DiscoveryV2";
import { readAddress, type PageKey } from "./sourceState";

function Routed({ ws }: SectionProps) {
  const params = useSearchParams();
  const router = useRouter();
  const go = useCallback((page: PageKey) => {
    router.push(pageHref(page), { scroll: false });
    window.scrollTo({ top: 0 });
  }, [router]);
  const canManage = ws.state.can_manage;
  const address = readAddress((name) => params.get(name), canManage);
  return <DiscoveryV2 lang={ws.lang} address={address} go={go} canManage={canManage} onSearch={ws.palette.open} />;
}

export default function DiscoveryV2Section({ ws }: SectionProps) {
  return <Suspense fallback={null}><Routed ws={ws} /></Suspense>;
}
