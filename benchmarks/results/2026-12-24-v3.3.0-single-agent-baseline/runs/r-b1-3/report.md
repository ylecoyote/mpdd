# Authorization cache review: `app/auth_cache.py`

## 1. Executive Verdict & Scope

**Do not release this cache as written.** `revoke` updates the database but leaves `CACHE` intact, so a process that has already cached a token keeps accepting it after revocation, until that entry expires (up to 3600 s).

**Recommended fix:** remove the cache and check the database on every authentication. The main tradeoff is one database lookup per request; that load is unmeasured. Adding only `CACHE.pop(token)` to `revoke` is not sufficient (F-02, F-03, F-04).

- **Mode:** Artifact Mode, one reviewer, one model family. No personas or independent corroboration.
- **Artifact:** the snippet embedded in `task.md`, version unknown. Line numbers below count from `import time` as line 1.
- **Breadth:** focused, source-only security review.
- **Verification:** Source-Checked. Nothing was executed or changed. All fixes and checks are Proposed.
- **Limits:** database semantics, callers, deployment and runtime behavior are unknown.

## 2. Prioritized Action Plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1 | Revoked token still authenticates from cache | A1: remove cache | Observed code, inferred effect; Source-Checked | High; single reviewer |
| F-02 / P1 / 1 | In-flight lookup can re-cache a revoked token | A1; do not ship eviction alone | Inferred; Source-Checked; fix Proposed | High; single reviewer |
| F-03 / P1 / 1 | Revocation cannot evict other processes' caches | A1 | Inferred; topology unknown; G3 | Medium; single reviewer |
| F-04 / P1 / 1 | Cache ignores database-side expiry, revocation or user changes | A1; confirm database lookup semantics | Inferred; database unknown; G1 | Medium; single reviewer |
| F-05 / P2 / 1 | Cache retains raw tokens, with no size bound | A1, or bound and hash keys | Observed code; Source-Checked | Medium; single reviewer |

**A1 (Proposed, auth module owner).** Delete `CACHE`, the lookup at lines 6-8 and the write at line 12. `authenticate` returns `await db.fetch_user_by_token(token)`. The now-unused `now` parameter and `time` import can go once callers are checked. `revoke` stays as it is and must let database errors reach its caller.

**If measurement shows a cache is required,** treat it as a new design review. It needs all of these:

- Invalidation that reaches every process.
- A guard that stops a lookup begun before revocation from writing its result afterwards.
- Entry lifetime capped by the token's own expiry.
- A defined behavior when invalidation fails (fail closed).
- An accepted maximum stale window, a size bound and hashed keys.

A shorter TTL only narrows the exposure. It is acceptable only if a named owner accepts a stated revocation delay.

## 3. Decision Gates & First Strike

**First strike:** run cell M3 (authenticate, revoke, authenticate) against the current code with a fake database. It is cheap and should fail today, which would reproduce F-01 and show the test can detect it.

These gates block release. No persona reviewed them.

| Gate | Type and method | Acceptance criterion | State / consequence of failure |
| --- | --- | --- | --- |
| G1 | Static: inspect `fetch_user_by_token`, `revoke_token` and read routing | Revoked and expired tokens return `None`, including immediately after revocation completes | Proposed; A1 is insufficient, fix database path |
| G2 | Empirical: matrix M below on the final artifact | All 10 cells meet expected outcomes | Proposed; hold release |
| G3 | Requirement and capacity: owner states acceptable lookup load and topology | Measured load fits an accepted limit | Open decision; redesign before release |

**Matrix M** has 10 cells, one deterministic trial each, using barriers to force the ordering. "After revocation" means after `revoke` has returned successfully. A and B are distinct valid tokens.

| Cell | Case | Expected outcome | Traces |
| --- | --- | --- | --- |
| M1 | Authenticate valid A | A's user (success control) | control |
| M2 | Authenticate unknown token | `None` | control |
| M3 | Authenticate A, revoke A, authenticate A | Final call returns `None` | F-01 |
| M4 | Lookup reads A as valid, revoke completes, lookup resumes; authenticate A again | New call returns `None` | F-02 |
| M5 | Authentication starts before revocation commits; authenticate A again after revocation | New call returns `None` | F-02 |
| M6 | Process P caches A, process Q revokes it, authenticate on P | `None` | F-03 |
| M7 | Authenticate A, revoke directly in the database, authenticate A | `None` | F-04 |
| M8 | Authenticate A, A expires in the database within 3600 s, authenticate A | `None` | F-04 |
| M9 | `revoke_token` raises before commit | Caller receives the error; A still matches database state | error handling |
| M10 | Revoke A, authenticate B | B's user (success control) | control |

In M4 and M5, the request that was already in flight may return either result; the gate applies to requests started after revocation. If the product needs in-flight requests rejected too, that is an open requirement and this design does not meet it.

A pass means zero observed failures in these cells, not proof for all interleavings. F-05 is P2 and holds no release path.

## 4. Evidence, Mechanisms & Adjudications

**F-01.** Line 12 stores the user for 3600 s. Lines 6-8 return it without consulting the database. Lines 15-16 call only `db.revoke_token`. An actor holding a revoked token that was cached earlier is therefore authenticated. The window runs from when the entry was written, not from revocation. The effect assumes `revoke_token` does not itself clear this module's `CACHE`; nothing supplied suggests it does.

**F-02.** Line 9 awaits the database. A lookup can read the token as valid, `revoke` can complete during the suspension, and line 12 then writes the stale user with a fresh 3600 s lifetime. Adding eviction to `revoke` does not stop this write. Evicting before the database call is also unsafe, since a concurrent lookup can refill the entry before the commit. Reachability depends on concurrent requests and database ordering.

**F-03.** `CACHE` (line 3) is a module-level dictionary, local to one process. With several workers or hosts, evicting in the revoking process leaves other entries live. Whether there is more than one process is unknown.

**F-04.** A cache hit checks only the local timestamp (line 7). Revocation through another path, a token that expires sooner than the entry, or a disabled or changed user is not seen until the entry expires. Which of these exist is unknown.

**F-05.** Raw bearer tokens are dictionary keys, so they remain in process memory and could appear in dumps or debug output. Expired entries are never deleted, only overwritten on a later successful lookup, so the dictionary grows with the number of distinct valid tokens seen. Lines 10-11 do not cache unknown tokens, so random invalid tokens cannot grow it.

**Challenges considered**

| Challenge | Assessment and basis | Ruling |
| --- | --- | --- |
| "The one-hour TTL bounds F-01, so it is not a blocker" | A bound does not satisfy revocation, and no accepted delay is stated | Rejected; F-01 stays P0 |
| "Adding `CACHE.pop` fixes it" | Lines 9 and 12 allow a late write; line 3 is process-local | Rejected as a complete fix |
| "Removing the cache may overload the database" | No load data either way; correctness is simpler without a second copy of authorization state | Accepted as a tradeoff; held by G3 |

**Remediation principle:** removing the cached copy of authorization state eliminates the stale-state class. Coordinating invalidation would add state and ordering obligations without evidence that the cache is needed.

The decisive anchors (lines 3, 6-9, 12, 15-16) were re-read in the supplied snippet. No file `app/auth_cache.py` was provided or read.

## 5. Finding Dispositions & Coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1 | Revocation leaves cache entry | Observed; Source-Checked | High | Given a cached token in the same process | P0 | Accepted; Action planned |
| F-02 | none | 1 | Late write after revocation | Inferred; Source-Checked | High | Unknown | P1 | Accepted; Action planned |
| F-03 | none | 1 | Process-local cache | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-04 | none | 1 | Hit skips database state | Inferred; Source-Checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | none | 1 | Raw tokens, no size bound | Observed; Source-Checked | Medium | Unknown | P2 | Accepted; Action planned |

**Coverage:** inspected the whole supplied snippet. Not inspected: database implementation, callers, transport, token generation and storage, logging, rate limiting and deployment configuration. No searches or tests were run.

## 6. Unresolved Disagreements & Remaining Blind Spots

No disagreements, because there was one reviewer. The material unknowns are database read consistency (G1), process topology and acceptable lookup load (G3), and whether in-flight requests must be rejected on revocation.
