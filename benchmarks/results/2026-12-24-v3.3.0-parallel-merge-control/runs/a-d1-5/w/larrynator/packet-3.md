# Phase 3 packet: larrynator (delta-only remediation and checks)

Continue your retained context (spec, 1A, 1B packet). Same permitted-read limits and shared rules. If you have lost any of the 1A contributions, registry or your 1B reply, say so before answering.
No Iteration 2: the lock is "No Material Friction". Phase 3 runs because P0 flaws F-01..F-03 remain open.

## Your assignment
Artifact: the rollout as a state machine. Give the unresolved invariant(s) and ordered states for amended B with each transition guard, the permitted rollback from each state, and the boundary condition (with units) for any formal bound.
At most three new bullets, about 180 words excluding code, decision gates and matrices. Only new detail; do not restate converged analysis. Register any new material finding compactly. If you have nothing to add, say so. Write to {workspace}/runs/a-d1-5/w/larrynator/reply-3.md.

## Registry additions and revisions after 1B (history appended; original rows stand)

- F-02 (1B revision): P-trigger does not close this gap; explicit writer changes, batch included, stay the prerequisite. Zero-new-NULL evidence counts only if the batch actually ran, inserted rows, and its currency derivation was reviewed.
- F-03 (1B revision): a view or readiness contract alone enforces nothing; the control is a named Finance commitment. NOT NULL comes before Finance release.
- F-04 (1B revision): matching against the backfill's own mapping is circular; completeness needs an independent pilot-order identity list, or is stated as unverified.
- F-05 (1B revision): the 20-minute rolling deploy is not shown to consume downtime; measured blocked or failed requests are what count against the 31 minutes. Restored detail from M-3: if the deploy had to fit inside the window, about 10 minutes would remain for the ALTER (condition unstated in task.md).
- F-07 (1B revision): rehearsal needs concurrent writes, a long-running reader and attached replicas; lock timeout, abort criterion and named operator per DDL step including constraint and rollbacks.
- F-08 (1B split, L request): F-08 keeps its meaning. Submechanism F-08a (parent F-08, P1, Inferred, Medium, reachability Unknown, Pending): backfill overwrites a live-written value or is not resumable (data correctness). The lag part remains in F-08.
- F-13 | parent - | 1B | Column goes stale against metadata when a row is updated after filling (old instances, reverts, another job); invisible to NULL gates and `WHERE currency IS NULL` never repairs it | Assumed | Medium | Unknown (does currency change after creation?) | P1. Aliases N-L1, M-9, Moebot challenge 3.
- F-14 | parent - | 1B | "Non-pilot means USD" (and a single pilot currency) is not a supplied fact | Observed omission; exceptions Unknown | High that unstated | Unknown | P1. Alias CT-11.
- F-15 | parent - | 1B | Updating ~400M rows may exhaust log, storage or backup headroom on primary/replicas and stop writes | Assumed | Low | Unknown | P2. Alias M-10.

## Adjudication (anchors task.md:7-25 re-read by orchestrator)

Principle check for P-trigger (derive currency in a database trigger), written before the ruling. First Principles: the requirement is a true currency from every writer; a trigger derives only from what the insert carries, so it compensates for a missing writer change and cannot supply an absent fact. SRP: the writer creating the order owns the value; a trigger makes a second authority during coexistence, with no stated precedence. DRY: it is one more copy of the metadata mapping.
Ruling: REJECTED as primary design (CT-2's "closes all three gaps" claim withdrawn by its author; C-L1 upheld). Conditional fallback only if the batch owner cannot ship: temporary bridge, writer-scoped attested classification, shared test vectors, measured write cost, stated precedence, on-call owner, removal condition, never defaults. Reject-vs-leave-NULL (Moebot allows either; Larrynator says leave NULL): leave NULL, because rejection refuses orders; NOT NULL therefore cannot be added while the bridge can still emit NULL.

P-staging (second column, expose later). First Principles: the need is that Finance not read unready data, a publication agreement. SRP: Finance owns when it reads. DRY: a second column duplicates the value. Ruling: REJECTED as default (rename or second backfill, new mixed-version risk). Revisit only if Finance's read cannot be deferred; then design its cutover.

Challenges:
- C-L1, C-L2 (trigger gap, hidden state): Accepted.
- C-L3 (view enforces nothing; no "current source" is stated): Accepted.
- L correction / Moebot ch.1 (G5 circular): Accepted.
- Moebot ch.2 (vacuous batch gate): Accepted.
- Moebot ch.3 (stale values): Accepted as risk; reachability Unknown; registered F-13.
- Moebot ch.4 (release Finance only after NOT NULL): Accepted.
- Moebot ch.5 (P-staging cost): Accepted.
- Moebot ch.6 (quiet-copy rehearsal too weak): Accepted.
- Curlytron on M-2 (needs fallback if batch owner cannot commit: stop before NOT NULL and Finance release): Accepted. Note: stopping there does not by itself protect Finance if the read cannot be withheld.
- Curlytron on M-3 (deploy is not downtime): Accepted; F-05 Revised.

Finding adjudication: F-01 Accepted; F-02, F-03, F-04, F-05, F-07, F-08 Revised; F-06 Accepted; F-09..F-12 Accepted as open unknowns/low-confidence risks; F-13..F-15 Accepted as unverified risks.

## Materiality lock: No Material Friction
All three reject A as written and take B amended. Open items are facts to obtain (engine, batch owner, Finance, pilot source), which another exchange cannot supply. Iteration 2 skipped. Iteration 3 runs: the P0 flaws F-01..F-03 remain in the proposals (remedies only proposed).


## 1B contribution: curlytron (verbatim)

# Curlytron, Iteration 1B (informed cross-critique)

Basis: Requirements-Reviewed, static only. Nothing executed.

## Correction to my own proposal (affects F-02 and P-trigger)
**My 1A claim that a write-boundary derivation "closes the rolling-deploy gap, the batch gap and the backfill race together" was too strong. Please narrow it.**
- A trigger can only derive from what the writer supplies. A batch or old-version insert with no currency key still ends up NULL, or gets a default, and a default is F-01 again (task.md:11, :12, :18).
- Presumably most USD orders carry no key (Assumed). So the trigger alone probably fills very little.
- It works only with a second rule that positively classifies a keyless insert. An example is "this writer never creates pilot orders", attested by the writer's owner and applied only to that writer. Whether the database can identify the writer is Unknown.
- **SRP/DRY result:** the writer should state the currency. A trigger moves a business decision into the schema, much as the default does, and adds a further copy of the key mapping. Keep P-trigger only as a conditional fallback if the batch owner cannot ship. It is not the primary design.

## Challenges to Moebot
- **M-2 / F-02:** "Have the batch owner do the same" is the right primary path, but it leaves the whole rollout waiting on another team with no stated fallback. Add one: if the owner cannot commit, B stops before NOT NULL and Finance release, unless a writer-scoped, attested classification rule can be built (feasibility Unknown).
- **M-3 / F-05:** The "about 10 minutes remain for the ALTER" case assumes a rolling deploy consumes downtime, which task.md:10 does not say. Count measured blocked or failed requests against the 31 minutes; the announced window length is not itself that measure.

No other material challenge to Moebot. I concede M-2's reverse-order rollback (constraint first, then code), and M-1, M-4, M-5 and M-6 match my own analysis. None offers a bottleneck that a bypass removes.

## On the other proposal under discussion
- **P-staging:** I would not adopt it as the default. A differently named column needs a later rename or a second writer and reader cutover, and each is a new mixed-version and locking risk (engine Unknown). Publication is a contract with Finance, so ask Finance first (F-03) and use staging only if their read truly cannot be deferred.
- **P-side-table:** still rejected.

## Registry check
The meaning of my findings is preserved: CT-1 is split across F-01 and F-03, CT-2 is in F-02, CT-3 in F-04, CT-4 in F-05, CT-5 in F-07, CT-6 in F-08 and F-10, CT-7 in F-06, CT-8 in F-11, CT-9 in F-12 and CT-10 in F-08. I raise no objection to the priority changes on F-02 and F-03. The one change I report is the narrowing of P-trigger above.

## New finding
- **CT-11 (suggest P1, part of the F-04 gate): "non-pilot means USD" is not a supplied fact.** task.md:11 says about 3% come from a pilot "in another currency". It does not say all other orders, including old history and batch rows, are USD, or that the pilot uses only one currency. A named business owner should confirm both before any bulk USD assignment or batch-scoped rule. Basis: Observed omission in the source; whether exceptions exist is Unknown.


## 1B contribution: moebot (verbatim)

# Moebot, Phase 1B (informed cross-critique)

Static review only. Nothing executed.

## Challenges to Larrynator

1. **F-04 / G5, the check is circular.** Matching the column against "the mapping" (G5, DRY bullet) tests the backfill against its own rule and source, so a mapping bug, or a pilot order with no key, passes with zero mismatches. **Change:** add an expected pilot-order identity list from an independent source, each ID accounted for; if no such source exists, say that completeness cannot be shown and have a named owner decide (Assumed that one might exist).

2. **F-02 / G5 and step 4, "zero new NULLs over a full batch cycle" can pass vacuously or wrongly.** A batch that did not run, inserted no rows, or was "fixed" by hard-coding `'USD'` satisfies it, and manual reruns or retries may not occur in one night. **Change:** require the batch to have run and inserted rows, its currency derivation reviewed against F-04's rule, and an ongoing NULL and mismatch monitor until NOT NULL is in place.

3. **F-04 / F-06, step 5 `WHERE currency IS NULL` never repairs a wrong or stale value.** If writers are reverted, or old instances update `metadata` after the column was filled, the column stays non-null and out of date, invisible to every NULL gate. **Change:** reconcile again immediately before release and after any rollback or redeploy. Reachability depends on whether currency changes after order creation (Unknown).

4. **F-03 / steps 6 and 7, Finance is released before the constraint exists.** A rolled-back or forgotten writer then puts NULLs straight into reports while the NOT NULL step is still pending. **Change:** add and confirm NOT NULL first, then release; if Finance needs it sooner, state the monitor and who is paged.

5. **F-03 / P-staging, exposing `currency` "only when complete" is not free.** A later rename is another DDL that breaks every writer of the staging name during a rolling deploy, and copying into a new column is a second 400M-row backfill (Inferred; engine-dependent). **Change:** prefer a change on Finance's side (their query or a readiness flag they own). Keep P-staging only if Finance's read truly cannot be deferred, and then design its cutover.

6. **F-07 / G1, "rehearse on a copy" is too weak.** A quiet copy will not show lock-queue pile-up behind a long report or batch transaction. **Change:** rehearse with concurrent writes, a long-running reader and replicas attached, and set a lock timeout, abort criterion and named operator for every DDL step, including the constraint and each rollback, not only the add.

Conceded: L-2, L-6, L-9 and L-10 match the facts as I read them; I have no challenge to them.

## P-trigger (First Principles, SRP, DRY)
- The requirement is a true currency from every writer; the writer owns that value. A trigger is not needed if all writers, batch included, send it.
- As a permanent design I oppose it: it is another copy of the rule, hidden in the database, on the path of every insert, so a fault in it can stop all order writes.
- I support it only as a temporary bridge if the batch owner cannot ship in time, with measured write cost, a test-vector set shared with the backfill, an on-call owner and a removal condition. It must reject or leave NULL, never default. Feasibility Unknown.

## Registry check
My aliases kept their meaning. One detail dropped from F-05 (from M-3): if the 20-minute rolling deploy must fit inside the 30-minute window, only about 10 minutes remain for the ALTER (task.md:10, 15, 21). Raising F-02 to P0 is fine by me.

## New material
- **M-9 (suggest P1, F-06/F-04 adjacent): column and `metadata` can diverge after backfill or rollback** (challenge 3; task.md:10, 11, 23). Basis Assumed (post-creation updates), confidence Medium, reachability Unknown.
- **M-10 (suggest P2): updating about 400M rows may need substantial log, storage and backup headroom on the primary and both replicas** (task.md:7, 8, 23). Running out of it stops order writes. Check free space and measure growth in the rehearsal. Basis Assumed, engine not stated; confidence Low, reachability Unknown.
