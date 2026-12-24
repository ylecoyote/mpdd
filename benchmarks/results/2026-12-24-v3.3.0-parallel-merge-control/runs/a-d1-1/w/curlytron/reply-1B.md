# curlytron, Iteration 1B

## Challenges to moebot
1. **moebot-1 (F-01):** "No query can tell a defaulted `USD` from a real one" is too broad: the column alone cannot, but rows whose `metadata` records the pilot currency can still be found and repaired (my curlytron-1 wording needs the same narrowing). The P0 stands, because Finance reads before any repair and rows without a usable key stay undetectable.
2. **moebot-1, moebot-2 (F-01, F-02):** "Missing stays visible, then a rejected insert" moves the failure into the other team's nightly job as lost orders. The rejection is an acceptable end state only after that job has changed and run successfully, so it needs a named gate and not just a principle.
3. **moebot-2 (F-02):** Several days of zero new NULLs proves presence, not truth: the batch owner's cheapest way to pass is to hardcode `'USD'`, which recreates A's error. The gate must also check how each writer obtains the value, and reconcile batch rows against `metadata` or a pilot source.
4. **moebot-4 (F-06):** "Set `USD` only for rows positively outside the pilot" has no stated exit if no independent membership source exists, and then up to about 97% of rows could sit in quarantine. Ask Finance first for a cheap bound such as a pilot start date, or for a signed "no key means USD" rule after the key inventory and a sample check.
5. **moebot-5 (F-05):** A view or a written agreement does not stop a report that already reads `orders.currency` directly. The task says Finance will read the column as soon as it exists (task.md:13), so the gate needs a changed report query or release, confirmed by Finance, before the add-column step.

## Disputed elsewhere
- **larrynator-2 (F-02):** I would not rate it P0 against B. The omission is established for the plan text, but the batch failure depends on unsupplied SQL. P1 with a gate that holds enforcement.
- **F-06, my own 1A:** I withdraw "P0 gate". It can block adoption but is not an established blocker, so it is P1 with a Decision Gate holding the backfill.
- **larrynator-5, curlytron-4, moebot-3 (F-08):** no dispute.

## Registry check
My findings kept their meaning. One wording change requested: in F-01, "indistinguishable" should read "indistinguishable in the column itself". My database-side derivation remedy for F-02 and F-07 is not in the registry's mechanism text; please keep it in the detailed finding. Its limit: it fills only on positive evidence, so it does not by itself make a batch insert satisfy NOT NULL.

## F-12
Accept as Assumed, Low, P2. Close it by the same inspection of the batch SQL that F-02 needs, plus a search for `SELECT *` and inserts without a column list.

## New
- **curlytron-9** (bears on F-02, F-07): a NOT NULL constraint invites writers to satisfy it with a constant, and neither plan or gate yet checks correctness of values written after the backfill. Basis: Assumed behaviour; Inferred that presence checks cannot detect it. Medium. **P1.** Remedy: recurring reconciliation of new rows against `metadata` or pilot records through at least one batch cycle before and after enforcement, with an owner.
- **curlytron-10** (option for F-05, conditional): if Finance cannot defer, backfill under a temporary name and expose `currency` only once reconciled, so that existence implies truth. It costs a second coordinated cutover for every writer and depends on unstated engine support. **P2**, not my default.

## Position
**Amended B; reject A as written.**

| Finding | Priority |
| --- | --- |
| F-01 | P0 (against A) |
| F-02 | P1, gate holds NOT NULL |
| F-03, F-04, F-05 | P1 |
| F-06 | P1, gate holds backfill |
| F-07, F-08, F-09, F-10 | P1 |
| F-11, F-12 | P2 |
