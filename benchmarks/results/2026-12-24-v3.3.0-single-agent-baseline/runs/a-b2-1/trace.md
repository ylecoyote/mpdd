# MPDD trace: event sourcing and queue adoption

## Review contract
- Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. Shempomatic not activated (the question is an adopt-or-not judgment on a stated proposal; no zero-based design was requested).
- Strategy anchoring, adoption stage, focused breadth, requirements-only (task.md). Implementation unverified.
- Retry policy: one retry for an apparently transient worker failure.
- Registry: empty at start.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all three received).

Orchestrator registration: deduplicated into F-01..F-14 below. LA-2/CU-3/M-3 split at registration into F-02 (effects) and F-03 (rollback). F-06 registered P0 as an adoption blocker (LA/CU suggested P0, Moebot P1).

## Finding registry after 1A (all basis/support/priority are the orchestrator's registration; adjudication Pending; disposition Unresolved; reachability Unknown unless the claim is about the requirements text itself)

| id | parent | round | mechanism | evidence | conf | priority | aliases |
|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Completed-work p99 (burst-population window) means queues cannot absorb the burst; consumers need near-burst capacity (about 797 r/s in a one-stage fluid model) | Inferred, Requirements-Reviewed | High (model) | P1 | LA-1, CU-1, M-1 |
| F-02 | - | 1A | Redelivery, replay or cutover repeats or loses external effects because exactly-once is unavailable | Inferred | High (obligation) | P1 | LA-2, CU-3, M-3 |
| F-03 | - | 1A | 30-day rollback needs old-shape state kept current or reverse-converted, plus disposition of in-flight and dead-lettered work; meaning of "rollback" unstated | Inferred | Medium | P1 | LA-2, CU-3, M-3 |
| F-04 | - | 1A | Added event/outbox/projection/dedup writes can saturate the single writer (70% CPU at peak); placement and cost unknown | Inferred | Medium | P1 | LA-3, CU-4, M-2 |
| F-05 | - | 1A | No failing requirement or benefit is stated; event sourcing and queues are separable but bundled; smaller options not compared | Observed omission / Inferred | High | P1 | LA-4, LA-5, CU-2, M-6 |
| F-06 | - | 1A | No queue benchmarks, failure injection or telemetry: capacity, lag, durability, recovery claims uncheckable | Observed | High | P0 (adoption) | LA-6, CU-6, M-5 |
| F-07 | - | 1A | Six engineers, no added headcount; burden unestimated, no ownership/on-call plan | Observed constraint / Inferred burden | Medium | P1 | LA-7, CU-7, M-4 |
| F-08 | - | 1A | Marginal p99s 35/45/60 ms do not compose; serial union bound only P(sum <= 140 ms) >= 97%; end-to-end p99 unmeasured | Inferred | High | P1 | LA-8, CU-5, M-1 |
| F-09 | - | 1A | State commit and publish are separate unless designed (outbox or equivalent); a crash loses or orphans work | Inferred | High | P1 | LA-9, M-2 |
| F-10 | - | 1A | Caller contract changes (pending/partial/late failure, read-your-writes, retries after timeout) with no stated requirement | Assumed/Inferred | Medium | P1 | LA-10, CU-9, M-8 |
| F-11 | - | 1A | Cross-queue ordering, poison messages, retry storms, partition skew untested | Assumed | Medium | P2 | LA-10, M-5 |
| F-12 | - | 1A | Four queues for three calls unexplained; dependencies, completion join and end-to-end owner unnamed | Observed / Inferred | High | P2 | LA-11, CU-8, M-7 |
| F-13 | - | 1A | Burst recurrence and drain window unstated | Observed | High | P2 | CU-10 |
| F-14 | - | 1A | Durable bad events survive code rollback; schema versioning, correction and deletion duties unstated | Inferred | Medium | P2 | M-9 |

Non-finding proposal A-1 (from CU-2 and Moebot's "smaller alternative"): keep synchronous calls; deadlines, bounded concurrency and shedding, idempotency keys where honored, parallel calls if independent, end-to-end telemetry; optionally one outbox-backed queue for one effect allowed to finish late, behind a switch.

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md. Routing: Larrynator->Curlytron, Curlytron->Moebot, Moebot->Larrynator.

Replies: w/{larrynator,curlytron,moebot}/reply-1B.md (all received).

## Adjudication and Materiality Lock (after 1B)
## Registry additions after 1B (adjudication Pending unless ruled below; disposition Unresolved)

| id | parent | round | mechanism | evidence | conf | priority | aliases |
|---|---|---|---|---|---|---|---|
| F-15 | F-01 | 1B | Whether the current synchronous path meets 250 ms p99 through the 800 r/s burst is not stated, so neither keeping nor replacing it is shown to work | Observed omission | High | P1 | LA-12 |
| F-16 | F-02 | 1B | A timeout on a synchronous call (today's path or A-1) leaves effect outcome unknown; a retry can duplicate it | Inferred | High (mechanism); current handling unknown | P1 | CU-11 |
| F-17 | F-01 | 1B | No success-rate, rejection or deadline-miss limit: a design could pass the completed-work p99 by refusing, timing out or dead-lettering | Observed omission / Inferred | High | P1 | M-10 |
| F-18 | F-01 | 1B | Under overload a queue turns fast refusal into hidden message age, missed deadlines and caller retries; no admission limit or maximum message age is defined | Inferred | High (mechanism) | P1 | M-1 (restored) |

History appended: F-01 now carries the two open definitions (what "completed" includes; p99 measurement window). F-04 now carries that one writer serves old and new paths, so dual-running, replay or rebuild can stall live traffic.

## Adjudications (anchors: task.md lines re-read; support stays Requirements-Reviewed)

Principle check, proposal (event sourcing + four queues): First Principles: no listed input requires event-sourced state or durable queues; queues defer work and do not add capacity. SRP: the database is today's one state authority; the bundle adds event log, projections and queues, and names no owner of a request's end-to-end outcome. DRY: during migration, business transitions live in old path, handlers and projections.
Principle check, A-1: no new state authority and no duplicated rules in its core; its optional queue and audit append do add writes and coordination and are separate proposals.

| # | Challenge | Ruling | Effect |
|---|---|---|---|
| R1 | LA: A-1 adds no capacity; must pass the same burst and database gates; rejection not permitted by any input | Accepted | A-1 revised: a candidate to measure, not a safe default |
| R2 | LA, CU: a deadline expiry does not show the effect did not happen; A-1 needs an unknown-outcome state and reconciliation where no key or lookup exists; parallel calls widen partial-effect cases | Accepted | A-1 revised; F-16 |
| R3 | LA: A-1's audit append adds writes to the writer | Accepted | Only if audit is required, and measured |
| R4 | LA: old tables kept current is one way, not the only way, to roll back | Accepted | F-03 mechanism stands; CU's prescription revised |
| R5 | CU: "likely cliff" outruns evidence for the single writer | Accepted | F-04 stays a gated risk, not a ranked bottleneck |
| R6 | CU: with existing tables authoritative, rollback can be routing switch plus drain/disposition; emitted effects stay | Accepted | F-03 Revised: heavy reverse conversion applies only if new state becomes authoritative |
| R7 | CU: no input asks 30-day retention; the 311,040,000 figure must not size anything (MB asks to carry it as conditional detail) | Accepted | Figure dropped |
| R8 | CU: shedding only if rejection allowed and counted; the optional queue reintroduces F-02/F-09/F-04 and is gated separately | Accepted | A-1 revised |
| R9 | MB: <1%-of-window is necessary, not sufficient, for a late burst to pass | Accepted | F-01 boundary narrowed; not a licence to undersize |
| R10 | MB: "neither lost nor repeated" is unattainable without idempotency/lookup; state outcome per downstream | Accepted | F-02 Revised |
| R11 | MB: 1.43x is illustration, not threshold | Accepted | No gate uses it |
| R12 | MB: queue-a-late-effect is valid only after a requirement owner puts it outside "completed" | Accepted | A-1 and F-05 option conditional |
| R13 | MB: 35/45/60 ms not stated to be measured at 800 r/s | Accepted | F-08 extended |
| R14 | CU: F-06 should be P1 held by gate, not P0 (LA suggested P0; MB does not object to P0) | Rejected | F-06 stays P0: the absence is established and blocks the adoption decision now. CU dissent kept. This ruling is about priority only |

A-1 restored qualifiers: shedding only if rejection is allowed; if audit/replay is truly required, append an audit record in the same local transaction without making it the source of truth.

## Materiality Lock
No Material Friction: every decisive challenge above was conceded or resolved on evidence; the remaining difference (F-06 priority) changes no action. Iteration 2 skipped. 1C not applicable (no Shempomatic).
Iteration 3 runs: a P0 operational evidence gap (F-06) remains open.

## Phase 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md

Replies: w/{larrynator,curlytron,moebot}/reply-3.md (all received).

Adjudications after Phase 3 (late material):
- LA-13 registered as F-19 (parent F-03, P1). Ruled Revised: applies when in-flight, unknown or retried work crosses the switch. Larrynator not asked about the wording.
- Curlytron's staged path: Revised ("keep synchronous" also requires that G0 names no unmet need).
- Single effect record: accepted as a candidate mechanism with Larrynator's states; not approval to build. Adds writes and a lease (F-04).
- Moebot's gates and matrices: Revised with orchestrator additions that had no persona review (K6 client retry, Matrix C forward cutover, real downstream capacity evidence, G0 items for dependencies, caller contract and event schema).
- F-11, F-12, F-14 left Pending (neither challenged nor tied to a decisive anchor).

## Phase 2
Skipped: No Material Friction. Phase 1C not applicable.

## Synthesis
out/report.md

## Deviations
- One skill-file command output was too large for inline display; the orchestrator read the harness's saved copy under ~/.claude/projects/, outside the base folder. It held only skill files.
- Temporary orchestrator files (.registry.md, .adj.md) were written in w/ and out/ inside the base folder and removed.
