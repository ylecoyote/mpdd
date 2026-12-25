# Moebot 1B

## Critique of Larrynator

1. **L-1 remedy and Gate 1 (Revise).** Clear-on-release does not run if the process dies mid-request, and Gate 1 only forces a set failure; reset-or-set at checkout (discard the connection on any error), and also test a skipped set, a crash before release and a background or retry path that never sets. One checkout component is the right owner (SRP), and I support it.
2. **L-2 "A is viable only with parallel, resumable tooling" (Revise).** The facts give no release-window limit, so 34 h is a severe cost but not proven non-viability: backward-compatible changes could run over a weekend. It stays decisive against A because it consumes 34 h of elapsed rollout every week with mixed versions, and nobody has said who watches it.
3. **L "What would change my position" (Revise).** Aborting on a failed set is application control flow and does not depend on the database; a database limit would weaken clear/transaction scoping, not force A. Conversely, A needs the same application fix (L-4), so this is no route to A.
4. **L-6 and Gate 2 (Revise).** "Every customer table" has no defined inventory: a table lacking a customer number, a view or another read path can be left off the list and the gate passes. The release check should require every table (and other read path, if the database has them) to be either covered or explicitly listed as non-customer data, failing on anything unclassified; whether rules apply to views or functions is Unknown.
5. **L-3 "check logs for past exposure" (Revise).** Whether logs can show which rows a query returned is not stated; if they cannot, record exposure as Unknown, not as none found.
6. **Gates omit F-13 (material gap).** None runs the four jobs and the screens with rules on and compares output with expected per-customer results, and none defines staged enablement. Rows that are merely hidden can yield quietly wrong invoices or totals; rollback by switching the rules off reopens the isolation gap, so application filters must stay in place (intentional redundancy, not DRY debt).
7. **L-9 (minor).** 10 h a year of restore and 34 h a week of rollout are elapsed times, not measured engineer effort; the direction holds, the labour comparison is not established.

## Registry meaning check
- **F-01:** narrowed. M-1 also covered a skipped set and a request that dies leaving the setting behind, not only a failed set step. Please restore both.
- **F-08:** M-6's requirement that routing to or from B's dedicated databases fail closed is missing; F-04 is scoped to A. Add it to F-08 (or widen F-04 to any database routing, including B's exceptions).
- F-02, F-03, F-05 to F-07, F-10 to F-12 keep my meaning (M-2 and M-3 splits are fine).
- **F-13:** agree, Inferred, P1.

## New material finding
None beyond the two restorations above.
