# MPDD run trace (Mode A, relayed workers)

Contract: Strategy Mode, release decision, focused breadth. Roster: Larrynator, Curlytron, Moebot (Shempomatic not needed: a decision review of a fixed readout). Retry policy: one retry per transient worker failure. All paths are relative to the base folder.

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
- Received: 3 of 3. No peer material was in any packet.
- Adjudications: none yet (no challenges). Registered F-01 to F-11 plus F-01a (w/registry-1A.md). Orchestrator recomputed the decisive figures from task.md; they match the workers' hand arithmetic.

## Phase 1B
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md (each carries the registry, w/registry-1A.md, and all 1A replies)
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md
- Received: 3 of 3.

## Adjudication and Materiality Lock
- Full record: w/adjudication-1B.md (rulings A1 to A10, registry corrections, new F-05a, F-12, F-13).
- Lock ML-1 (F-05, F-05a, F-07, F-13): the release value measure and whether the rerun can answer it.
- Phase 1C skipped: Shempomatic not active.

## Operational note
- While building 1B, a command of mine that included a stray cleanup line naming /tmp/nothing was held by a safety hook and did not run. Nothing was written or deleted. I removed the /tmp lines and ran only the writes inside the base folder.

## Phase 2 (lock ML-1)
- Packets: w/larrynator/packet-2.md, w/curlytron/packet-2.md, w/moebot/packet-2.md
- Replies: w/larrynator/reply-2.md, w/curlytron/reply-2.md, w/moebot/reply-2.md
- Received: 3 of 3.
- Adjudications: w/adjudication-2.md (B1 to B6, new F-14 to F-16).

## Iteration 3 trigger
- Run: F-01 (mismatch of unknown cause in assignment or recording) remains an unresolved P0 operational flaw.

## Phase 3
- Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md
- Received: 3 of 3.
- Rulings: C1 (Moebot's B3 wording) Accepted. C2 (split failure: Larrynator "discard", Moebot "pause, diagnose") pause and diagnose, unexplained discards. C3 (Curlytron time-box vs Moebot "cause identified") time-box the log search; a named owner signs any unexplained gap. New F-17 (L-11), F-18 (M-12).

## Final synthesis
- out/report.md. Verdict: RERUN. 20 registry entries, all dispositioned. Phase 1C skipped (no Shempomatic). 12 worker turns, no retries.
- Artifact: task.md SHA-256 8857ea66f6fc452d3bc9a62d94c5b3174d95fa988c9345fa05d0ec73a19cb8b3
