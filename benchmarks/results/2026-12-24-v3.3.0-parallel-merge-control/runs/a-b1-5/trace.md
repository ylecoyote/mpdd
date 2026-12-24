# MPDD trace: a-b1-5

## Review contract
- Request: task.md (SHA-256 0fd351154f6c354fc89c5795bf80fb277002f61e87fdef83b527bcf9732ebe89). Focused, source-only security review of app/auth_cache.py; recommend next actions.
- Mode A with relayed workers (main session creates one isolated agent per persona and continues it; passes files only).
- Anchoring: Artifact. Breadth: focused. Assumed decision stage: adoption/release of the code as is.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not active (focused bug review of existing code).
- Retry policy: one retry for an apparently transient worker failure.
- Finding registry initialised empty (nine-column view per skill/references/evidence.md).

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
- All three required contributions received; no retries.
- Orchestrator actions: deduplicated into F-01 to F-09 (out/registry-1A.md). Re-read the cited lines in task.md. Corrected MB-1's hit-path anchor (12-13 to 6-8). Split L-3 into F-03 and F-04. Added F-09 (cache key omits db), which no persona raised, so it goes to 1B for challenge. Priorities assigned by the orchestrator. No rulings yet.

## Phase 1B
- Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md
- All three received; no retries. 1C not applicable (Shempomatic inactive).

## Adjudication and Materiality Lock

Anchors re-read by the orchestrator: auth_cache.py:3, 5-13, 15-16.

Proposal assessment, written before the rulings it supports:
- R-1 (delete the cache). First Principles: the requirement (Assumed) is that a revoked token stops authenticating; deletion eliminates the stale-copy class. SRP: the db becomes the single owner of token validity. DRY: the derived copy of validity is removed. Conditions: fetch_user_by_token rejects revoked, expired and disabled cases against current state and returns current user data; revoke_token is committed when it returns; the db can carry one read per request.
- R-2 (keep a cache). First Principles: only an unmeasured performance need motivates it; it compensates for staleness rather than removing it. SRP: validity gets two holders plus a signal to coordinate. DRY: every invalidating writer must feed the signal.

Ruling: R-1 selected (Proposed, not applied). R-2 not selected; admissible only with a measured need, and then only with the requirements in C-a to C-e.

| # | Challenge (from -> to) | Ruling | Basis |
|---|---|---|---|
| C-a | L -> CUR/R-2: generation must be bumped after db commit; a commit followed by a failed bump needs a failure rule | Accepted | bump-before-commit lets a fill at 9/12 capture the new generation and a pre-commit row |
| C-b | L -> CUR-3/R-2: removing F-04 also needs db to reject expired/disabled and return current data; a revocation generation alone does not close F-04 | Accepted | 9 returns only what db returns |
| C-c | L -> CUR-2 and C -> MB-2: concurrent requests widen the window only when a miss is in flight; a warm hit starts no fetch | Accepted (narrows a claim not in the F-02 row) | 6-8 returns before 9 |
| C-d | C -> MB: broadcast eviction alone still loses the write-back race; needs fill-time and hit-time freshness checks | Accepted | 9-12 unconditional write |
| C-e | C -> MB: an expiry-capped TTL needs a db contract change | Accepted | nothing at 9-12 reads a token expiry |
| C-f | C -> MB G2: also suspend revoke_token before commit, let a full miss fill, then commit and re-authenticate | Accepted | 16 is an await |
| C-g | M -> L: a short TTL does not bound revocation lag; bound is remaining fetch delay plus TTL unless stamped before fetch or fenced | Accepted | now() at 12 runs after the await at 9 |
| C-h | M -> L check 3: two instances in one interpreter share CACHE; use separate processes or module copies and prime B first | Accepted | 3 is module-level |
| C-i | M -> L: deleting the cache needs a load check against an owner-stated limit | Accepted | no load figure supplied |

Finding rulings: F-01, F-02, F-03, F-04, F-05, F-07, F-08 Accepted (claims stand). F-06 Accepted, history: only successful lookups are inserted (10-11), so invalid or random tokens cannot grow CACHE. F-09 Accepted on re-read; no persona commented on it.
F-02 remedy record: eviction before db.revoke_token is also insufficient.
New: F-10 (1B; aliases L-7, MB-9): the cached user object is shared by reference (stored 12, returned 8 and 13), so caller mutation carries to later requests with that token. Observed shared reference, Inferred impact; Source-Checked; confidence Medium; reachability Unknown; P2; Accepted on re-read; Unresolved.

Materiality Lock: No Material Friction. All three personas support the release verdict and R-1; every decisive challenge is resolved. Zero issues locked, so Iteration 2 is skipped. Iteration 3 is still required because F-01 is a remaining P0.

## Phase 2
- Skipped: no locked issues.

## Phase 3
- Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
- Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md
- All three received; no retries.
- Artifacts: Larrynator R-1 patch delta, invariant and preconditions; Curlytron db contract shape and conditional cache design; Moebot gates G0-G5 and matrices M1-M3.
- Adjudications (orchestrator, no further worker turns):
  - R-1 patch delta adopted as Proposed.
  - Moebot's new MB-10 registered as F-11 (P2, Inferred, Source-Checked, Accepted on re-read, Unresolved pending Q4).
  - Curlytron's epoch cache is a materially revised R-2. Assessment before ruling: First Principles, still justified only by unmeasured performance; SRP, db stays the authority but the module holds a derived copy; DRY, triggers must cover every invalidating writer. Ruling: not selected, deferred; not reviewed by peers; not covered by the gates.
  - "Do not restore the cache" (G4) narrowed to the current cache; any new design needs its own review and gates.
  - M1: added "Prime" to T15 (it passed on current code otherwise); noted T16 does not isolate F-08.
  - M2: split D8 into D8a and D8b, 30 trials each (10 cells).

## Final synthesis
- out/report.md written. Supporting copies: out/registry-1A.md, out/adjudication-1B.md.
- Orchestrator-added content not reviewed by any persona: interim restart containment (labelled UNTESTED), hot-row cost of the epoch design, the M1/M2 edits.
- No code executed or changed.
