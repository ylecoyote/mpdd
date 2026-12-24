# Curlytron: Iteration 1A (isolated)

Artifact: task.md as supplied. Strategy Mode, requirements-only. Support for every finding is Requirements-Reviewed. No implementation was inspected and no check was executed. Priorities are proposals. `L8` means line 8 of task.md.

## Expanded findings

### C-1: The latency budget removes the buffering that the queues are meant to provide
- **Mechanism:** [L8 burst; L9 250 ms completed-work p99] -> A queue lets a consumer run slower than arrivals only if work may wait. Here completion is what the budget measures, so waiting work spends the budget. -> Consumers must be sized for almost the full burst rate, as the synchronous path is. The queues add hops without adding useful capacity slack.
- **Arithmetic:**
  - Assumptions: constant 800 requests/s for 60 s; empty initial backlog; FIFO; constant completion capacity μ in requests/s; "completed" includes all queued work; zero hop and service time, which favors the queues.
  - Delay at the end of the burst = (800 - μ) × 60 / μ seconds.
  - Requiring this to be ≤ 0.25 s gives μ ≥ 48,000 / 60.25 ≈ 796.7 requests/s.
  - The buffer therefore excuses about 3.3 requests/s, or 0.4% of burst capacity. Letting the last 1% of burst requests miss (480 requests) barely changes this: 47,520 / 59.65 ≈ 796.6 requests/s.
  - This is an idealized lower bound on capacity, not a sizing target.
- **What reverses it:**
  - *Completion meaning:* if some effects may finish after the response and outside the 250 ms, those effects can be buffered.
  - *Measurement window:* L9 gives no window. The 48,000 burst requests are 1% of 4,800,000 requests, about 40,000 s (11.1 h) at the 120 requests/s average. With one burst per window and no other misses, a longer window could let the entire burst miss while p99 still passes. A daily p99 would then hide the burst, whereas a per-minute p99 would not.
- **Basis:** Inferred from Observed inputs. **Confidence:** High for the arithmetic under its assumptions; Medium that all three effects count as completed work.
- **Feasibility:** Queue path meeting 250 ms is Unknown (no benchmarks, L15).
- **Proposed priority:** P0 decision gate for adoption.
- **Remediation/check:** The product or SLO owner defines, for each of the three effects, whether it must finish within 250 ms, and defines the p99 window. Do this before any queue benchmark, because it may make the benchmark unnecessary.

### C-2: The proposal bundles separable decisions; splitting them deletes most of the machinery
- **Mechanism:** [L3 event sourcing plus four queues for three calls; L12 no headcount] -> Event sourcing changes *which record is authoritative*. Queues change *when effects run*. Neither requires the other. task.md states no requirement for event history, temporal queries, or rebuilding state, and no failure of the current calls. It also does not explain why three calls need four queues. -> Six engineers would take on an event store, projections, event versioning, and four sets of consumers, retries, dead letters, and alerts without a stated requirement that needs them.
- **Simplification ladder (stop at the first step that satisfies the requirement):**
  1. Keep the three synchronous calls and current-state records. Add a deadline to each call within the 250 ms total. Retry only idempotent operations, and only within the remaining budget.
  2. If measured latency is too high and the calls are independent, run them concurrently. This adds no durable state. Independence is Unknown.
  3. If C-1 identifies a deferrable effect, move only that effect. Commit its intent in the same database transaction as the state change (one outbox table), then have one dispatcher deliver it with an operation ID. Bound attempts and backlog age, park exhausted items for a named owner, and disable the path by flag.
  4. Add a queue broker only if measured outbox load or isolation needs exceed step 3. Consider event sourcing separately, only when a history requirement exists.
- **Latency context:** The marginal p99s sum to 35 + 45 + 60 = 140 ms, leaving a nominal 110 ms. That sum is *not* the p99 of the total. By the union bound, at least 97% of requests finish all three calls within 140 ms, if run serially; the 99th percentile is not established. The baseline is plausible, not proven.
- **Principle check:** *First Principles:* no supplied invariant necessitates event sourcing, and a deferrable effect needs only durable intent. *SRP:* current state stays the single authority, and the dispatcher owns delivery only. *DRY:* event sourcing with a retained legacy model risks two definitions of current state, while an outbox row records intent and is not a second state model. Actual ownership in the code is Unknown.
- **Basis:** Bundling and missing rationale are Observed in task.md; operating burden is Inferred. **Confidence:** High on separability, Medium on burden.
- **Feasibility:** Step 1 is likely feasible but unverified. Steps 2 and 3 are Unknown.
- **Proposed priority:** P0 against adopting the bundle as proposed; P1 for the ladder.
- **Check:** The sponsor names the failure or requirement each component addresses. Any component without one is dropped.

### C-3: Replay, rollback, and non-exactly-once effects combine into a duplicate-effect hazard
- **Mechanism:** [L13 thirty-day rollback; L14 no exactly-once effects] -> (a) An event drives an external effect. (b) The consumer crashes after the effect but before acknowledgment, or operators replay events to repair a projection. (c) The effect runs again. (d) During rollback, the restored synchronous path may also run an effect whose message is still queued. -> Event sourcing's main recovery tool, replay, becomes a source of repeated external effects, and rollback creates two executors.
- **Scale:** 120 requests/s × 86,400 s × 30 days = 311,040,000 requests in the rollback window. At one or more events per request, that is at least 311 million events to reconcile or project back if the event log becomes authoritative. Assumes the average holds for the window.
- **Existing exposure:** A synchronous call that times out has the same ambiguity: the effect may have happened. The current design is not proven safe either.
- **Unifying remediation:** Assign one stable operation ID per intended effect at the original commit. Use it on every path: synchronous, dispatcher, retry, and rollback. The downstream deduplicates by that ID, or exposes a status lookup so ambiguous results are reconciled before retry. If it offers neither, stop automatic retry on ambiguity and route to an owner. Local deduplication alone cannot close the crash gap between effect and record. Keep current state authoritative throughout. For rollback, stop new enqueues, then drain or fence pending work before the synchronous path takes ownership of those IDs. Replay must never invoke external effects.
- **Principle check:** One ID and one executor per effect gives clear ownership. Downstream deduplication is justified trust-boundary redundancy.
- **Basis:** Constraints Observed; hazard chain Inferred. **Confidence:** High on the mechanism, Low on frequency.
- **Reachability:** Unknown; consumer design and downstream idempotency are not supplied.
- **Proposed priority:** P0 gate for any asynchronous effect; P1 for the existing synchronous path.
- **Check:** Inject a crash after the effect and before acknowledgment, then a rollback with messages pending. Pass means one business effect per operation ID and no lost intent.

## Other material findings

| Alias | Mechanism | Basis | Confidence | Reachability / feasibility | Priority | Remediation or check |
| --- | --- | --- | --- | --- | --- | --- |
| C-4 | The single writer is at 70% CPU at peak (L11). Event appends, projections, or outbox rows add load if they share it. If CPU scales proportionally with work, added work above 0.30 / 0.70 ≈ 43% of current peak work reaches 100% CPU; latency would likely degrade earlier. This is a nominal ceiling, not a safe allowance. Whether the 70% was measured during the 800 requests/s burst is unknown. | Observed input, Inferred effect | Medium | Unknown; event store location not stated | P1; a gate for any added write | Measure writer CPU, lock waits, and commit latency at 800 requests/s for 60 s, with and without the added write. The outbox in C-2 step 3 is subject to the same gate. |
| C-5 | Marginal p99s cannot establish end-to-end p99. Correlated slowness, call order, and local work are not supplied, so neither current compliance nor a queue benefit is shown. | Observed gap | High | Not applicable | P1 | Trace end-to-end completion p99 on the current path at average and burst load. |
| C-6 | Separate queues let one request finish some effects and not others. A request is complete only when its last required effect is, so any lagging required queue controls completion. | Inferred | Medium | Unknown; topology not supplied | P1 | Track completion per operation ID, and alert on oldest incomplete age rather than queue depth alone. |
| C-7 | After a consumer outage, backlog drains only with capacity above live arrivals. Example: a 5-minute outage at 120 requests/s leaves 36,000 requests; at a hypothetical 200 requests/s, draining takes 36,000 / 80 = 450 s. All delayed required work misses 250 ms. | Inferred; outage and drain rate Assumed | High on arithmetic | Unknown | P1 if queues are adopted | Set limits on backlog age, admission, and retries, then test recovery under live load. |
| C-8 | Events written during the thirty-day window must stay readable by both old and new code, so event schema changes become rollback constraints. | Inferred | Medium | Unknown | P1 if event sourcing is adopted | Rehearse rollback with events from every schema version in use. Avoided if current state stays authoritative. |

## Current recommendation

**Do not adopt event sourcing plus four queues now.** Keep the synchronous path and current-state authority, then measure it (C-5) and add deadlines and operation IDs where missing. Get the completion definition and p99 window (C-1). If one or more effects prove deferrable, trial one such effect through an outbox and single dispatcher, subject to the C-3 and C-4 checks. This is a proposed design direction; implementation is unverified.

**Evidence that would change this:**
- *Toward queues:* a written decision that specific effects may finish outside 250 ms, plus measurements showing that the synchronous path fails a requirement and that a queue prototype passes at 800 requests/s for 60 s, including consumer failure and recovery.
- *Toward event sourcing:* a stated requirement for authoritative history that a simpler audit table cannot meet, plus a rehearsed thirty-day rollback and writer headroom shown under load.
- *Toward even less change:* traces showing the current path meets 250 ms at burst with no failure that matters. Then steps 2 to 4 of C-2 are unnecessary.
