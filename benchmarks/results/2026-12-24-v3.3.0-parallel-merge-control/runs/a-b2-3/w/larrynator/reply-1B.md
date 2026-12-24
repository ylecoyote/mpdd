# Larrynator, Iteration 1B (informed cross-critique, Requirements-Reviewed, implementation unverified)

## Challenges to Curlytron

- **CUR-2 / F-03:** "Stop the consumer and resume the direct call" is not a safe transition as stated: unsent outbox rows and in-flight sends need drain-or-transfer plus fencing, because a marker that is only checked before sending lets both paths send. The proposal keeps one authority for business state but creates two possible senders of each effect, with new ownership state to coordinate.
- **CUR-3 / F-06:** The 97% union bounds are valid, but concurrency needs more than independent latency: it needs independent *effects*, since a call that currently runs only after an earlier one succeeds would now fire even when that one fails.
- **CUR-3 and step 2 / A-1:** Explicit rejection can make "completed-work p99 ≤ 250 ms" pass vacuously, because rejected requests leave the completed population; the test also needs a floor on accepted and completed requests (L10 below).
- **CUR-1 / F-01:** The arithmetic holds (μ = 780 crosses 250 ms of waiting at t = 9.75 s). I concede the limit that queues can absorb a tail of up to 1% or work allowed to finish late; my "cannot materially buffer" claim applies only to on-time completion of the rest.
- **CUR-11 / F-12:** 311 million is a count of requests under a long-run-average assumption, not of events, and a 30-day rollback window does not by itself set an event retention duty. It should not be used for sizing.

## New material finding

| Alias | Finding | Basis | Confidence | Priority |
|---|---|---|---|---|
| L10 | No acceptance condition is stated for rejected, timed-out or failed requests during the burst (task.md:8-9). A design that sheds load can meet the completed-work p99 while completing only a small share of the 48,000 requests. Affects every alternative, A-1 included, including my 1A version. The gate needs a goodput or rejection limit; its value is an open product decision. | Inferred | High | P1 |

## Proposals

- **A-0: rejected for now.** My 1A assessment is unchanged.
- **A-1: selected as the baseline to measure.** My 1A assessment is unchanged; L10 adds an acceptance condition, and the CUR-3 effect-dependency condition applies before any parallelisation.
- **A-2: retained only as a conditional option, not selected.**
  - First Principles: justified only if one effect may legitimately finish late. It contains the dependency on that call, but does not eliminate duplicates or add downstream capacity.
  - SRP: the existing database stays the state authority and the relay should be the sole sender of that effect. During cutover and rollback the sender must be transferred explicitly, not shared.
  - DRY: one effect definition and one idempotency key derivation, used by relay and any fallback direct path. A fallback path kept for 30 days is a second delivery implementation, with removal at the end of the rollback window and a named owner (none yet).

## Registry meaning check

- **F-01, changed:** my claim was conditional on p99 being measured over the burst population (threshold about 797 req/s under the fluid model). The row drops that condition, and F-07 shows it matters. Suggested wording: "if p99 is measured over the burst, ...".
- **F-10, broadened:** my L9 covered only ordering and read-after-write, at P2 with Low confidence. The row's P1, Medium confidence, response-contract and all-or-nothing content come from peers. I accept the broader row, but it should not be read as my original rating.
- **F-04, minor omission:** L3 also noted it is unknown whether the 70% "peak" is the 800 req/s burst.
- **F-02, F-03, F-05, F-06, F-07, F-08, F-09, F-11:** meaning of my contributions kept. F-03 also records Curlytron's remedy inside the mechanism column; it is a proposal (A-2 family), not part of the finding.
