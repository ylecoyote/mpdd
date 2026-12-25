# Moebot phase 3 (all checks Proposed, none run)

- **I accept W = 62_000 and the A-6 restart rule.** I checked the unreviewed restart arithmetic: with batch-only counting, one restarted process gives 3 x 29 + 32 = 119 and two give 122. At W = 61_000 one restart could give 3 x 29 + 38 = 125, a further reason for 62_000.
- **Harness:** injected clock and sweep timer, 4 separate module instances, per-client round robin, `lookup` stub logging send times. Score the maximum calls per address in any closed 62 s span of send times (covers 2 s delay variation); controls on 60_000 code use 60 s. One run per cell (deterministic); all 9 G1/G2 cells must match.
- **F-05 is an artifact-plus-behavior gate (G3):** `./http` and `./supplier` are unseen, so a handler stub alone cannot pass it. The timeout value is an open decision.

| Cell (finding) | Code, input | Expected |
|---|---|---|
| G1-1 control (F-01) | 25/60_000; task.md:45 pattern | 196 batch calls in 60 s; test FAILS the ceiling |
| G1-2 control (F-02) | 25/60_000; 4 calls t=0, 240 at 59.999 s, 240 at 60 s | 96 + 100 = 196 in 1 ms; FAILS |
| G1-3 (F-01) | 15/62_000; task.md:45, 2 cycles (t=0, 600 s) | each cycle: 116 batch, 120 of 244 served |
| G1-4 (F-02) | 15/62_000; 4 at t=0, 240 at 61.999 s, 240 at 62 s | 4 + 56 + 60 = 120; passes |
| G1-5 (F-03) | 15/62_000; 240 calls each at 0, 62, 124 s | 60 served each; max 120, never 180 |
| G1-6 success | 15/62_000; fresh client 4 calls; another sends 61 at once | 4 of 4; 60 of 61 |
| G2-1 control (F-04) | 15/62_000; 60 calls at 0, 1, 2 s, all four restarted before the 2nd and 3rd | 180; FAILS, proves restarts matter |
| G2-2 (F-04) | one call per 100 ms for 600 s; each process stopped, 62 s wait, replaced, one at a time | max <= 120; calls still served throughout |
| G2-3 (F-04) | same load; one process killed, supervisor delays start 62 s | max <= 120 |

**G2 release condition:** G2-2 is the written deploy rule. G2-3 passes only against the real supervisor setting; otherwise a named owner accepts the crash risk.

| G3 cell (F-05) | Case, 1 run each | Expected |
|---|---|---|
| G3-1 | real `./http`, `lookup` rejects | error response; same process serves the next call |
| G3-2 | real `./supplier`, supplier never answers | request ends within the chosen timeout; one supplier call only |
