# Curlytron 1B: informed cross-critique

## Challenges to Moebot
1. **F-01 (M-1):** "Misses the budget by orders of magnitude" holds only for the illustrative C = 400. Under the same model C = 790 gives a last-arrival wait of about 0.76 s, a clear miss but not that; keep the roughly 797 rps threshold and drop the generalised severity.
2. **F-03, F-12 (G1):** A current path that meets p99 ≤ 250 ms removes the latency and burst case only. G1 cannot by itself decide "whether there is a problem to solve", because outage coupling or a history requirement would survive it.
3. **F-05 (M-2):** The 311 million figure is request volume, not state needing reconciliation. If the existing store stays authoritative and compatible, rollback need not reconcile 30 days of requests, so the blast radius is conditional on state divergence.
4. **F-05 (G3):** "No unexplained duplicate effects" lets a duplicate pass once someone explains it. The owner should set the permitted duplicate outcome per effect beforehand, with zero for any effect that cannot tolerate one.
5. **F-04 (G4):** Keeping an unsupported effect off the queue does not make it safe, since M-4 itself says synchronous retries share the ambiguity. The failure branch also needs a no-blind-retry or reconciliation rule for the current path.
6. **F-02 (M-3):** "Likely cliff" goes beyond the evidence while reachability is Unknown and write share is unmeasured. "Unmeasured constraint" is what 70% CPU supports.

**Conceded:** M-8 is right that call dependency order deserves P1 (F-08), because it decides whether the concurrent-call alternative exists. The unexplained fourth queue alone remains P2.

## Registry meaning check
- **C-1 → F-01, C-4 → F-02, C-5 → F-04, C-6 → F-09, C-8 → F-08, C-9 → F-10:** meaning kept.
- **C-7 → F-03:** kept. The "no latency benefit established" clause is broader than C-7 and comes from L-3; I do not dispute it.
- **C-3 → F-05: changed.** My event-sourcing-specific consequence is missing: if events become authoritative, the old model must be maintained throughout the window, and the safe variant (legacy authoritative, events derived) removes much of the reason to adopt event sourcing now.
- **C-2 → F-12 and the proposal paragraph: partly lost.** F-12 keeps only the missing requirement. The proposal paragraph drops the per-downstream unknown-outcome rule (query, reconcile or accept), per-call deadlines, explicit rejection of excess load, and capped retry with parking of failures. Please keep these; they are the failure responses of the alternative.

## New entries
- **C-10** (P1, Inferred, confidence High, reachability Unknown; relates to F-06, F-07): The task gives a latency budget for completed work but no success, loss or rejection bound. Admission control, deadlines or dead-lettering could all pass p99 by leaving work out of the "completed" population. Gate: the owner states the minimum completion fraction and a deadline for every accepted request, and G1 and the burst test report accepted, completed, rejected and parked counts.
- **C-11** (P2, Inferred, Medium; applies to the C-2 alternative): Concurrent issue changes partial-failure behaviour, even with no data dependency. A call that a serial path would have skipped after an earlier failure may already have taken effect. "Independent" must therefore cover abort and compensation semantics as well as inputs.
