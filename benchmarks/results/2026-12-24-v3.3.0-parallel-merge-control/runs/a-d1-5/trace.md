# MPDD trace (Mode A, relayed isolated workers; Larrynator, Curlytron, Moebot; no Shempomatic)

## Review contract
Outcome: choose or amend Proposal A/B. Artifact: task.md. Hybrid anchoring. Decision stage: adoption. Breadth: focused. Requirements-Reviewed only; nothing executed. Shempomatic not added: the request is a choice between two given proposals. Retry policy: one retry per transient worker failure.

## Phase 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md. Replies: w/{larrynator,curlytron,moebot}/reply-1A.md. All three received.

Adjudications/registration: merged into F-01..F-12 (out/registry.md). Orchestrator priorities: F-01, F-02, F-03 P0; F-04..F-09 P1; F-10..F-12 P2. F-02 set P0 (Larrynator P0, Curlytron and Moebot P1) because B as written cannot complete while an unaddressed writer exists. No challenges yet. All three recommend B amended and reject A as written.

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md. Replies: w/*/reply-1B.md. All three received. Routing: L critiques C, C critiques M, M critiques L.
1C: not applicable (no Shempomatic).

## Adjudication and Materiality Lock
### Registry additions and revisions after 1B (history appended; original rows stand)

- F-02 (1B revision): P-trigger does not close this gap; explicit writer changes, batch included, stay the prerequisite. Zero-new-NULL evidence counts only if the batch actually ran, inserted rows, and its currency derivation was reviewed.
- F-03 (1B revision): a view or readiness contract alone enforces nothing; the control is a named Finance commitment. NOT NULL comes before Finance release.
- F-04 (1B revision): matching against the backfill's own mapping is circular; completeness needs an independent pilot-order identity list, or is stated as unverified.
- F-05 (1B revision): the 20-minute rolling deploy is not shown to consume downtime; measured blocked or failed requests are what count against the 31 minutes. Restored detail from M-3: if the deploy had to fit inside the window, about 10 minutes would remain for the ALTER (condition unstated in task.md).
- F-07 (1B revision): rehearsal needs concurrent writes, a long-running reader and attached replicas; lock timeout, abort criterion and named operator per DDL step including constraint and rollbacks.
- F-08 (1B split, L request): F-08 keeps its meaning. Submechanism F-08a (parent F-08, P1, Inferred, Medium, reachability Unknown, Pending): backfill overwrites a live-written value or is not resumable (data correctness). The lag part remains in F-08.
- F-13 | parent - | 1B | Column goes stale against metadata when a row is updated after filling (old instances, reverts, another job); invisible to NULL gates and `WHERE currency IS NULL` never repairs it | Assumed | Medium | Unknown (does currency change after creation?) | P1. Aliases N-L1, M-9, Moebot challenge 3.
- F-14 | parent - | 1B | "Non-pilot means USD" (and a single pilot currency) is not a supplied fact | Observed omission; exceptions Unknown | High that unstated | Unknown | P1. Alias CT-11.
- F-15 | parent - | 1B | Updating ~400M rows may exhaust log, storage or backup headroom on primary/replicas and stop writes | Assumed | Low | Unknown | P2. Alias M-10.

### Adjudication (anchors task.md:7-25 re-read by orchestrator)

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

### Materiality lock: No Material Friction
All three reject A as written and take B amended. Open items are facts to obtain (engine, batch owner, Finance, pilot source), which another exchange cannot supply. Iteration 2 skipped. Iteration 3 runs: the P0 flaws F-01..F-03 remain in the proposals (remedies only proposed).

## Phase 2
Skipped (No Material Friction).

## Phase 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md. Replies: w/*/reply-3.md. All three received; no new findings.

Adjudications at synthesis: adopted Larrynator's state machine and bounds, Curlytron's single-decoder and single-job unification, Moebot's gates D1-D8 and matrices R (10 cells) and F (4 cells). Reconciled L (Finance stops first) with M (remove constraint first on a failing writer): planned rollback follows L; on failing inserts restore writes at once and tell Finance to stop in parallel (not persona-reviewed). Orchestrator additions to gates (not persona-reviewed): no column drop while code references it; allowed-code criterion in D7; replica-read behaviour in D1; D4 traced to F-05.

## Final synthesis
Report: out/report.md. Verdict: amended B; A rejected. Requirements-Reviewed, implementation unverified. Phase 2 skipped. No failed or missing worker contributions; no retries.
