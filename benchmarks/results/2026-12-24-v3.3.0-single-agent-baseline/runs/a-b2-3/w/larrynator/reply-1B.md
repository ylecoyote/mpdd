# Larrynator: Phase 1B critique of Curlytron

Strategy mode, requirements only. Nothing was executed. Proposals are Proposed.

## Challenges

**C-L1 (CU-1, priority).** Concede the arithmetic (48,000 / 60.25 ≈ 796.7 req/s, task.md:8-9), but reject the suggested P0: with the p99 window unstated (task.md:9), one burst can sit inside the permitted 1% of at least 4.8 million completions, so P1 is right.

**C-L2 (CU-1, scope).** "Sized for nearly the full peak with or without queues" holds only for stages that must finish inside completed work. Moving a call outside that boundary changes the SLO contract, so it needs the requirement owner's decision and cannot be chosen just to make the numbers pass.

**C-L3 (CU-3, "removes failure classes").** One store removes the database-to-broker dual write (task.md:3), but not `external call succeeds -> worker crashes before recording -> retry` (task.md:14). Effect safety still depends on unconfirmed downstream idempotency support, and four queue operations becoming one outbox table does not remove per-effect retry, lag and dead-row states.

**C-L4 (CU-3, writer load).** Assumed implementation of insert, claim and outcome update gives about three row writes per deferred effect, or about 2,400k row writes/s at the burst for k deferred effects, excluding retries and polling, on a writer already at 70% CPU (task.md:11). Batching could lower the cost, so this is a load-test requirement and not a proof of saturation.

**C-L5 (CU-3, shedding).** "Reject or shed explicitly" can make a completed-work p99 pass by not completing work, and task.md states no rejection or availability budget (task.md:9). Shedding needs that budget, with rejected requests reported beside p99.

**C-L6 (CU-3, reconciliation).** "Bounded retry, then human reconciliation" has no volume bound: if a dependency stays down past the retry limit during a burst, up to 48,000 rows per affected effect can reach six engineers (task.md:8, :12). It needs a redrive operation and a retry horizon tied to outage duration.

**C-L7 (CU-3, rollback).** Draining pending rows under the same keys is safe only if the synchronous path derives the same key from the same business operation, including caller retries that arrive after the flag flips. Otherwise `pending row + synchronous retry -> two effects` (task.md:13-14).

**C-L8 (CU-5, gate).** A burst with one slow or failed dependency does not exercise the two decisive transitions: a crash between effect and record, and rollback with work pending (task.md:13-14). The gate should include both.

**Concessions.** CU-2, CU-4, CU-6, CU-7 and CU-8 stand. CU-8 also limits my own 43% headroom figure: it applies only if this path drives all of the 70% CPU, which is not established.

## Remediation Principle Check (once per proposal)

- **P-A (event sourcing plus four queues): reject on this evidence.** First Principles: no stated invariant needs event history or four queues, and queues do not remove the burst's service requirement. SRP: operation status and truth become split across events, queues and the old state for rollback. DRY: event and legacy representations both encode business state for 30 days. This rejects adoption now, not the design for all future requirements.
- **P-B (concurrent calls plus conditional outbox): accept as a conditional candidate, not as selected.** First Principles: concurrency is justified only by call independence plus a measured latency miss, and the outbox only by a call permitted to finish late; neither is established. SRP: state tables own truth and the outbox owns delivery, which is clear. DRY: the idempotency-key derivation must be one rule shared by both paths (C-L7).
- **P-C (tracing, deadlines, keys, admission control, parallelism, at most one durable queue): prefer P-B's outbox wording for the late branch.** First Principles: instrumentation and keys address real unknowns, while admission control and parallelism wait on measurements. SRP: the state owner stays authoritative. DRY: an outbox *plus* a separate durable queue records delivery intent twice; add the broker only if a measured limit shows the outbox cannot serve.
- **P-D (keep synchronous, define and measure): recommended first step.** It adds no state or coordination. It is a measurement and decision step, so it does not by itself fix effect ambiguity (F-04).

## Registry check on my findings

- **F-01:** meaning kept, with one precision: about 797 req/s is a *necessary* lower bound (zero service time, empty initial backlog), not a sufficient capacity, and it applies to stages inside completed work. The row also dropped the reversal condition (about 4.8 million completions per burst, about 11 h at 120 req/s); keep it in the detail.
- **F-02:** kept (merges L-2 need and L-6 bundling; the queue-count point moved to F-10).
- **F-03:** kept; "slow every path including rollback and replay" is an addition from M-2, which I accept as Inferred.
- **F-04:** "repeats external effects" should read "can repeat".
- **F-05 to F-10:** meaning kept.

## New findings

- **L-8 (suggested P1; Observed absence, task.md:5-15):** no rejection, error or availability budget accompanies the completed-work p99. Any design can trade latency for rejected or deferred work without violating a stated requirement.
- **L-9 (suggested P1; Inferred, Assumed multi-effect operation; task.md:3, :14):** partial completion is undefined: one of the three calls can succeed while another fails or times out, in synchronous, concurrent and queued designs alike. Each effect needs a retry, compensate or reconcile rule and an owner of overall operation status.
