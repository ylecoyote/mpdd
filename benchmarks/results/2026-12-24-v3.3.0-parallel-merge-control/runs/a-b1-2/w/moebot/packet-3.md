# Packet 3 (Iteration 3) for Moebot: delta-only remediation and validation

Continue as Moebot. Same access limits (skill/, task.md, w/moebot/ only; no execution; write only your reply). Iteration 2 was skipped: No Material Friction.

## Your assigned artifact
new regression, chaos, rollout checks and requirement decisions for the validation plan, each with the Decision Gate fields in your specification and in skill/references/validation.md (read its common gate contract, empirical-matrix and, only where relevant, capacity sections). Cover F-01, F-02, F-09, F-14, F-15 and state gates or non-coverage for F-03, F-04, F-05.
At most three new bullets, about 180 words excluding code, decision gates and matrices. Do not restate converged analysis. Label everything Proposed. Submit any new material finding as a compact entry.

Write to w/moebot/reply-3.md.

## Current registry
| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 (L-1, C-1, M-1) | - | 1A | revoke() writes only the DB (:15-16); cached hit (:6-8) keeps authenticating up to 3600 s from the cache write | Observed / Source-Checked | High | path direct in one process; deployment unknown | P0 | Accepted / Action planned |
| F-02 (L-2, C-2, M-2) | - | 1A | lookup suspended at :9 resumes after revoke and writes the pre-revocation user at :12, even if eviction is added | Inferred / Source-Checked | High permitted; occurrence unknown | needs concurrency and pre-revoke read delivered late | P1 | Accepted / Action planned |
| F-03 (L-3, C-5, M-3) | - | 1A | process-local CACHE (:3) is not reached by revocation in another process or outside revoke() | Inferred / Source-Checked | High mechanism | Unknown | P1 | Accepted / Action planned |
| F-04 (L-4, M-4, part C-6) | - | 1A | fixed 3600 s TTL (:12) ignores a shorter token expiry | Inferred / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-05 (L-5, M-5, part C-6) | - | 1A | cached user snapshot (:8, :12) hides account disable or role reduction | Inferred / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-06 (L-6, M-6, part C-8) | - | 1A | entries never evicted or bounded; None result (:10-11) leaves stale entry; memory grows with valid tokens seen | Observed / Source-Checked | High | reachable; impact unknown | P2 | Accepted / Action planned |
| F-07 (L-7, M-8, part C-8) | - | 1A | raw bearer tokens retained as dict keys (:12) | retention Observed, exposure Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-08 (L-8, M-9, part C-9) | - | 1A | wall-clock expiry; backward clock step extends acceptance (:5, :7, :12) | Inferred / Source-Checked | Medium-High | Unknown | P2 | Accepted / Action planned |
| F-09 (C-4) | - | 1A | whether fetch_user_by_token rejects revoked/expired tokens is unshown; if not, removing the cache does not fix revocation | Assumed / Source-Checked | Low that defective | Unknown | P1 | Accepted / Unresolved (gate) |
| F-10 (C-7) | - | 1A | cache keyed by token only, not by db; cross-db (tenant) acceptance if one process serves several | Inferred / Source-Checked | Medium mechanism | Unknown | P2 | Accepted / Action planned |
| F-11 (M-10) | - | 1A | same mutable user object returned to all callers; one request's mutation visible to later ones | Inferred / Source-Checked | Low-Medium | Unknown | P2 | Accepted / Action planned |
| F-12 (part C-9) | - | 1A | expiry stamped after the lookup returns, so staleness is measured from later than the DB read | Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-13 (M-7) | - | 1A | no negative caching or throttling in this code; every unknown token costs a DB call (:9) | Inferred / Source-Checked | Medium | Unknown (upstream limits unknown) | P2 | Accepted / Deferred |
| F-14 (L-X3, M-X3) | F-09 (related, separate) | 1B | a lookup started after revoke returns may still see pre-revocation state (replica, DB-layer or gateway cache) | Assumed / Source-Checked (snippet shows no guarantee) | Low that defective | Unknown | P1 | Accepted / Unresolved (gate) |
| F-15 (M-11) | - | 1B | R-1 moves all authentication onto fetch_user_by_token; capacity, latency, outage behavior unknown (risk about the proposal) | Inferred / Source-Checked | High load shifts; impact Unknown | Unknown | P2 | Accepted / Unresolved (gate) |

History (1B):
- F-02: appended from L-2: a patch evicting only after `await db.revoke_token(token)` leaves the entry live if that call commits and then raises or is cancelled. L-X2: the race needs a lookup begun while T was absent or expired (a live hit returns at :6-8 without suspending).
- F-03: per M, the process-local dict (:3) is Observed; multi-process deployment and outside revocation paths remain Inferred/Assumed. Curlytron accepted "occurrence unknown" for F-02.
- F-10: stays conditional; keying by the db object is not a safe implied fix (L-X5).
- F-13: upstream question only; no negative cache (C-X1).

Remediation proposals (not findings): R-1 remove the positive cache (L, C-3, M; preferred by all three, Proposed). R-2 if a cache is required: owner-defined max revocation delay, then a short TTL as stated bound or an authoritative version check per hit (Proposed).

## Adjudications and lock
# Adjudication and Materiality Lock (after 1B)

Anchors re-read by orchestrator against task.md: :3, :5, :6-8, :9, :10-11, :12, :13, :15-16. All decisive anchors confirmed.

Principle assessment (R-1 vs R-2), recorded before the rulings it supports:
- First Principles: the requirement is that a revoked token stops authenticating. No supplied requirement needs a cache. R-1 eliminates the cache-induced failure class; R-2 TTL only tolerates it, a version check eliminates it only with same-authority consistent reads.
- SRP: the DB (revocation writer) owns token validity. R-2 splits that ownership.
- DRY: CACHE is a second unsynchronized copy of validity knowledge; R-1 removes it. No trust-boundary redundancy is lost.

Challenges:
- L-X1 (F-02): Accepted in part. "Evict before is worse" holds only relative to evict-after, not relative to current code. F-02 claim unchanged.
- L-X2 (F-02): Accepted. Narrows reachability of Curlytron's window-widening remark; registered mechanism stands.
- L-X3 / M-X3 (F-01, F-09, R-1): Accepted. R-1 closes only the cache path; post-revoke visibility is a release gate. Registered F-14.
- L-X4 / C-X3 (R-2): Accepted. Per-hit version check needs every revocation path to update it atomically and keeps a round trip; dropped unless measured cheaper and required.
- L-X5 (F-10): Accepted. Conditional finding; no db-object keying.
- C-X1 (F-13): Accepted. No negative caching; upstream question only.
- C-X2 (F-02, F-09): Accepted. Fake-db tests cannot prove the db contract; gate against the real db layer.
- C-X4 (F-04, R-2): Accepted. Expiry cap requires an interface change.
- M-X1 (F-02, R-2): Accepted. A generation counter is not a fix without a commit-then-raise/cancel contract and test.
- M-X2 (F-02, F-12, R-2): Accepted. Local anchor is a timestamp before :9; bound must include DB-side staleness.
- M-X4 (R-1): Accepted. Load/outage gate; no stale-on-error fallback. Registered F-15.

R-1: selected (Proposed; all three support). R-2 (revised): fallback only with a measured need, owner-defined maximum delay, accountable owner, removal condition; no personas dissent.

Materiality Lock: No Material Friction. Zero issues locked; Iteration 2 skipped (open items are evidence gaps resolved by gates, not debate). 1C not applicable (no Shempomatic). Iteration 3 runs: an unfixed P0 (F-01) remains.

## Complete 1B critiques

---
### Larrynator 1B

# Larrynator 1B: critique of Curlytron

Source-only. Nothing executed or changed.

## Challenges

- **L-X1 (F-02, C-2):** "Evicting before line 16 is worse" (`app/auth_cache.py:15-16`) does not follow against the current code, which never evicts. Eviction before the await is insufficient because a concurrent miss can refill the cache, but it is not worse than no eviction.
- **L-X2 (F-02, C-2):** Keeping requests in flight widens the window only if they miss the cache, because a live hit returns at `:6-8` without suspending at `:9`. The race needs a lookup that began while T was absent or expired, so reachability is narrower than "any in-flight request"; the mechanism and P1 stand.
- **L-X3 (F-01, F-09, C-3):** "Removes C-1, C-2 ... by design" closes revocation only if a `fetch_user_by_token` started after `revoke_token` returns sees the revocation. The stated residual covers the None-on-revoked contract but not stale replicas or a lookup layer with its own cache, so that visibility condition belongs in the same decision gate as F-09.
- **L-X4 (R-2, C-3 cache alternative):** A version check on each hit is correct only if the authority changes the version atomically with every revocation path, including ones outside `revoke` (`:15-16`). That is a new cross-component invariant and a round trip per hit, which C-3 does not state.
- **L-X5 (F-10, C-7):** The token-only key (`:3, :6, :12`) is established by the source, but `db` may be a per-request handle for one authority. Keying by the `db` object is therefore not a safe implied fix; cross-authority acceptance stays conditional on multiple authorities existing.

Conceded: C-1, C-4 as a gate, C-5, C-6, C-8 and C-9 hold as stated.

## Registry meaning check

F-01 and F-03 to F-08 keep the meaning of L-1 and L-3 to L-8 (F-08 confidence reads Medium-High where I gave High; no objection).

F-02 lost one part of L-2. A patch that evicts only after `await db.revoke_token(token)` also leaves the entry live if that call commits and then raises or is cancelled (`:16`). Please append this to F-02's history. It is a constraint on a future patch, not a defect in the current code, so it needs no new id. No new material findings.

## Positions

- **Priorities:** no dissent. F-01 is P0; F-02 stays P1.
- **R-1: support.** Principle check as in 1A: it eliminates the duplicate validity state, leaves the DB as sole authority, and adds no coordination. Its closure claim is gated on F-09 and the L-X3 visibility condition. It costs one DB read per request, with capacity Unknown.
- **R-2: not supported without a measured requirement and an owner-defined delay.**
  - Principle check: a TTL tolerates staleness rather than eliminating it. A version check keeps authority in the DB only if the DB owns the version, and it adds synchronized state.
  - A TTL meets its stated bound only if the expiry is stamped from before `:9` (F-12, F-02) on a monotonic clock (F-08). The current `now() + 3600` at `:12` does neither.


---
### Curlytron 1B

# Curlytron 1B: Critique of Moebot

## Challenges

- **C-X1 (F-13 / M-7):** Adding negative caching would create a second copy of token validity on the reject side, and throttling belongs to whatever fronts this function, which the snippet does not show. Keep F-13 only as an upstream question (P2 at most), and do not let it become a reason to keep or extend `CACHE`.
- **C-X2 (F-02, F-09 / G-1, G-2):** Checks against a fake `db` can show that the cache no longer serves a revoked token, but the fake supplies the very contract that is in doubt, so both can pass while the real `fetch_user_by_token` still accepts it (no revocation filter, replica lag, or caching inside `db`). Add a gate that runs revoke then fetch against the real `db` layer.
- **C-X3 (F-01, F-03 / Moebot action 2, R-2):** A per-hit version check keeps the authoritative round trip and adds a second protocol every revocation path must update, including those outside `revoke` (`app/auth_cache.py:15-16`). Where zero staleness is required, drop that branch and take R-1, unless someone measures the version read as materially cheaper than the lookup.
- **C-X4 (F-04 / Moebot action 2):** "Cap TTL at token expiry" needs `db` to return an expiry that the current call at `app/auth_cache.py:9` is not shown to provide, so it is an interface change. R-1 moves expiry back to `db` without one, provided `db` enforces it (F-09).

## Concessions
- F-01, F-02 and F-03, and Moebot's rule that `CACHE.pop` in `revoke` is not a whole fix, hold on the source (`:6-8`, `:9-12`, `:15-16`).
- Moebot's "measure the TTL from before the fetch" is right. It puts F-02 and F-12 inside the stated staleness bound, provided `db` does not itself return stale reads.
- F-11 is sound as a conditional. R-1 removes the sharing through `CACHE`, though not any object reuse inside `db`.

## Registry check of my findings
- C-1, C-2, C-4, C-5, C-7 and the splits of C-6, C-8 and C-9 keep their meaning.
- F-02: my occurrence estimate (Medium in a given deployment) is recorded as "unknown". I accept "unknown", since I have no deployment evidence.
- C-3 is carried as remedy R-1, not as a finding. That is correct.

## Positions
- No priority dissent on F-01 (P0) or F-02 (P1). On F-13, see C-X1.
- **R-1: support.** Principle check as in my 1A: `db` owns validity, the cache duplicates it, and no requirement for it is supplied. Residual: F-09, one already-in-flight call, and unmeasured DB load.
- **R-2: fallback only, on a stated requirement.** Principle check: it exists for load, not correctness; it splits ownership of validity between `db` and the cache; a short TTL tolerates the failure rather than eliminating it. It therefore needs an owner-accepted revocation delay, plus a removal condition (the load requirement lapses or `db` can meet it).

## New material findings
None.


---
### Moebot 1B

# Moebot 1B: critique of Larrynator

Source-only; nothing executed. L-1, L-2, L-3 hold as mechanisms. I concede L-4 to L-8, and check (b)'s point that the already in-flight call needs its own stated outcome.

## Challenges

- **M-X1 (F-01, F-02; R-2):** "A local pop plus in-process generation counter can address L-1 and L-2 in one process" holds only if the generation advances even when `revoke_token` commits and then raises or is cancelled (`app/auth_cache.py:16`, L-2's own hazard), and if the recheck covers the write at `:12`. That is new per-token or global state that can grow or over-invalidate, so it should not be offered as a fix without that failure contract and test.
- **M-X2 (F-02, F-12; R-2):** A TTL "measured from the DB read" is not observable to this code; the only safe local anchor is a timestamp taken before the call at `:9`. Even that bounds nothing if the lookup reads a lagging replica, so the stated bound must include DB-side staleness.
- **M-X3 (F-01, F-09; R-1):** Removing the cache "eliminates" the cache-induced path, not the Larrynator invariant: a replica, DB-layer or gateway cache can still accept T after `revoke` returns. Larrynator names the assumption; it should be a release gate on R-1, not a footnote.
- **M-X4 (R-1):** The cost is more than "one DB read per request": every authentication, including currently cached users, then fails or stalls when the DB does. This does not defeat R-1, but it needs a load and DB-outage check before rollout, and must not be answered by a stale-on-error fallback that revives F-01.

## Registry meaning check

M-1 to M-10 keep their meaning (F-01 to F-08, F-11, F-13). The account-disable part of M-3 now sits under F-05, which is acceptable. No change to report.

## Positions and dissent

- F-01 P0: agree. F-02 to F-05 P1: agree. F-09 P1: agree, gated on R-1 adoption.
- F-03: the process-local dict at `:3` is Observed; only multi-process deployment and outside revocation paths are Inferred or Assumed.
- Remedy: R-1 preferred, subject to the F-09 gate and M-11. R-2 only with an owner-stated delay bound.

## Remedy Principle Check (R-2; R-1 was assessed in my 1A)

- First principles: a TTL contains staleness and does not eliminate it; a version check eliminates it only if the version is read from the same authority with adequate consistency.
- SRP: validity ownership splits between the DB and the cache.
- DRY: it keeps a second copy of the validity rule, and adds invalidation or version coordination and a shared failure domain.
- Ruling suggestion: reject R-2 absent a measured need. If adopted, record the structural alternative (R-1), why it was deferred, the maximum revocation delay, an accountable owner and the condition for removing the cache.

## New material item

- **M-11 (R-1 consequence):** R-1 moves all authentication traffic onto `fetch_user_by_token`, with unknown DB capacity, latency and outage behavior. Basis: Inferred from `:6-8`, `:9`. Confidence: High that load shifts; impact Unknown. Suggested P2, with a rollout gate (Proposed): measured authentication rate against DB headroom, and fail-closed behavior on lookup error.

