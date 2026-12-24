# Trace (Mode A, relayed workers)

Roster: larrynator, curlytron, moebot (Shempomatic not activated: focused source-only security review, no design-exploration request).
Retry policy: one retry per transient worker failure.
Artifact: task.md sha256 prefix 0fd351154f6c354f.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received).
Adjudications / registration: 11 canonical findings F-01..F-11 (out/registry-1A.md). Priorities assigned by orchestrator at registration. m-1's out-of-range line citations (:11-13, :17) corrected to :6-8, :12, :3 without changing the mechanism. No challenges yet.

## Phase 1B
Packets: w/larrynator/packet-1B.md (critiques Curlytron), w/curlytron/packet-1B.md (critiques Moebot), w/moebot/packet-1B.md (critiques Larrynator)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received). Shempomatic not active, so 1C not run.

## Adjudication and Materiality Lock (after 1B)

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

## Phase 2
Skipped: No Material Friction (zero locked issues).

## Phase 3
Packets: w/larrynator/packet-3.md, w/curlytron/packet-3.md, w/moebot/packet-3.md
Replies: w/larrynator/reply-3.md, w/curlytron/reply-3.md, w/moebot/reply-3.md (all received).
Adjudications:
- Larrynator's late-commit detail (bump before and after is insufficient if a cancelled revoke commits later): Accepted (Inferred; store cancellation semantics unknown). Narrows CH-5 to the permanent tombstone; refines F-02a; R2 only.
- c-10 registered as F-13 (callers retaining authentication): basis Assumed, P2, Pending/Unresolved, traced to G2.
- Curlytron's one-predicate contract and no-copy vectors merged into G3 and M1. The fill-then-bypass case became M1 T9 (orchestrator addition; the F-12 case is T6, which keeps a live entry).
- Moebot's gates adopted. Orchestrator additions without persona review: T9, the F-13 caller criterion, M2 cell IDs and per-reader controls, expiry read timing, the G5 tombstone criteria taken from Larrynator. M1 current-code predictions were checked by reading the source; not executed.
- Moebot's rollout, rollback and interim notes adopted.

## Final synthesis
out/report.md. No worker input pending. Phases run: 1A, 1B, adjudication/lock, 3, synthesis. 1C not run (no Shempomatic); 2 skipped (No Material Friction). Worker turns: 9. No retries.
