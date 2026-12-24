# Trace: MPDD Mode A (relayed isolated workers)

Contract: focused source-only security review of the app/auth_cache.py snippet in task.md; stage assumed adoption/release; Artifact Mode; one retry per transient worker failure; roster Larrynator, Curlytron, Moebot (no Shempomatic).

## 1A
- Packets: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/packet-1A.md
- Replies: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/reply-1A.md (all three received)
- Adjudications: none yet. Duplicates merged at registration into F-01..F-10 (aliases in {workspace}/runs/a-b1-4/out/registry.md). Moebot's mixed line numbering normalized, mechanisms unchanged. F-10 registered from a stated unknown.

## 1B
- Packets: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/packet-1B.md
- Replies: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/reply-1B.md (all received)
- Adjudications and lock: {workspace}/runs/a-b1-4/out/adjudication.md (copied below)

## Adjudication after 1B
Anchors re-read by the orchestrator in task.md (snippet numbering): :3 module dict; :6-8 hit returns without db; :9 await then :12 unconditional 3600 s write; :9-11 invalid tokens query db and are not cached; :15-16 revoke only calls db. Code-path claims are now Source-Checked. Runtime consequences stay Inferred; nothing was executed.

Principle assessment (written before the rulings it supports):
- Delete the cache vs. keep it. First Principles: the requirement is that revoked tokens stop working; a second copy of validity is what creates F-01/F-02/F-03, and no latency requirement was supplied. SRP: db becomes the only owner of validity. DRY: one validity rule. Cost: a db lookup on every request, capacity unknown.
- Generation fence, eviction, shared invalidation: compensate for the copy, add state and coordination, and leave validity split. Acceptable only as recorded containment.
- Profile cache plus per-request validity check: needs a db operation not in the source, keeps user state in two places, no evidence of savings.
- Negative cache or single-flight: add validity-adjacent state with no load requirement.

| Challenge | Ruling | Basis and effect |
| --- | --- | --- |
| LC-1 deletion removes F-04/F-05 only if fetch enforces expiry and returns current user | Accepted | fetch semantics not supplied. Removal of F-04/F-05 is conditional on F-10 |
| LC-2 profile cache not selected without evidence | Accepted | see assessment |
| C3 profile cache as the choice "if a cache is required" | Revised | kept only as a contingent option needing a validity-only db operation and measured saving |
| LC-3 generation fence conditions (capture before :9; bump and evict after :16 in finally) and its new state | Accepted | containment only |
| LC-4 guarantee covers calls started after revoke returns | Accepted | a read before commit can still be honoured once; gate wording changed |
| MC-1 deletion needs capacity and fail-closed gate | Accepted | gate added. Source has no try/except, so lookup errors propagate |
| MC-2 shared fence needs owner, staleness bound, channel-down behaviour | Accepted | |
| MC-3 / M-9 eviction after await skipped on raise or cancel | Accepted | registered F-11, constraint on any cache-keeping fix |
| MC-4 fake-db checks can pass while real read path is stale | Accepted | real-read-path check added |
| C1 cache removal does not worsen invalid-token floods | Accepted | F-09 Revised: impact of removal is more valid-token lookups only |
| C2 / CUR-9 single-flight can hand pre-revocation result to post-revocation callers | Accepted | registered F-12 (proposal risk); negative cache and single-flight rejected as part of the fix |
| C4 F-10 is P1 with a release gate, not an established blocker | Accepted | Moebot concurred |

Finding adjudication: F-01, F-02, F-03, F-06, F-07, F-08 Accepted. F-04, F-05 Revised (cache-removal remedy conditional on F-10). F-09 Revised (C1). F-10, F-11, F-12 Accepted as stated (unknown / constraint / proposal risk). F-04 history: the fixed lifetime at :12 is Observed; that tokens expire is Assumed.

New registry rows:
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-11 | F-01 | 1B (M-9, LC-3) | eviction placed only after a successful await at :16 is skipped on raise or cancellation, though revocation may have committed | Inferred; Source-Checked for code path | Medium | only for a cache-keeping fix; db commit semantics unknown | P1 | Accepted |
| F-12 | F-09 | 1B (CUR-9) | naive single-flight on :9 would share a pre-revocation result with callers arriving after revoke | Inferred; Source-Checked | High for naive coalescing | not in current source | P2 | Accepted |

## Materiality Lock
No Material Friction. All three concede F-01, F-02 and deletion as first choice; the one open choice (whether load forces a cache) needs evidence, not debate. Iteration 2 skipped. Iteration 3 runs: a P0 security flaw (F-01) remains.

## 1C and 2
- 1C not run (Shempomatic inactive). Iteration 2 skipped: No Material Friction.

## 3
- Packets: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/packet-3.md
- Replies: {workspace}/runs/a-b1-4/w/{larrynator,curlytron,moebot}/reply-3.md (all received)

### Post-lock adjudications
Assessment of Larrynator's one-way BLOCKED set (new proposal, only for a kept cache), written before the ruling. First Principles: still compensates for a second copy of validity. SRP: adds revocation state to this module. DRY: validity remains split; process-local. It is simpler than the generation fence and covers raise and cancel without finally, but grows without a proven expiry.
- BLOCKED set replaces the LC-3 generation fence as the containment option: Revised (containment only; unreviewed by Curlytron and Moebot; debt recorded in report).
- Deletion patch: Accepted. Signature choice (keep now=, Larrynator; remove it, Curlytron): keep until a caller search, because no callers are supplied.
- Curlytron single db validity contract: Accepted, tested by G2.
- CUR-10 callers retaining the user: registered F-13, P2, Pending (Assumed, no caller supplied); orchestrator added gate G5 for it, without persona review.
- Moebot gates G1-G4: Accepted. Note G3 D2 needs a lookup deadline that the deletion patch does not itself provide.

## Final synthesis
- Report: {workspace}/runs/a-b1-4/out/report.md
