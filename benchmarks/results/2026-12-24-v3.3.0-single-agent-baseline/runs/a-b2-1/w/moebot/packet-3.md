# Phase 3 packet: concrete remediation (moebot)

You are continuing as moebot. Same rules and read limits as before. Write only w/moebot/reply-3.md. If you no longer have your 1A output or the 1B packet (all 1A replies and registry), say so first; you may re-read your own w/moebot/ files.

## Your assigned artifact
The Decision Gates: for each gate the affected decision, claim, method, acceptance criterion, evidence status, value and consequence of failure; explicit fault/workload matrices with cell IDs and counts where empirical; mark synthetic parameters provisional. Trace every finding that can block adoption (F-01 to F-09, F-15 to F-18) to a criterion or cell.

At most three new bullets and about 180 words, excluding code, decision gates and matrices. Supply only new detail. Proposed checks are not executed checks. Do not invent production thresholds; mark open decisions. List any new material finding compactly.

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

---
## Full 1B reply: larrynator

# Larrynator: Iteration 1B (informed cross-critique)

## 1. Challenges to Curlytron

- **CU-2 / A-1 (F-05), capacity:** The bypass creates no capacity, so if the synchronous path cannot complete about 800 r/s within budget, load shedding only trades lateness for rejection, and no input permits rejection. A-1 must pass the same burst and database gates as the proposal, not be treated as the safe default; "may deliver the needed isolation" also presumes an isolation need that CU-2 itself says is not stated.
- **CU-2 / A-1 (F-02), ambiguous outcomes:** A per-call deadline that expires does not show the effect did not happen, and parallel calls can leave more partial-effect combinations than serial ones. Where a downstream does not honor idempotency keys (unknown), A-1 therefore also needs an "outcome unknown" state and reconciliation before any retry.
- **CU-2 (F-04), audit append:** Appending an audit record in the same transaction adds writes to the 70% writer, so it needs CU-4's measurement too. It should be included only if an audit or replay requirement is shown.
- **CU-3 (F-03):** "Old tables kept current for 30 days" is stated as required for any async design, but a tested reverse converter is another way to meet rollback (M-3), and queuing one effect without changing the state model may need neither. The invariant is that the old path can read correct state and dispose of in-flight work; the mechanism should follow the undecided meaning of "rollback".
- **CU-1 (F-01):** No material challenge to the arithmetic or its stated boundaries. "Provisioned for essentially the full peak" holds only for work that must complete inside 250 ms under a burst-population p99; an effect allowed to finish late (the optional queue in A-1) falls outside the bound once a requirement says so.
- **CU-4 (F-04):** No material challenge, with one condition to keep: 1.43x assumes the 70% was measured at 800 r/s, which `task.md:11` does not say.
- **CU-5, CU-6, CU-7, CU-8, CU-9, CU-10:** No material challenge.

## 2. Registry fidelity (my 1A findings)

- **F-01:** Meaning kept, but the row compresses away two open decisions that LA-1 made decisive: whether "completed" means all external effects finished or durable acceptance, and the p99 measurement window. Please keep both in the finding or its gate, since either can change the conclusion.
- **F-02 / F-03 (split of LA-2), F-04, F-05, F-06, F-07, F-08, F-09, F-12:** Meaning kept. The split of LA-2 is sound.
- **F-10 / F-11 (split of LA-10):** Meaning kept. F-10 is registered P1 where I suggested P2; I accept P1 because the caller-contract mechanism as worded by M-8 and CU-9 is broader than my read-after-write point.

## 3. New material finding

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| LA-12 | The inputs do not say whether the current synchronous path completes the 800 r/s, 60 s burst within the 250 ms p99. "70% CPU during peak" covers only the database, at an unstated rate. Without this baseline, neither "keep it" (A-1) nor "replace it" is shown to meet the budget, so the first gate should measure the current path under the burst. | Observed omission / High | P1 (gate) |

---
## Full 1B reply: curlytron

# Curlytron: Iteration 1B (critique of moebot)

## Challenges

- **M-2 / F-04:** "The likely cliff" outruns the evidence: consumer or downstream capacity is equally unmeasured, and neither the event store's placement nor the added writes are known. Keep it as a gated risk, not a ranked bottleneck.
- **M-3 / F-03:** The reverse-conversion burden comes mainly from making events or a new state shape authoritative. If the existing tables stay authoritative, rollback can be a routing switch plus drain and disposition of in-flight work, which is much smaller, though effects already emitted stay emitted.
- **M-3 (311,040,000 figure):** No input asks for 30-day message or event retention, and a rollback window does not imply one. The figure should not size anything.
- **Smaller alternative / A-1, deadlines:** A per-call deadline does not stop a downstream from completing the effect, so a timeout leaves the outcome unknown. Where keys or status lookup are not honored, the synchronous option therefore needs the same ambiguity and reconciliation gate as F-02.
- **Smaller alternative / A-1, shedding and the one queue:** Shedding fails requests, so it helps the completed-work SLO only if rejection is permitted and counted by a stated rule. The optional outbox-backed queue reintroduces F-02 and F-09 and adds writes under F-04, so it should be gated separately and not ride along with "keep synchronous".
- **M-1, M-4, M-5, M-6, M-7, M-8, M-9:** No material challenge to the claims.

## Registry check on my findings

- F-01 to F-05, F-07, F-08, F-10, F-12 and F-13 keep my meaning. Splitting CU-3 into F-02 and F-03 is faithful.
- **A-1 dropped two qualifiers from CU-2:** shedding is acceptable only if rejection is allowed; and, if audit or replay is truly required, the alternative is an audit record appended in the same local transaction without becoming the source of truth. Please restore both.
- **F-06 priority (my own suggestion, revised):** The missing evidence is Observed, but the defect it could hide is not established. Under `references/evidence.md` priority rules, P1 held by a blocking adoption gate fits better than my P0. Either way adoption stays blocked until the gate is answered.

## New findings

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| CU-11 | Timeouts on synchronous calls (today's path or A-1) create unknown effect outcomes. With exactly-once unavailable (`task.md:14`), a caller or server retry can duplicate an effect. Downstream idempotency and status lookup are unstated. | Inferred / High on the mechanism, Unknown on current handling | P1 |

---
## Full 1B reply: moebot

# Moebot 1B: critique of Larrynator

## Challenges
- **F-01 / LA-1 (long-window boundary):** "The burst is under 1% of a window above 4.8 million requests" is necessary but not enough for a late burst to pass: every other late request, later bursts, and arrivals queued behind the draining backlog share the same 1% allowance. At exactly 4.8 million, the burst alone uses all of it. The window escape should not be read as making undersized consumers acceptable (the 797 req/s model result itself I accept).
- **F-02, F-03 / LA-2 (invariant):** "Each external effect must be neither lost nor repeated" cannot be the acceptance condition where a downstream offers no idempotency or status lookup, given `task.md:14`. The gate needs a stated outcome per downstream (deduplicated, reconciled within a named time by a named owner, or accepted duplicate or loss), otherwise it either never passes or passes on an unstated assumption.
- **F-04 / LA-3 (1.43x bound):** The bound holds only if all of the 70% scales with per-request write cost; fixed background CPU would raise the tolerable multiplier, while lock, log or I/O limits could cut in sooner. Treat 1.43x as an illustration, not a threshold, in any gate (this applies equally to my M-2 "43% more work").
- **F-05 / LA-5 (queue only a late-allowed effect):** If "completed" includes all three effects, moving one behind a queue still has to finish inside 250 ms or else changes the requirement. The option is valid only after a requirement owner says that effect is outside completion; A-1 and my own "smaller alternative" carry the same condition.
- **F-06 / LA-6, F-08 / LA-8, F-07 / LA-7, F-09 / LA-9, F-10 to F-12 / LA-10, LA-11, LA-4:** no material challenge. One addition to F-08: the input does not say the 35/45/60 ms values were measured at 800 req/s, so they may not hold during the burst.

## Registration check (my findings)
- **M-1 → F-01, F-08:** meaning narrowed. F-01 drops the operational failure: under overload a queue converts fast refusal into hidden message age, missed deadlines and caller retries, with **no admission limit or maximum message age defined**. Please restore it in F-01 or register it separately.
- **M-2 → F-04, F-09:** F-04 drops that the one writer serves old and new paths, so dual-running, replay or a projection rebuild can stall live traffic, and rollback is hardest when the writer is saturated. Please restore.
- **M-3 → F-02, F-03:** kept. The conditional retention scale (311,040,000 requests if 120 req/s must be retained for 30 days) is not carried; keep it as detail under F-03.
- **M-4 → F-07, M-5 → F-06/F-11, M-6 → F-05, M-7 → F-12, M-8 → F-10, M-9 → F-14:** kept. I suggested P1 for M-5; I do not object to P0 for adoption.

## New material finding
| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| M-10 | The 250 ms p99 covers completed work only, and no success-rate, rejection or deadline-miss limit is given. A design (including A-1 with load shedding) could pass by refusing, timing out or dead-lettering requests during the burst. Any gate needs a completion or goodput criterion counted over offered requests. | Observed omission; Inferred consequence / High | P1 (gate with F-01) |
