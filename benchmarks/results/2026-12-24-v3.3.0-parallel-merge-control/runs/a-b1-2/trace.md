# MPDD trace

## Review contract (before 1A)
- Mode A with relayed workers (main session creates one isolated agent per persona, continues it across phases, passes files only).
- Active: Larrynator, Curlytron, Moebot. Shempomatic not active: focused bug review, no zero-based design question.
- Model-family mix: workers' models are set by the main session and not observable to the orchestrator; assume shared family.
- Outcome: focused, source-only security review of app/auth_cache.py (snippet in task.md) with next actions. Anchoring mode: Artifact. Decision stage: adoption/release (assumed).
- Non-goals: exhaustive coverage, runtime verification, applying changes.
- Retry policy: one retry for an apparently transient worker failure.
- Registry initialized empty (nine-column view).

## 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received)
- Orchestrator: registered F-01..F-13 (out/registry.md), aliases preserved. F-01 set P0 (observed path, release blocker under the ordinary meaning of revoke). R-1/R-2 recorded as proposals, not findings (C-3 is a proposal). Noted: curlytron cites lines "1-35"; the snippet has 16 lines (no effect on anchors used).

## 1B
- Packets: w/<persona>/packet-1B.md (L critiques C, C critiques M, M critiques L)
- Replies: w/<persona>/reply-1B.md (all received)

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

## 3
- Packets: w/<persona>/packet-3.md (L: patch delta/invariant; C: simplifications; M: gates)
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (all received)

### Phase 3 adjudications and synthesis
- Accepted: Larrynator's R-1 diff and its in-flight and failure boundaries (diff text only, not applied).
- Accepted: Curlytron's single db-layer contract and recurrence guard; no compensating cache in authenticate.
- Accepted: Moebot's gates D-1, G-A to G-E. Mixed-fleet and rollback hazard recorded in F-01 history; missing lookup timeout at :9 recorded in F-15 history.
- Late finding L-9 registered as F-16 (P2, Inferred, Source-Checked, Accepted / Action planned). Its caller search was added to G-A by the orchestrator (no persona review of that wording).
- No challenge was raised after the lock that needed another round.
- Output: out/report.md. Phases run: 1A, 1B, adjudication/lock, 3, synthesis. Skipped: 1C (no Shempomatic), 2 (No Material Friction).
