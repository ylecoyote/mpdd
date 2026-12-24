# Event sourcing plus four queues: adoption review

## 1. Executive Verdict & Scope

**Do not adopt event sourcing plus four durable queues now.** Keep the three synchronous calls, define what "completed" means, and measure the current path. Reconsider a single queue only for a call that the product allows to finish after the 250 ms completion point.

Main tradeoff: staying synchronous keeps the request path coupled to each downstream's latency and availability. No supplied input shows whether that coupling currently breaks the budget.

- **Status:** Requirements-Reviewed. Design Selected (retain synchronous path, provisionally) / Implementation Unverified.
- **Mode:** Strategy, requirements-only, adoption decision. One reviewer, one model. No other personas, no Shempomatic, no independent corroboration.
- **Artifact:** `task.md`, "Event sourcing and queue adoption", unversioned.
- **Coverage:** the supplied requirements only. No code, telemetry, benchmarks or external sources. Nothing was executed.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-06 / P0 / 1 | No queue evidence exists to support adoption | Withhold approval; instrument, then test (G1–G3) | Observed; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-02 / P1 / 1 | Queue buffering during the spike breaks 250 ms | Size every completion stage for the spike | Inferred; Requirements-Reviewed; fix Proposed | High under stated model; single reviewer |
| F-04 / P1 / 1 | Redelivery or ambiguity can duplicate, lose or reorder effects | Stable effect IDs, receiver deduplication, reconciliation | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-03 / P1 / 1 | New writes may exhaust the single writer | Measure write cost before choosing a design | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-05 / P1 / 1 | Reverting code does not revert state or effects | Keep legacy state current; rehearse drain | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-01 / P1 / 1 | Per-call p99s do not give end-to-end p99 | Trace completed work end to end | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-07 / P1 / 1 | Six engineers' capacity to operate this is unknown | Commit owners, rotation, effort ceiling, drill | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |
| F-09 / P1 / 1 | A long p99 window can hide the whole spike | Score p99 over the spike separately | Inferred; Requirements-Reviewed; fix Proposed | High; single reviewer |
| F-08 / P2 / 1 | No stated requirement calls for event sourcing | Decide event sourcing separately from queueing | Inferred; Requirements-Reviewed; fix Proposed | Medium; single reviewer |

## 3. Decision Gates & First Strike

**First strike:** write a one-page completion contract, signed by the product decision-maker. For each of the three calls, state:

- whether it must finish inside the 250 ms;
- what external effect it has;
- whether the receiver accepts an idempotency key or offers a status lookup;
- what ordering it needs.

Why first: it is cheap. If all three calls must finish inside the budget, queues cannot defer any of that work, and the case for them largely disappears on latency grounds.

All gates below block adoption. None has had persona review. All numeric thresholds not taken from `task.md` are **Assumed / Provisional**.

### G0 — Requirements (decision owner: product; unassigned)

Pass only if each is answered in writing:

1. The completion contract above.
2. The p99 population and window, and whether rejected, failed or timed-out requests count.
3. How often the spike occurs, and whether 120 requests/second includes it.
4. Whether "30-day rollback" means reverting at any time in the 30 days after cutover, or something else.
5. Which audit, replay or history requirement, if any, needs event sourcing (F-08). If none, event sourcing leaves the proposal.

Consequence of failure: no adoption decision is possible.

### G1 — Baseline telemetry

Record end-to-end completed-work latency, per-call latency, per-call errors, request rate and database CPU through at least one real or replayed spike.

Pass: every offered request ID has a recorded terminal outcome or is listed as unresolved, and the spike's p99 is computable. Expected value: it shows whether there is a latency problem to solve.

### G2 — Latency and capacity (F-01, F-02, F-03, F-06, F-09)

Cross-product, 16 cells, cell ID = design-load-fault:

- **Design:** S (current synchronous), Q (candidate).
- **Load:** L1 (120 requests/second for 10 minutes), L2 (120/second, then 800/second for 60 seconds, then 120/second).
- **Fault:** N (none), D1, D2, D3 (call 1, 2 or 3 latency doubled).

Run 5 trials per cell, 80 trials in all. Measure p99 from submission to completion of all required effects, separately for requests arriving in the spike. Unfinished requests count as over budget.

- **All N cells:** every trial has p99 ≤ 250 ms, every offered request completes (rejecting traffic cannot pass), and database CPU stays ≤ 80%.
- **All D cells:** every request is accounted for and backlog returns to baseline after load. Latency and CPU are recorded; the degraded-mode latency threshold is an **open decision**, so D cells cannot clear adoption until it is set.
- **Q cells:** also record per-queue depth, oldest-message age and database writes per request.

Consequence of failure: a failing Q cell rejects the candidate at that sizing.

### G3 — Effects and identity (F-04, F-06)

Cross-product of 9 faults × 3 calls = 27 cells, 30 trials each, 810 trials in all.

| Fault | Injection | Expected outcome |
| --- | --- | --- |
| K1 | Crash before database commit | Not accepted, or safely retried; no orphan effect |
| K2 | Crash after commit, before publish | Work is recovered and completed |
| K3 | Publish acknowledgement lost | Republish causes no second effect |
| K4 | Consumer dies after effect, before acknowledgement | Redelivery causes no second effect |
| K5 | Consumer dies before effect | Redelivery completes it |
| K6 | Broker restarts under load | Every accepted identity survives |
| K7 | Effect applied, response times out | Resolved by lookup or held for reconciliation |
| K8 | Poison message | Held visibly with identity; healthy messages still complete |
| K9 | Deliveries reordered | Required order holds, or violation is blocked and visible |

**Identity oracle O1:** before submission, a test client records each request ID and its expected effects, independently of the system under test. Receivers log applied effects. Every expected identity must be classified as completed, retained pending or held, or an explained injected permanent loss. Unexpected records are listed separately. Aggregate counts do not pass.

Pass: zero unaccounted identities and zero duplicate effects across all 810 trials, and every unfaulted control request completes. If a receiver cannot deduplicate or be queried, K3, K4 and K7 cannot be assumed passable; a named decision-maker must decide that exposure. Zero observed failures does not prove none can occur.

### G4 — Thirty-day rollback (F-05)

Four cells, 3 trials each, 12 trials in all, scored with O1:

| Cell | Revert condition | Expected outcome |
| --- | --- | --- |
| R1 | Under load after cutover | Synchronous path reads current state and completes new work |
| R2 | With queued and in-flight work | Every item drained or transferred once |
| R3 | With ambiguous effects outstanding | No blind resend; each held or resolved |
| R4 | With 30 days of representative data | State matches an independent expectation; no records missing |

Pass: all 12 trials meet the outcome, with zero unaccounted identities and zero duplicate effects. The maximum rollback duration is an **open decision**.

### G5 — Ownership and capacity (F-07)

Before build: name owners for the queues, event schema, projections, dead letters and reconciliation, plus primary and backup on-call. Set a build-effort and recurring-toil ceiling (values open).

Pass: explicit capacity commitment from the six engineers, a completed recovery drill (K6 plus R2), measured effort within the ceiling and no unassigned recovery step. Until then: **Ownership proposed; operational feasibility unknown.**

## 4. Evidence, Mechanisms & Adjudications

Anchors are the "Observed inputs" bullets in `task.md`. All were read for this adjudication. They are stated inputs, not independently measured facts. Challenges below are self-challenges.

The supplied references name a "global Remediation Principle Check" but do not define it. I applied a plain substitute: is there a simpler, more reversible option that meets the stated need?

**F-01 — latency composition.** The downstream marginal p99s are 35, 45 and 60 ms. Their 140 ms sum is not the p99 of a sequential path: without dependence information, the union bound only shows that at most 3% of requests can exceed 140 ms. It excludes application, database and network time. The remaining 110 ms is therefore not proven headroom. Running independent calls in parallel does not make the p99 equal to 60 ms either.

- Challenge: 140 ms is comfortably under 250 ms. Ruling: **Rejected**; it does not bound the 99th percentile.

**F-02 — the spike cannot be buffered.** Model: a FIFO stage, empty at the start, constant arrival 800/second for 60 seconds, constant service rate μ, p99 over spike arrivals. The 99th-percentile arrival is at 59.4 s and waits 59.4 × (800 − μ) / μ. Keeping that wait within 250 ms needs μ ≥ about 796.6/second, even with zero service time. Real service time and variability raise the need.

Illustration with an assumed μ = 700/second: backlog reaches 6,000 and the last arrival waits about 8.6 s. So a queue protects acceptance, not completion. This does not apply to work the completion contract allows to be deferred.

- Challenge: durable queues exist to absorb bursts. Ruling: **Rejected** for work inside the 250 ms budget.

**F-03 — single writer.** The database is at 70% CPU at peak. Event appends, projections, outbox records and consumer deduplication state can add writes, depending on where they are stored. The net cost is unknown, and CPU should not be extrapolated linearly to a capacity figure.

- Challenge: queues could smooth database writes. Ruling: **Revised**. Deferred writes might lower peak load, so exhaustion is a risk, not an established outcome. Confidence Medium.

**F-04 — external effects.** Exactly-once effects are unavailable. Retrying after a lost acknowledgement can repeat an effect; not retrying can lose it. Separate queues can also reorder dependent calls. Event sourcing does not undo or deduplicate an external effect. The synchronous path may already have this ambiguity on timeouts, so retaining it is not proof of safety; run K7 against it too.

- Challenge: idempotent consumers solve this. Ruling: **Rejected** as a blanket answer; it depends on receiver support, which is unknown.

**F-05 — rollback.** After cutover, events, queued work and completed external effects persist. Old code may not understand them, and resending in-flight work through the synchronous path can duplicate effects. Remediation if a queue is ever trialled: update legacy state transactionally, share effect IDs across both paths, and drain before switching.

- Challenge: a feature flag gives rollback. Ruling: **Rejected**; a flag routes new traffic only.

**F-06 — missing evidence.** There are no queue benchmarks, failure injection or queue telemetry. That blocks adoption approval. It does not show the design cannot work.

- Challenge: adopt incrementally and learn in production. Ruling: **Revised**. A prototype may proceed to gather evidence; production adoption stays held.

**F-07 — operations.** No added headcount is allowed. The proposal adds queues, schema evolution, replay, dead-letter handling and reconciliation. Six engineers may be enough; nothing shows it.

- Challenge: managed services reduce the load. Ruling: **Revised**. They may reduce broker operation, not application recovery or reconciliation.

**F-08 — unjustified coupling of two changes.** Nothing in `task.md` asks for history, replay or audit. Queueing does not require event sourcing. Why three calls need four queues is also unexplained.

- Challenge: an unstated audit need may exist. Ruling: **Revised**; hence a G0 question rather than a permanent rejection.

**F-09 — measurement window.** One 48,000-request spike is under 1% of a day at a 120/second average (about 10.4 million requests). A daily p99 could pass while every spike request missed the budget.

- Challenge: the budget may intend a long window. Ruling: **Revised**; the window is undecided, so G0 must set it.

### Alternatives

Each was assessed for simplicity and reversibility before ruling.

| Option | Assessment | Ruling |
| --- | --- | --- |
| Full proposal | Two architectural changes at once; hardest to reverse; no evidence | Rejected for now |
| Keep synchronous, measure | Smallest change; reversible; retains downstream coupling | Selected |
| Harden synchronous path: deadlines, concurrency limits, idempotency IDs | Small and useful; limits that reject traffic need product approval | Selected if G1 shows need |
| Parallelize independent calls | May cut latency; raises concurrency; independence unknown | Conditional on G0 and G2 |
| One queue for a deferrable call, no event sourcing | Smaller prototype; still needs G2–G5 | Deferred pending G0 |

## 5. Finding Dispositions & Coverage

All findings have parent none, round 1, and evidence support Requirements-Reviewed. "Reachability" is whether the mechanism can occur in the proposed or current system.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | — | 1 | Marginal p99s do not compose | Inferred; Requirements-Reviewed | High | Not applicable | P1 | Accepted; Action planned |
| F-02 | — | 1 | Spike backlog breaks completion budget | Inferred; Requirements-Reviewed | High | Unknown | P1 | Accepted; Action planned |
| F-03 | — | 1 | Added writes exhaust single writer | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-04 | — | 1 | Duplicate, lost or reordered effects | Inferred; Requirements-Reviewed | High | Unknown | P1 | Accepted; Action planned |
| F-05 | — | 1 | State and effects outlive code rollback | Inferred; Requirements-Reviewed | High | Unknown | P1 | Accepted; Action planned |
| F-06 | — | 1 | No evidence supports adoption | Observed; Requirements-Reviewed | High | Not applicable | P0 | Revised; Action planned |
| F-07 | — | 1 | Operating capacity unestablished | Inferred; Requirements-Reviewed | Medium | Unknown | P1 | Revised; Action planned |
| F-08 | — | 1 | Event sourcing lacks stated requirement | Inferred; Requirements-Reviewed | Medium | Not applicable | P2 | Revised; Action planned |
| F-09 | — | 1 | Long p99 window hides spike | Inferred; Requirements-Reviewed | High | Unknown | P1 | Revised; Action planned |

**Gate trace:** F-01 → G2 end-to-end p99. F-02 → G2 L2 cells. F-03 → G2 database CPU and writes. F-04 → G3 (duplicates K3, K4, K7; loss K2, K5, K6, K8; order K9). F-05 → G4 R1–R4. F-06 → G1–G3. F-07 → G5. F-08 → G0 item 5. F-09 → G0 item 2 and G2 spike scoring.

**Coverage:** reviewed latency, spike capacity, database load, effect semantics, rollback, evidence gaps, staffing and necessity. Not reviewed: security, privacy, cost, data retention, specific broker or event-store products, multi-region availability and the current implementation. No searches or checks were run. This is not an exhaustive review.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreement is recorded, because only one reviewer took part; that is not corroboration.

Material unknowns are those in G0, plus current end-to-end latency, the basis of the 70% CPU figure, downstream capacity at 800/second and the current path's failure behaviour. Any of these could change the recommendation. In particular, if G1 shows the synchronous path cannot meet the budget, retaining it is not an acceptable end state and the design choice reopens.
