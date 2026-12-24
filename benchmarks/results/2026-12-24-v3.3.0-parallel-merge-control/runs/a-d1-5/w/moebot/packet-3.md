# Phase 3 packet: moebot (delta-only remediation and checks)

Continue your retained context (spec, 1A, 1B packet). Same permitted-read limits and shared rules. If you have lost any of the 1A contributions, registry or your 1B reply, say so before answering.
No Iteration 2: the lock is "No Material Friction". Phase 3 runs because P0 flaws F-01..F-03 remain open.

## Your assignment
Artifact: new regression, migration, fault and rollout checks as Decision Gates (and Later Hardening) per validation.md: method, acceptance criterion, consequence of failure; explicit cells with IDs and a count for any empirical matrix; cover F-13 and F-15. Leave unknown thresholds as open decisions.
At most three new bullets, about 180 words excluding code, decision gates and matrices. Only new detail; do not restate converged analysis. Register any new material finding compactly. If you have nothing to add, say so. Write to {workspace}/runs/a-d1-5/w/moebot/reply-3.md.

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


## 1B contribution: larrynator (verbatim)

# Larrynator: Phase 1B (informed cross-critique)

Basis: Requirements-Reviewed, static only. Nothing executed.

## Challenges to Curlytron

**C-L1. F-02 / P-trigger (CT-2): the claim that one trigger closes the deploy, batch and backfill gaps together does not hold (Inferred, High).**
A trigger can only derive from what the insert carries: nothing states that the batch job writes either metadata key (task.md:12), and a keyless insert, presumably the normal USD case, is either left NULL (gap still open, NOT NULL still blocked) or defaulted to USD (F-01 again). Change: do not credit P-trigger as closing F-02 unless every writer is shown to supply positive currency evidence; explicit writer changes stay the prerequisite.

**C-L2. F-02 / P-trigger: hidden state and ownership (Inferred, Medium).**
During coexistence the app and the trigger would both decide currency, with no stated precedence when column and metadata disagree, no removal condition beyond "batch owner sends it", and a "reject" branch that turns a data-quality problem into refused orders (task.md:7, 9). Against SRP and DRY, my position is not to select it by default; revisit only if a writer cannot be changed, and then with precedence, leave-NULL rather than reject, and a removal gate.

**C-L3. F-03 / CT-1: a view or readiness contract enforces nothing as stated (Inferred, High).**
Finance is said to read `orders.currency` itself as soon as it exists (task.md:13), so a view beside it is bypassed unless Finance changes its query or access to the column is withheld (engine support Unknown). Change: record F-03's control as a named Finance commitment with an owner; also, "Finance keeps its current source" assumes a current source that task.md does not mention.

**Concessions.**
- CT-3 (F-04) is right that USD should go only to rows positively classified as non-pilot. That is stronger than my "no default for unresolved rows".
- CT-2 is right that under A the batch job never fails and keeps receiving USD (F-01). Whether any of those orders are non-USD remains Unknown.
- CT-7 (F-06) is right to keep writing `metadata` until acceptance, as I also proposed.

**My own remedies, corrected.**
- F-03, P-staging (my L-3 fallback): it is costlier than I implied. Exposing `currency` at the end needs a rename or a second copy while writers are live, and writers would have to switch names. Treat it as a last resort, feasibility Unknown; the Finance commitment comes first.
- F-04, my gate G5: matching each row against the mapping is circular, because it checks the backfill against its own rule. It detects execution errors, not a wrong or incomplete mapping. The gate needs a pilot identity source independent of the currency key, or must state that correctness of classification is unverified.

## Registry check

F-01 to F-07 and F-09 to F-12 keep the meaning of my findings. One change requested:
- **F-08** joins two mechanisms with different consequences: replica lag (availability, staleness) and the backfill overwriting a live-written value or not being resumable (data correctness, from CT-10). Suggest splitting the second into **F-08a**, so that a lag-throttle check does not appear to cover it.

## New material finding

**N-L1 (suggest P2; basis Assumed, confidence Low, reachability Unknown).** If any path updates an existing order's currency or `metadata` after that row was filled (old instances during the rollout, task.md:10, or another job), the column becomes non-NULL but stale. A NULL count and a repeat NULL sweep cannot detect it. Check: include update paths in the writer inventory, and run the column/metadata comparison again after the last old writer is gone.

## Direction (unchanged)

B, amended: no default, explicit writer changes including the batch job, positive classification before USD, Finance commitment before the column is added, NOT NULL only after a measured, clean full batch cycle.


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
