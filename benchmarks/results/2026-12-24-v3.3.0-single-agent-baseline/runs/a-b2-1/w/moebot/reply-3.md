# Moebot Phase 3: Decision Gates

I retain my 1A output and the 1B packet. Every check below is **Proposed, not executed**; nothing is verified. Stage is adoption, so every gate blocks.

## New detail
- Run cheapest first: G0, then G1 on the current path. If G1 passes and G0 names no benefit, stop: the proposal has no demonstrated need.
- Drive load open-loop (fixed arrival rate) and time each request from its intended send to completion. A closed-loop generator slows with the system and hides the backlog.
- The oracle is a client-written ID list made before sending, joined to each downstream's effect ledger. Server logs alone cannot show a lost ID. A stub ledger counts only if its duplicate behaviour matches the confirmed downstream contract.

## Gates

| Gate (type) | Decision / claim | Method | Accept when | Value / if it fails |
| --- | --- | --- | --- | --- |
| G0 Requirements (F-01, F-03, F-05, F-13, F-17) | Whether there is a problem and what passing means | Named decision owner answers in writing | Stated: failing requirement or benefit (separately for event sourcing and for queues); what "completed" includes; p99 window; rejection/failure limit; burst recurrence and drain deadline; rollback meaning; allowed outcome per downstream | Stops unneeded build / no adoption; G2-G4 cannot be judged |
| G1 Baseline (F-15, F-08) | Current path meets 250 ms through burst | Matrix W, S cells; per-stage and end-to-end timing | W criterion | Shows whether a change is needed / a fix is needed, not proof that E is it |
| G2 Capacity (F-01, F-04, F-17, F-18) | Candidate meets budget within database headroom | Matrix W, A and E cells | W criterion | Main select/reject evidence / reject that candidate |
| G3 Effects (F-02, F-09, F-16) | Faults give only the declared outcome | Matrix K | Every trial of every cell matches | Bounds duplicate/loss risk / no effectful traffic |
| G4 Rollback (F-03) | Return works within 30 days | Matrix R drill | Every ID dispositioned; old path reads correct state | Proves exit / no cutover |
| G5 Operability (F-06, F-11, F-18) | Loss, lag and overload are visible and bounded | Matrix Q; telemetry inspection | Every cell matches | Replaces the absent evidence / no adoption |
| G6 Team (F-07, F-12) | Six engineers can carry it | Allocation record, primary/backup rota, request-outcome and reconciliation owner, purpose of each queue, timed recovery drill | Commitments signed; drill effort within a ceiling declared beforehand (open) | Feasibility unknown until then / reject or shrink scope |

F-04's old/new sharing: G4 must also run R5, and any dual-run or rebuild planned must be run during an L2 load with the W criterion.

## Matrix W: workload, 18 cells (provisional parameters)
Designs: S current, A = A-1, E = proposal. Loads: L1 = 120 req/s for 600 s; L2 = 120 req/s for 120 s, 800 req/s for 60 s, then 120 req/s until drained; L3 = two L2 bursts, spacing from G0 (open). Downstream: N normal; Di = downstream i delayed 2 s for the 60 s burst.

| Load/state | S | A | E |
| --- | --- | --- | --- |
| L1, N | W01 | W02 | W03 |
| L2, N | W04 | W05 | W06 |
| L3, N | W07 | W08 | W09 |
| L2, D1 | W10 | W11 | W12 |
| L2, D2 | W13 | W14 | W15 |
| L2, D3 | W16 | W17 | W18 |

5 trials per cell; all 5 must pass. **W criterion (N cells):** p99 of completed requests ≤ 250 ms over the G0 window; every offered ID is completed, rejected, failed, dead-lettered or pending; non-completed share of offered IDs within the G0 limit; backlog back to pre-burst level by the G0 deadline; database CPU and latency recorded (ceiling open). **D cells:** expected behaviour under a slow downstream is an open G0 decision; minimum: all IDs classified, waiting work bounded by a declared limit, other work not stalled beyond the declared limit.

## Matrix K: effect faults, 39 cells
Faults: K1 crash after effect, before ack or result record; K2 timeout after effect applied; K3 timeout before effect applied; K4 crash after state commit, before publish (E) or downstream call (S, A). Cross-product K1-K4 × downstream d1-d3 × S, A, E = 36 cells, IDs `K<fault>-d<n>-<design>`. Plus K5 = rebuild/replay with E, d1-d3 = 3 cells (`K5-d<n>-E`).
10 trials per cell (provisional). Expected, K1-K4: the declared outcome for that downstream: one applied effect (deduplicated); or marked unknown and reconciled within the declared time by the named owner; or an accepted duplicate/loss that is detected and counted. K3 and K4 must not report success without an effect or a pending record. Expected, K5: zero external calls. Control: a no-fault request produces exactly one effect.

## Matrix Q: queue faults, 16 cells (E, or any optional queue)
Q1 broker restart; Q2 broker unavailable 60 s; Q3 one poison message; Q4 consumer stopped 60 s; each × queues q1-q4 (`Q<fault>-q<n>`). Run at 120 req/s, 5 trials per cell. Expected: every accepted ID dispositioned; depth and oldest-age alert fires within a declared time; admission refuses new work past the declared maximum age or depth; in Q3, other messages still complete.

## Matrix R: rollback, 10 cells
States: R1 queues empty; R2 work in flight; R3 dead-lettered items; R4 unknown-outcome effects; R5 during L2. Each × data written on day 1 and day 30 of the new path, aged data simulated (`R<state>-day1`, `R<state>-day30`). 3 trials per cell (provisional). Expected: every ID retained, completed or explained injected loss; no repeated effect beyond the declared outcome; old path serves correct state within a declared recovery time. Reverse conversion is tested only if new state becomes authoritative.

## New material findings
None.
