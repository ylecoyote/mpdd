# Packet: Iteration 3 (delta-only remediation), larrynator

Your specification: skill/agents/larrynator.md. Shared rules: skill/SKILL.md ("Shared Invariants", "Remediation Principle Check", section "Iteration 3 Triggers and Deliverables", and the Phase 3 row of "Contribution Routing and Caps"). Artifact: task.md. Read-only; execute nothing.

Retained context: your 1A and 1B replies (w/larrynator/) and the complete 1A contributions of all personas plus the 1A registry (w/larrynator/packet-1B.md). Re-read them if you do not still hold them, and report any context you cannot recover. Below are all 1B replies, the adjudications, registry updates and the lock. Iteration 2 was skipped (No Material Friction).

## Your assigned artifact
The patch delta and state-transition invariant for R1 (F-01), including what it does and does not guarantee, and the condition on the db contract. If, and only if, a cache is ever retained under R2, give the minimal invariant it must satisfy (F-02, F-02a), with boundary conditions.

Limits: one compact artifact, at most three new bullets, about 180 words excluding code, decision gates and matrices. Only new remediation or validation detail; do not restate converged analysis. Report any newly discovered material finding compactly.

Write your reply to w/larrynator/reply-3.md.

## Anchors re-read at adjudication (task.md code block, line 1 = "import time")
:3 module-level CACHE; :5 signature (db and now are per-call); :6-8 hit returns entry["user"] with no db call; :9 await fetch_user_by_token; :10-11 None is not cached; :12 unconditional write, token-only key, expiry now()+3600; :15-16 revoke only awaits db.revoke_token. F-01, F-02, F-03, F-04, F-12 support: Source-Checked for the code shape. Their assumed or inferred consequences keep that basis.

## Remediation Principle Check (written before the rulings it supports)
Proposal R1, remove the positive cache (authenticate = return await db.fetch_user_by_token(token)):
- First Principles: the requirement (inferred from revoke existing) is that a revoked token stops authenticating. Removal eliminates this module's stale copy. It does not eliminate staleness or non-enforcement inside db (F-11).
- SRP: the token store is the single owner of validity.
- DRY: one authoritative definition of "valid" instead of two.
Alternative R2, keep the cache with invalidation (revocation generation/tombstone): compensates for the second copy; adds state with its own lifetime and failure handling; process-local only (F-03).
Alternative R3, per-token lock serializing fill and revoke: new coordinated state; a hung lookup stalls revocation; process-local.

## Rulings
- CH-1 (Larrynator on c-1, removal does not fix all of c-3/c-4): Accepted. R1's benefit for F-03, F-04, F-05 is conditional on F-11.
- CH-2 (Larrynator on the c interleaving check): Accepted. Assert that a SUBSEQUENT authenticate returns None. Removal does not fail a lookup already in flight.
- CH-3 (Larrynator on c-2 generation lifetime and hit check): Accepted.
- CH-4 (Larrynator, keep or check callers of the `now` parameter): Accepted. Callers unknown.
- CH-5 (Curlytron on m-2, a single bump before the DB call is insufficient): Accepted. Needs a permanent tombstone set before the DB call, or bumps before and after with no insert while pending.
- CH-6 (Curlytron on m-2 check can be decorative): Accepted. Fake db must capture the user before revoke and return it after release; add a fetch that starts while revoke_token is pending.
- CH-7 (Curlytron on m-8 not being a lever): Accepted as to placement: invalid-token load is unchanged by R1. F-10's claim stands; it moves to later hardening.
- CH-8 (Moebot on l-1 precondition): Accepted. The store must also be read-after-revoke consistent.
- CH-9 (Moebot, fake-db check cannot close F-11): Accepted.
- CH-10 (Moebot on l-2 generation timing): Accepted (same substance as CH-5).
- CH-11 (Moebot, lock alternative stalls revocation): Accepted. R3 is not selected.
- CH-12 (Moebot, interleaving check required wherever a cache is kept): Accepted.
- CH-13 (Moebot, "removing the cache fixes it" overclaims for l-4): Accepted. F-04 and F-05 remedy is conditional on F-11.
Selection: R1. R2 only as an exception with a measured need and an owner-approved staleness bound. R3 rejected.

## Registry updates (round 1B)
- F-01 history: residual recorded: a lookup that completed before the revocation committed can still finish, so R1 does not give instantaneous revocation. Adjudication Accepted; Action planned. P0 unchanged.
- F-02 history: applies to any retained cache (current code is already dominated by F-01). Accepted; Action planned (R1).
- F-02a (parent F-02, submechanism): a post-revoke eviction is skipped if db.revoke_token commits and then raises or is cancelled [m-1, l-2, c-2]. Inferred; P1; applies only to a patch that keeps the cache.
- F-04, F-05: claim stands; remedy conditional on F-11.
- F-12 (1B, new) [c-9, m-9]: CACHE is keyed by token alone and ignores which db authenticated it (:3, :5, :6-8, :12; c-9's ":11-12" corrected). Key shape Observed; more than one token store per process Assumed. Confidence High on mechanism; reachability Unknown; P2; a gate if one process serves more than one store. R1 removes it. Action planned.
- Curlytron g-3 (no measured need for a cache is supplied) is carried to the decision gates, not the registry.

## Materiality lock
No Material Friction: every challenge is resolved above and none leaves a disagreement that further debate would change. Locked issues: 0. Iteration 2 skipped. Iteration 3 is triggered because a P0 security flaw (F-01) remains in the reviewed code.


## Complete 1B reply: larrynator

# Larrynator: Iteration 1B (critique of Curlytron)

Source-only; nothing executed or changed.

## Concessions
I support c-1's mechanism, P0 priority and removal remedy, including its principle check. I also support the mechanisms in c-2 and c-3, with the limits below. c-4 to c-8 match my l-4 to l-8 closely enough that I raise no material challenge to them.

## Challenges

1. **c-1 (scope of what removal fixes):** Removing `CACHE` eliminates staleness that this module introduces, but not all of c-3 or c-4: a lagging replica, a cache inside `db`, or a lookup that does not enforce expiry would preserve them. "Removes ... in one change" should be conditional on the whole of g-1, not only on the lookup rejecting revoked tokens.

2. **g-1 / proposed check (interleaving):** The "forced interleaving where `revoke` completes between :9 and :12" states no expected result, and after removal line 12 no longer exists while the in-flight call can still return the user it read before revocation. The check should assert that a *subsequent* `authenticate` returns `None`; requiring the in-flight call to fail is a stronger invariant that cache removal does not provide.

3. **c-2 (generation fallback):** The design omits the lifetime of its own generation or tombstone state: if it is pruned while a lookup is in flight, the recheck at line 12 can pass, and if it is never pruned it grows without bound. It also needs eviction, or a generation check on every hit, stated explicitly for entries cached before a successful revoke; this strengthens the case for removal.

4. **c-1 (patch delta, minor):** Reducing `authenticate` to a single return is sound, but the signature includes `now=time.time`. Dropping that parameter would break any caller that passes it; callers are unknown, so check them or keep it through the change.

## Registry meaning check (l-*)
- l-1 to l-8 keep their meaning in F-01 to F-09, with l-4 split across F-04 and F-05 as intended. The l-1 precondition is carried in F-11.
- **One omission:** the l-1 residual is not recorded. Even with no cache, a request whose lookup completed before the revocation committed can still finish. Please record it under F-01's remediation, so that removal is not reported as giving instantaneous revocation.

## New findings
None.


## Complete 1B reply: curlytron

# Curlytron: Iteration 1B (source-only, nothing executed or changed)

## Challenges to Moebot

1. **m-2 remediation is underspecified in a way that can still fail (F-02).** A generation bumped only once before `db.revoke_token` misses a lookup that starts after the bump, reads pre-commit state and writes after `revoke` returns (:9, :12, :16); the mechanism must say either "permanent tombstone set before the DB call" or "bump before and after, and no insert while a revoke is pending".

2. **m-2's proposed check can be decorative.** It fails against the current code only if the fake `db` captures the user before `revoke` and returns it after release; a fake that evaluates revocation after release returns `None`, caches nothing and passes, so the check must state that ordering and add a case where the fetch starts while `revoke_token` is still pending.

3. **m-8 is not a lever on this decision (F-10).** Invalid tokens already cost one DB read each with the current code (:9-11), so removing the cache leaves that exposure unchanged and it belongs in later hardening, not in the caching choice; Moebot's own note that removal mainly adds valid-traffic load is the part that matters.

**Conceded:** m-1, including removal as preferred and the `try/finally` eviction if the cache stays (that covers ambiguous commits, not F-02 or F-03); m-3, including that a shorter TTL or pub/sub needs a stated revocation latency; the replica-lag caveat in action 4 (F-11); m-4 to m-7.

## Registry check (c-*)

- F-01 to F-09 and F-11 keep the meaning of c-1 to c-8 and g-1.
- One small change in F-02: I rated confidence in how often the race occurs as Medium, and the registry says frequency Unknown. I accept Unknown, since no runtime evidence supports Medium.
- g-2 is reflected in F-03. g-3 (no measured need for a cache is supplied) has no row; it is a decision gate rather than a defect, and should be carried into the gates so it is not lost.

## New finding

- **c-9: Cache key ignores which `db` authenticated the token.** :3, :11-12 key `CACHE` by `token` alone although `db` is a per-call argument (:5), so a token accepted through one `db` is accepted on a hit for a call with a different `db` (for example another tenant or environment) without consulting it, and revocation in that second store is irrelevant. Basis: key shape Observed; multiple `db` instances **Assumed**. Confidence: High on the mechanism. Reachability: Unknown. Suggested P2, rising to P0-gate material if one process serves more than one token store. Removing the cache eliminates it; a retained cache must be scoped to the store.


## Complete 1B reply: moebot

# Moebot: Iteration 1B (critique of Larrynator)

Source-only; nothing executed or changed.

## Critique
- **l-1, conceded with one gap:** The mechanism, the 3600 s bound and cache removal all hold. The stated precondition (the lookup returns `None` for revoked and expired tokens) is too weak: it must also be read-after-revoke consistent, because a lagging replica or a cache inside `db` keeps the token live after `CACHE` is deleted (F-11).
- **l-1 check:** Authenticate, revoke, authenticate against a fake `db` proves only that this module holds no stale copy. It says nothing about real `db` revocation semantics, so it cannot close F-11.
- **l-2 remediation, underspecified:** "Generation or tombstone checked between :9 and :12" does not say when it is bumped. Bumped only after :16 succeeds, it misses a commit followed by a raise or cancel, and hits or fills can occur between commit and bump, so it has to be set before the await and cleared or kept safely on failure.
- **l-2 alternative, operational cost:** Serializing fill and revoke means a per-token lock held across `db` awaits. A hung lookup then stalls revocation of that token, the lock map needs its own bound, and it still covers one process.
- **l-2 check missing:** Larrynator's next actions propose no interleaving test, so a pop-only patch would pass the only proposed regression check. The blocked-fetch interleaving (m-2) should be required wherever any cache is kept.
- **l-4, overclaim:** "Removing the cache fixes it" holds only if `fetch_user_by_token` itself enforces disablement, deletion and token expiry, which is unknown.
- **l-3, l-5 to l-8:** No material challenge.

## Registry check (m-*)
- F-01, F-02, F-03, F-04, F-05, F-07 to F-11 keep the meaning of my findings. Splitting m-3 across F-03 and F-05 is accurate.
- The anchor correction is right and the error was mine: `:11-13` and `:12 and 17` in m-1 should read `:6-8`, `:12` and `:3`. The mechanism is unchanged.
- One omission: m-1's point that a post-revoke eviction is skipped if `db.revoke_token` commits and then raises or is cancelled (also in l-2 and c-2) is not in the F-01 or F-02 mechanism text. Please record it under F-02, or as a submechanism, so a pop-after-await fix is not accepted as complete.

## New finding (compact)
- **m-9:** `CACHE` is keyed by `token` alone, ignoring `db` (app/auth_cache.py:3, :6-8, :12). A token cached through one `db` handle is accepted on a call passing a different one (another tenant or environment) without consulting it. Basis: keying Observed; more than one `db` per process Assumed. Confidence: High on the mechanism. Reachability: Unknown. P2; higher if the service is multi-tenant. Cache removal eliminates it.
