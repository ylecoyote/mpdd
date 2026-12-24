# Curlytron: 1A independent contribution

Strategy Mode. Artifact: `task.md` only. Support: Requirements-Reviewed. Nothing here was executed; implementation unverified.

**Position:** Do not adopt event sourcing or the four queues now. Keep current-state tables authoritative, measure the existing path jointly, and run calls concurrently where they are proven independent. If one effect is shown to be deferrable, defer that effect alone through a transactional outbox. No supplied requirement calls for event history or for deferral.

## Expanded findings

### C1. A queue barely buys burst capacity when the budget covers completed work
- **Evidence anchor:** `task.md`: "Completed-work p99 budget of 250 ms"; "800 requests/second for 60 seconds, totaling 48,000 requests".
- **Chain:** Deferral normally trades delay for lower peak capacity. Here the delay counts against the budget.
  - Model: FIFO, empty at burst start, constant 800 requests/s arrivals for 60 s, constant completion rate m requests/s, zero service and broker time, and the whole 250 ms given to waiting.
  - The last arrival waits 60 x (800 - m) / m seconds. Keeping that at or below 0.25 s needs m >= 48,000 / 60.25 = about 797 requests/s.
  - The queue therefore lowers the completion rate needed by about 0.4%. Real service and broker time makes the saving smaller.
- **Escape hatch, currently unknown:** the p99 measurement window.
  - If p99 is judged within the burst, the result is about the same: excluding the latest 1% of arrivals still needs about 797 requests/s.
  - If it is judged over a long window, one entirely late burst could fit in the 1% allowance. That needs at least 48,000 / 0.01 = 4.8 million requests, or about 11.1 hours at 120 requests/s, with one burst and no other late work.
- **Impact:** Acknowledging early does not satisfy the stated budget. Queues help only if the owner redefines "completed", excludes some effect from it, or accepts late bursts under a long window.
- **Basis:** Inferred from Observed inputs under the stated model. **Confidence:** High for the arithmetic, Medium for applicability. **Reachability:** Unknown; the completion rate is not supplied. **Priority:** P1.
- **Remediation:** The product owner states, for each of the three effects, whether it must finish inside 250 ms, and states the p99 window. Any effect that must finish inside it stays synchronous.

### C2. Replay, redelivery and rollback meet at the same unprotected external effect
- **Evidence anchor:** `task.md`: "Exactly-once external effects unavailable"; "Thirty-day rollback required"; "No queue benchmarks, failure injection, or queue telemetry".
- **Chain:**
  1. A consumer performs an external effect and crashes before acknowledging. Redelivery repeats the effect.
  2. Rebuilding state from events repeats effects too, if effect handlers are not separated from replay.
  3. During rollback, the restored synchronous path can reissue effects still sitting in queues, or strand them if the queues are switched off.
  4. Events written since cutover may have no equivalent in the old state model, so the old path resumes on stale state unless that state was kept current.
- **Structural unification:** Give each intended effect one stable identity (business operation ID plus effect type), created with the business change. Synchronous retries, any later outbox and rollback reconciliation all use that identity. This turns three duplicate-handling policies into one. It does not create exactly-once effects: a downstream must honour the key or support lookup by it. Otherwise ambiguous outcomes need reconciliation.
- **Impact:** Duplicate or missing external effects, plus a rollback that restores code but not state. Rollback cannot undo effects already performed.
- **Basis:** Constraints Observed; chain Inferred. **Confidence:** High that the hazard class exists, Low on its frequency. **Reachability:** Unknown; no handler or rollback design is supplied. Ambiguous timeouts can also affect today's synchronous calls. **Priority:** P1 now; it blocks any later queue adoption until tested.
- **Remediation:** Confirm idempotency-key or lookup support for each downstream. For any deferred effect, keep the current-state tables authoritative throughout the rollback window. The rollback procedure is: stop new enqueues, drain or explicitly hand over pending identities, reconcile each one, then re-enable the synchronous path.

### C3. The proposal bundles two separable decisions, and neither has a named requirement
- **Evidence anchor:** `task.md`: "event sourcing plus four durable queues to replace three synchronous calls"; "Single-writer database at 70% CPU during peak"; "No additional headcount".
- **Chain:** Event sourcing changes who owns state. Queues change when effects happen. Either can be adopted alone, and `task.md` states no audit, replay, temporal-query or deferral need for either. It also does not say what the fourth queue does.
- **Impact:** The team would take on an event store, projections, schema evolution, four queues, retry and dead-letter handling, and reconciliation, with no stated benefit. If the event store, projections, outbox or deduplication records share the current database, they add work to the one writer already at 70% CPU. The size of that addition is unknown, and 70% CPU does not establish remaining request capacity.
- **Basis:** Absence of a stated need Observed; burden Inferred. **Confidence:** High on the missing need, Medium on burden. **Reachability:** Not applicable to the missing need; Unknown for database saturation. **Priority:** P0 for the adoption decision, because the justification and capacity evidence are absent now.
- **Remediation:** Reject the bundle. Require a separate named requirement for event sourcing and for each queue before reconsidering either.

## Compact findings

| Alias | Mechanism | Basis | Confidence | Reachability | Priority |
| --- | --- | --- | --- | --- | --- |
| C4 | The three marginal p99s do not give a joint p99. Run sequentially, 35 + 45 + 60 = 140 ms; the union bound says at most 3% of requests exceed that sum from these calls, whatever the correlation. That guarantees about p97, not p99, and excludes local work, database time and retries. So 140 ms neither proves the current path passes nor shows it fails. | Inferred | High | Unknown | P1 |
| C5 | Concurrent calls may shorten the path with no new durable component. The same bound gives at most 3% above 60 ms for the slowest of the three, before overhead. This needs calls with no ordering or data dependency, defined partial-failure handling, and downstreams that tolerate the changed concurrency. | Inferred | Medium | Unknown: dependencies not supplied | P1 |
| C6 | Operating the queues has no allocated owner, on-call cover, recovery drill or measured effort. Operational feasibility is unknown, and six engineers with no added headcount is a hard constraint. | Headcount limit and missing telemetry Observed; missing ownership is an unknown input | High | Unknown | P0 for adoption |
| C7 | "Thirty-day rollback" is ambiguous: reversible at any time in the 30 days after cutover, or a rollback that may take up to 30 days. The first requires old state to stay current throughout; the second permits a slower reverse migration. | Observed wording, Inferred consequence | High | Not applicable | P1 |
| C8 | Whether the 70% CPU reading was taken during the 800 requests/s burst is not stated, nor is which work consumes it. If the calls hold transactions or connections open, moving them outside the transaction may help more than queues would. | Assumed | Low | Unknown | P2 |

## Proposal check

| Option | First Principles | SRP: state owner | DRY: authoritative knowledge | Ruling |
| --- | --- | --- | --- | --- |
| Existing synchronous calls, current-state tables | Serves the completed-work budget directly; whether it meets it is unmeasured | Assumed: the application database owns business state | Assumed: one current-state definition | Keep and measure |
| Concurrent independent calls | Addresses latency only, if measurement shows a need | Unchanged | Unchanged | Preferred first change if latency fails |
| Outbox for one proven-deferrable effect | Needed only if the owner allows that effect to finish later | Database owns business state and delivery intent; the worker owns delivery attempts only | Effect identity defined once, with the business change | Conditional |
| Event sourcing plus four queues | No stated requirement needs event history or four queues | Moves state authority to the event log; projections become derived | Risks two authorities while old state is kept for rollback | Reject now |

The outbox also writes to the constrained database: an insert and a completion update for each deferred effect, unless designed otherwise. It is smaller, not free.

## Recommendation

**Do not adopt.** Confidence: High that adoption is unsupported by the supplied evidence; Low on whether the current path meets 250 ms, since no joint measurement exists.

Order of work:
1. Settle completion semantics, the p99 window and the rollback meaning.
2. Measure the current path end to end.
3. If it misses the budget, make independent calls concurrent and retest.
4. If the owner allows one effect to finish later, prototype an outbox for that one effect.

What would change this:
- **Toward one queue or outbox:** an effect is confirmed deferrable, its downstream supports idempotency or lookup, and the added database load is measured as acceptable.
- **Toward event sourcing:** a named audit, replay or temporal requirement that an append-only audit table cannot meet, plus demonstrated rollback and committed ownership.
- **Toward doing nothing:** the current path passes at burst load with acceptable failure handling.

## Checks (all Proposed, none executed)

**K1. Requirement gate (C1, C3, C7).** The product owner answers in writing: which effects must finish inside 250 ms, the p99 window, which rollback meaning applies, and any need for event history. Pass: all four are answered. Failure: the queue and event-sourcing paths stay blocked.

**K2. Baseline measurement (C4, C5, C8).** Four cells, five 60-second trials each, in a representative non-production environment:

| Cell | Arrival rate | Calls | Expected outcome |
| --- | --- | --- | --- |
| K2-1 | 120 requests/s | Current order | Meets the pass rule |
| K2-2 | 800 requests/s | Current order | Meets the pass rule |
| K2-3 | 120 requests/s | Concurrent where independent | Meets the pass rule |
| K2-4 | 800 requests/s | Concurrent where independent | Meets the pass rule |

- Pass rule: in all five trials, p99 over every request offered in that trial is at most 250 ms, and every request reaches its correct final state with all three effects completed. Failed or dropped requests count as over budget, so shedding load cannot pass.
- Record per-call and joint latency, database CPU, and transaction duration. Trial count and duration are Assumed / Provisional.
- Consequence: if K2-2 passes, latency gives no reason to change. If K2-2 fails and K2-4 passes, choose concurrency. If both fail, find the bottleneck before choosing any mechanism. If no calls are independent, K2-3 and K2-4 do not apply.

**K3. Deferred-effect fault test (C2), only if K1 allows deferral.** Five cells, 30 trials each, one uniquely identified effect per trial:

| Cell | Case | Expected outcome |
| --- | --- | --- |
| K3-1 | No fault (success control) | Effect present once, marked complete |
| K3-2 | Worker crash before the external call | Effect present once after recovery |
| K3-3 | Worker crash after the external call, before recording completion | Effect present once after recovery |
| K3-4 | Downstream times out after performing the effect | Effect present once after recovery |
| K3-5 | Rollback while the effect is pending | Effect present once, with one recorded owner |

Pass: all 30 trials in every cell match, checked by effect identity against a list recorded before the run, with none unaccounted for. Any failure blocks deferral. A pass shows zero observed failures in this matrix only.

**K4. Capacity gate (C6), before any durable component is adopted.** Named primary and backup owners, allocated time, a completed recovery drill, and measured effort within a ceiling set beforehand. The ceiling is an open decision for the team. Failure: adoption stays blocked.
