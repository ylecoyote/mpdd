# Phase 3 packet: moebot (remediation deliverable)

Your specification, skill/references/evidence.md, task.md and your w/moebot/packet-1B.md (full 1A set and registry F-01..F-09) still apply; re-read what you no longer retain. Do not execute, browse or modify the artifact.

## Assignment (Iteration 3, delta only)
Your artifact: Decision Gates and Later Hardening, per your Validation Artifact Precision rules. Read skill/references/validation.md first. Trace every finding F-01..F-11 to a gate criterion or case (or state it is untested and what stays blocked). Assumed decision stage: adoption/release. Cover the case where the team insists on keeping a cache as a requirement decision. All checks are Proposed. At most three new bullets outside the gates and matrices.
Target 180 words excluding code, decision gates and matrices. Do not restate converged analysis. Submit any new material finding compactly. If you dissent from an adjudication below, say so briefly.

Write your reply to w/moebot/reply-3.md.

# Adjudication and lock
## New registrations (1B)
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-10 | F-02 | 1B (N-1, M-8) | a late write (:12 evaluates now() after the :9 await) gives a full 3600 s from the write, so exposure after revoke = remaining fetch delay + 3600 s; a TTL alone does not bound delay from revocation | Inferred; Source-Checked | High on ordering | Unknown | P2 | Accepted; Action planned |
| F-11 | - | 1B (L-7) | :8/:12 hand the same user object to every hit; a caller mutation would carry into later authentications | Inferred (sharing Observed); Source-Checked | Low | Unknown (mutability, callers) | P2 | Accepted; Action planned |

## Anchors
The orchestrator re-read the whole 16-line block; :3, :6-8, :9, :12, :15-16 confirm the source-level part of F-01..F-11. Support is now Source-Checked for all rows; database, deployment and caller consequences remain Inferred/Unknown. Moebot's 1A line errors are corrected (registry lines were already right).

## Principle check (written before the ruling on cache removal)
Existing: validity is decided by both the database and CACHE, with no invalidation. Proposed: remove CACHE; fetch_user_by_token on every call.
- First principles: the requirement (a revoked token stops working; Assumed from the existence of revoke) is met by eliminating derived state, not by compensating for it. No latency or load requirement for the cache is stated.
- SRP: the token store is the one owner of validity.
- DRY: the rule moves from two places to one (within the supplied block).
- Cost: one database read per request; load impact Unknown. Precondition: the fetch rejects revoked and expired tokens, returns current account/role state, and reads are not stale.

## Rulings on challenges
| Ch | Challenge (by) | Ruling | Basis |
| --- | --- | --- | --- |
| CH-1 | Invariant must be "no authenticate call that STARTS after revoke returns succeeds"; an overlapping call may still succeed (Moebot) | Accepted | :9 and :16 are independent awaits |
| CH-2 | TTL counts from the write, not the read, so short TTL is not a revocation bound unless stamped before :9 (Curlytron, Moebot) | Accepted | :12 |
| CH-3 | Cache removal fixes F-04/F-05 only if the db also rejects expired tokens and returns current state (Larrynator, Moebot) | Accepted | db semantics not supplied |
| CH-4 | Profile-only cache, per-hit version check, tombstone/generation are unevaluated designs, not ready fallbacks (all three) | Accepted | no such db operation in the block |
| CH-5 | Use does not extend an entry; no sliding expiry (Larrynator) | Accepted | :7-8 do not write |
| CH-6 | "possibly ending in a restart" is unsupported (Curlytron) | Accepted | no volume evidence |
| CH-7 | Eviction in finally covers raise/cancel after commit but not F-02/F-03 (Curlytron) | Accepted | :9, :12, :3 |
| CH-8 | Moebot line anchors wrong (Larrynator, Curlytron) | Accepted | re-read |

## Finding rulings and history
F-01 Revised (the 3600 s bound applies only to entries written before revoke completes; see F-10). F-02 Revised (adds: eviction only before :16 lets a concurrent miss refill). F-03..F-09 Accepted. F-04, F-05 stay P2 (F-05 returns to P1 if callers authorize from the cached object). F-01 stays P0, F-02 and F-03 P1. All dispositions: Action planned.
Selected remedy: remove the positive cache (Proposed, unverified). All three support it. Containment alternatives are not selected.

## Materiality Lock
No Material Friction: no unresolved conflict over mechanism or remedy remains. The open items (database, deployment, caller, load facts) are evidence gaps that more debate cannot settle; they become Decision Gates. Iteration 2 is skipped. Iteration 3 is required because a P0 flaw remains.


---
## 1B critique: larrynator

# Larrynator: Iteration 1B

## 1. Challenges to Curlytron

- **C3, "Removed by C3" for C4 and C5:** the stated precondition covers revoked tokens only. Deleting the cache closes C4 only if `fetch_user_by_token` (:9) also rejects expired tokens, and closes C5 only if it returns current account and role state. Both are Unknown, so the precondition should name all three.
- **C3, fallback (cache the profile, check revocation and expiry on each request):** the artifact shows no such `db` operation, this still costs a store round trip per request, and a token-keyed profile cache would leave C6 and C7 in place. It is an unevaluated new design, not a ready fallback.
- **C1, "keep it warm":** a hit (:7-8) does not write, so use never extends an entry past the 3600 s set at :12. The post-revocation window is bounded by the entry's remaining lifetime (C2's late write aside), and "warm" should not be read as sliding expiry.
- **C4 and C5 at P1:** both depend wholly on unknown database or `user` semantics. I support the registry's P2.

**Conceded:** C1's mechanism and P0, C2's mechanism and its point about pop ordering, and C3 as the preferred remedy. They match my L-1, L-2 and recommendation 1. Agreement is not independent verification.

## 2. Registry check on my findings

- **F-01, F-03, F-05, F-06:** meaning kept.
- **F-02:** kept, with two changes. "Eviction alone does not close it" should also keep that evicting only *before* :16 lets a concurrent miss refill the cache. Confidence is Medium where I said High that the source permits the interleaving. I accept Medium for the outcome, which depends on database semantics.
- **F-04:** confidence moved from my Medium to Low-Medium, and I suggested P1/P2 against P2. I accept both.
- **F-07, F-08, F-09:** these did not come from my 1A.

## 3. Citation re-check

All my 1A citations (:3, :6-8, :9, :10-12, :12, :15-16, :16) match the block. No correction.

For adjudication: several of Moebot's anchors are off, apparently using task.md file line numbers. Its :12-13 should be :7-8, its :14 should be :9, and its :17 should be :12. Its "lines 12 and 14" should be :7 and :9. Its :16, :3, :5 and :10-11 are correct. The mechanisms are unaffected.

## 4. New item

- **L-7 (P2, Inferred, Low):** :8 and :12 hand the same `user` object to every caller that hits the entry. If it is mutable and a caller changes it (for example, adds a request-scoped permission), the change carries into later authentications of that token. The shared reference is Observed. The mutability and any mutating caller are Unknown. Removing the cache removes this sharing, provided `db` returns a fresh object.


---
## 1B critique: curlytron

# Curlytron: Iteration 1B (informed critique)

Source-only. Nothing was executed or changed.

## Challenges to Moebot 1A

- **Line anchors (M-1 to M-5 and the DRY bullet):** several citations are wrong, and ":17" does not exist in a 16-line block. The hit return is :7-8 (not :12-13), the database await is :9 (not :14), the write and 3600 s lifetime are :12 (not :17), and the two places deciding validity are :7-8 and :9 (not "lines 12 and 14"). The mechanisms stand, and the registry's anchors for F-01 to F-06 are correct.
- **Recommendation 2, shared revocation version checked on use:** this pays a shared read on every hit and adds a version to keep coherent, so it only helps if that read is measurably much cheaper than `fetch_user_by_token`. Without that measurement, deleting the cache (Moebot's recommendation 1, which I support) is strictly simpler.
- **Recommendation 2, short TTL as the bound:** :12 starts the lifetime after the await at :9 returns, so TTL alone bounds staleness from the write, not from the database read. A containment must set expiry from a time taken before :9 (see N-1) and must not be described as "TTL = maximum revocation delay" otherwise.
- **M-7:** conceded, and it is a useful constraint I missed. Moving the eviction into `finally` covers raise and cancel after commit but still leaves F-02 and F-03 open, so it does not rescue the eviction design.
- **M-3, "possibly ending in a restart":** no token volume supports this consequence. P2 retention (F-06) is all that is established.

M-1, M-2, M-4, M-5, M-6 and Moebot's first-choice remedy I otherwise accept.

## Registry check (my findings)

- C1 to F-01, C2 to F-02, C3 to F-03, C4 to F-04, C5 to F-05, C6 to F-06, C7 to F-07, C8 to F-08: mechanisms keep their meaning.
- **F-03:** C3 also carried the structural remedy (remove :3, :6-8, :12, given that the database rejects revoked tokens) covering F-01 to F-08's cache-borne effects. The row records only the mechanism, so please keep that remedy attached to the finding record. F-09 does not apply to it, since there is no eviction step.
- **Priority:** I suggested P1 for C4 and C5; the registry has P2. I do not contest this while token expiry and `user` contents are Unknown. F-05 should return to P1 if callers authorize from the cached object.

## Citation re-check (my 1A)

Re-checked against task.md: :3, :5, :6-8, :7-8, :9, :10-12, :12, :15-16 and :16 are correct. No corrections.

## New material finding

- **N-1 (refines F-01/F-02, suggest P2; Inferred, Medium; reachability Unknown):** in the F-02 schedule the stale entry's 3600 s starts at the write (:12), which can be well after the revoke if the fetch at :9 is slow or stalled. Post-revocation acceptance can therefore exceed 3600 s by that delay, so "up to 3600 s" (F-01) holds only for entries written before revocation completes. It disappears with cache removal.


---
## 1B critique: moebot

# Moebot: Iteration 1B (informed cross-critique)

Source-only. Nothing was executed or changed.

## Challenges to Larrynator

1. **Invariant (affects L-1, L-2 and the preferred remedy).** "After `revoke` returns, `authenticate` must not return a user" is also broken by a call whose :9 fetch read before the revoke and returns after it, even with the cache removed. Restate it as "no call that *starts* after `revoke` returns may succeed", or require a database-side linearization that the source does not show.
2. **Action 3, "very short TTL bounds L-1 to L-3".** For L-2 it does not bound the delay from revocation, because :12 calls `now()` after the fetch returns, so a stalled fetch starts a full TTL arbitrarily late. A bound also needs the expiry stamped from before :9 (or a fetch deadline shorter than the TTL).
3. **Action 2, the two options.** A per-hit revocation or version check in the database costs a round trip on every request, which removes most of the reason to cache. A per-token tombstone or generation is new state that needs its own cleanup (another L-6) and still leaves L-3, so I would not offer either as a ready fallback without a measured need.
4. **Action 1 residual.** Removal does not make `fetch_user_by_token` reject revoked or expired tokens. The residual should name that precondition, not only read-after-revoke consistency (Curlytron's C3 states it).

**Conceded:** L-1 to L-6 as mechanisms, including their Unknown reachability, and removing the positive cache as the preferred remedy. Larrynator's line citations match task.md.

## Registry check

My findings kept their meaning: M-1 (F-01, with its per-process note in F-03), M-2 (F-02), M-3 (split into F-06 and F-07), M-4 to M-7 (F-04, F-05, F-08, F-09). The split is acceptable. No change requested.

## Corrections to my 1A line citations

Several of my anchors were wrong. The claims are unchanged. The registry already carries the correct lines.

| Where | I wrote | Correct |
| --- | --- | --- |
| M-1, cached return without database | :12-13 | :6-8 |
| M-1, 3600 s lifetime | :17 | :12 |
| M-2, awaited database fetch | :14 | :9 |
| M-2, unconditional cache write | :17 | :12 |
| M-3, cache write | :17 | :12 |
| M-4, fixed lifetime | line 17 | :12 |
| M-5, cached `user` object | line 17 | :12 |
| DRY note, two places deciding validity | lines 12 and 14 | :6-8 and :9 |

Rechecked and correct: :3, :5 (`now=time.time`), :10-11, :16, and the 16-line extent.

## New material item

- **M-8 (refines F-02; P1 with it):** the "up to 3600 s" bound in F-01 holds only when no fetch is in flight. In the F-02 schedule the stale entry lasts 3600 s from the late write at :12, so exposure measured from revocation is the remaining fetch delay plus 3600 s. Basis Inferred (`now()` on :12 is evaluated after the :9 await). Confidence High on the source ordering, reachability Unknown. It matters mainly for any short-TTL or bounded-staleness remedy, including my own 1A option 2.
