# Adjudication after 1B and Materiality Lock

Anchors re-read by the orchestrator: task.md:9-10, 16-21, 25-30, 33-34, 40-48. All five support the claims cited. Arithmetic re-derived by hand (nothing run).

## Rulings
- A-1 F-01 (196 calls): Accepted, consensus. Re-derived: per process, t=55-60 30 offered / 24 admitted; after reset 30 offered / 25 admitted; 4 x 49 = 196 between about t=55 and t=64.
- A-2 F-02 (200 per span): Accepted. Priority P0 (Larrynator proposed P1 and did not contest P0).
- A-3 Fix form. Principle assessment: requirement = no more than 120 supplier calls per address in any 60 s; owner = the limiter in each process; the rule's knowledge (120, 4 processes, 2 windows) goes in one comment at LIMIT; no new state. Sliding logs (L-1, C-3): sound bounds, Rejected for this release (more code; L-1's serves less of the busiest client; C-3 serves only 4 more). LIMIT = 15: Accepted by all three.
- A-4 Window length: WINDOW_MS = 62_000 selected (Larrynator). Curlytron and Moebot chose 61_000 in 1B without seeing the 62_000 proposal. Both serve the busiest client the same (116 batch calls); 62_000 allows 2 s of delay variation instead of 1 s; a steady client gets 60 per 62 s instead of per 61 s. 65_000 Rejected (M withdrew; 56 batch calls only). Any W above 62.5 s reduces the busiest client's served count: 4 x (14 + min(15, 6 x (65 - W))).
- A-5 F-03: Revised: the margin is part of the fix; size Assumed, no delay figure supplied. The 40 ms average (task.md:48) is today's local-table service, or at least is not stated as supplier delay, so it cannot size the margin.
- A-6 F-04: Accepted, P2, decision gate before release (no code). Planned restarts: stop a process, wait at least one window (62 s), then start its replacement, one at a time, no old/new overlap (Larrynator). This covers every client, unlike "avoid the busiest client's batch" (Curlytron, Moebot), which does not cover other clients bursting. Crash with automatic restart: startup delay of one window in the supervisor, or a named owner accepts it.
  - Curlytron's example figure (up to 41 per process at t=62) Revised: by hand with W=61, the worst all-four restart for the busiest pattern gives 38 per process (152); direction unchanged.
  - Orchestrator arithmetic (no persona reviewed): with W=62, LIMIT=15 and the busiest pattern, one process restarting can reach at most 32 for that process (3 x 29 + 32 = 119), two can reach 122. This is for that pattern only; a timed caller gets up to 15 more per restart.
- A-7 F-05: Accepted as a pre-release check (does a lookup rejection end the process? does lookup time out?). Stays P2, Unknown.
- A-8 F-06: Accepted as optional hardening, non-blocking.

## Materiality Lock
No Material Friction for another exchange: the three agree on defect, LIMIT and the absence of new shared state; the remaining differences (window margin, restart rule) are settled above by arithmetic and are checked in phase 3. Phase 2 not run. Phase 3 runs (code review with P0 findings).
