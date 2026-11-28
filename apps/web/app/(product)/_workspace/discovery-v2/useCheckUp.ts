"use client";

// A check-up, followed from where it is (agent P5): one started on this page, or one already going
// when the page opened (the weekly one, another person's, or ALYR's on a recorded source). Asked about
// every 1.5 s while the page is on show, never again once it is done or failed, and not past four
// minutes: then the page says it is slow and waits for a press (`discoveryLogic.ts`).

import { useCallback, useEffect, useRef, useState } from "react";
import { discovery, DiscoveryError, type Run } from "../discoveryApi";
import { POLL_MS, isFinished, isRunning, minutesFrom, pollDecision, sayError } from "../discoveryLogic";
import { usePolling } from "../poll";
import type { D2Lang } from "./copy";
import { T4 } from "./copy4";

export type CheckUp = {
  /** The one going, or null. */
  run: Run | null;
  slow: boolean;
  starting: boolean;
  error: string;
  /** How many have finished since the page opened: a page reads again when it moves. */
  finished: number;
  /** The last one that finished here. */
  last: Run | null;
  start: () => Promise<void>;
  /** Ask again after "this is taking longer than usual". */
  look: () => void;
};

export function useCheckUp(lang: D2Lang, going: Run | null, onFinished: () => Promise<void> | void): CheckUp {
  const [run, setRun] = useState<Run | null>(null);
  const [slow, setSlow] = useState(false);
  const [starting, setStarting] = useState(false);
  const [error, setError] = useState("");
  const [done, setDone] = useState<{ count: number; last: Run | null }>({ count: 0, last: null });
  const polls = useRef(0);

  const goingId = going && isRunning(going) ? going.id : "";
  useEffect(() => {
    if (!goingId || !going) return;
    const start = setTimeout(() => setRun((now) => now ?? going), 0);
    return () => clearTimeout(start);
    // Only a different run is a new one to follow.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [goingId]);

  const finish = useCallback(async (ended: Run) => {
    await onFinished();
    setRun(null);
    setDone((d) => ({ count: d.count + 1, last: ended }));
  }, [onFinished]);

  const id = run?.id ?? "";
  const ask = useCallback(async () => {
    if (!id) return;
    try {
      const next = await discovery.run(lang, id);
      polls.current += 1;
      setRun(next);
      if (isFinished(next)) await finish(next);
      else if (pollDecision(next, polls.current) === "slow") setSlow(true);
    } catch { /* asked again at the next beat; the page says nothing meanwhile */ }
  }, [id, lang, finish]);
  usePolling(ask, POLL_MS, !!run && !isFinished(run) && !slow);

  const start = useCallback(async () => {
    setStarting(true);
    setError("");
    setSlow(false);
    try {
      const started = await discovery.startRun(lang);
      polls.current = 0;
      if (isFinished(started)) await finish(started);
      else setRun(started);
    } catch (e) {
      const wait = e instanceof DiscoveryError && e.status === 429;
      setError(wait ? T4[lang].runWait(minutesFrom((e as DiscoveryError).retryAfter)) : sayError(e, lang));
    } finally {
      setStarting(false);
    }
  }, [lang, finish]);

  const look = useCallback(() => { polls.current = 0; setSlow(false); }, []);
  return { run, slow, starting, error, finished: done.count, last: done.last, start, look };
}
