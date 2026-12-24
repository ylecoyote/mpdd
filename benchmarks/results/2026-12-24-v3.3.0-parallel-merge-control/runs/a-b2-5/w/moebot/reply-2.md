# Moebot: Iteration 2 (locked issues, critiquing Curlytron)

Requirements-only. Nothing executed.

## Issue A: effect status, rollback, writer cost

- **Do not put the record on every effect by default.** Sort the three effects first. If a downstream deduplicates on a stable key, pass a key derived from a caller-stable request ID, which needs no attempt-state machine. If it only answers status queries, keep a committed intent and query before retrying. If it does neither, the record only produces a manual list and never makes a retry safe, so do not auto-retry. Making both paths depend on a new pre-effect commit also means a slow or saturated writer now stops effects on the path being kept as the rollback target.
- **Rollback must be rehearsed against the changed path.** Ship any key or record support to the synchronous path first, behind an off switch, and measure it at peak before any queue exists. The drill passes only if every independently listed in-flight request ID ends as completed, not performed and safely resubmitted, or "unknown" with an owner; matching counts are not enough.
- **Principle note (revises proposal (b)).** First Principles: the record is justified only for effects whose outcome must be recovered and cannot be re-asked safely. SRP: the downstream remains the authority on whether an effect happened; the record holds only our intent and last knowledge. This narrows the adjudication wording "replaces several authorities with one". DRY: downstream deduplication plus our key is justified redundancy.

## Issue B: burst and overload, including the synchronous path

- **Deferral moves load; it does not remove it.** Curlytron's shrunken population helps only if deferred work needs no near-term writer or downstream capacity during the burst. The handoff is itself a durable write, and draining competes with in-budget traffic unless it is rate-capped below measured spare capacity, with a stated maximum age. Skipping work or rejecting requests each needs a named requirement.
- **Shed only before the first effect.** Rejection or timeout midway through three calls creates the partial completion of F-19, and a caller retry without a stable key repeats effects. The overload test on an isolated replica therefore needs, per case: offered, accepted, rejected, completed, unknown and retried request IDs, with p99 over a predeclared window. Open decisions: that window, the allowed rejection fraction (including none), and which calls define "completed". Without them the gate has no pass criterion.

## New finding

- **M-12 (Assumed; suggest P1; condition on relying on downstream deduplication):** A downstream may keep idempotency keys for less time than a delayed redelivery, dead-letter redrive or replay during the 30-day window can take. A late retry then repeats the effect even though a key was sent. No retention period is supplied. Gate: each downstream's documented retention exceeds the maximum permitted retry age, or older items go to reconciliation and are never resent automatically.

## Dissent

No other dissent from the adjudications or registry wording.
