# Curlytron 1B (critique of Moebot)

## Challenges
- **M-1 (F-01): uphold, narrow one point.** "Clear on return" and "discard if clearing fails" do not protect a request that died or skipped the clear, so the load-bearing steps are: the connection provider returns no connection unless this request's set is confirmed, and an unset customer yields nothing. M-1's skipped-set and crash cases should be kept as the test of that.
- **M-2 (F-05): holding the exempt credentials in the job runner contains the bypass; it need not exist for every job.** Run any per-customer job as a loop through the same provider with no exemption, keeping the exempt account only for true cross-customer aggregates (job contents Unknown, so inspect first). First Principles: exemption is needed only where one query must span customers; SRP/DRY: jobs then use the one rule owner instead of their own filters.
- **M-2, startup check: a one-time check that the app account is not exempt misses a later grant or a new table.** Run the same assertion (account not exempt, every customer table ruled) in the weekly release, which is when both can change.
- **M-3 (F-03): accept the 34 h, but "new tooling" is not by itself a reason against A.** Parallel migration may be cheap (tool capability not stated); the stronger grounds are that A still needs fail-closed database selection (F-04) and 340 of everything to serve three prospects who are not current customers.
- **M-6/M-7 (F-08): a cap is not enough if dedicated databases are built as a second shape.** Make "shared or dedicated" one lookup inside the same provider, with identical schema and rules in both, so routing and customer-setting fail together and closed; effort is still Unknown.
- **M-8 (F-10): move the guard from a filter to the account.** Copy rows back under the non-exempt account with that customer set, so foreign rows are refused, instead of relying on a hand-written filter; this works only if rules restrict writes (F-07, Unknown).
- **Principle check: "one owner" is not yet true in M's design.** Jobs on an exempt account and the restore copy sit outside the checkout path; say so, or bring them inside it.

## On F-13
Keep at P1. An application-side refusal when no customer is set turns silent empty output into an error for any path using the provider; it does not catch exempt or non-provider paths, so also compare the four jobs' outputs on the copy before and after. Rollback by switching rules off returns to today's exposure, so it should be a named, logged decision (Proposed).

## New, compact
- **CU-10 | P2 | Assumed/Unknown:** rules enforce whatever customer was set, not that it is the signed-in user's. If a request parameter supplies the number, or ordinary query code can re-set it on the connection, rules do not help. Derive it only from the authenticated session, only in the provider; ask whether the database can stop it being changed mid-transaction.

## Registry check
My findings keep their meaning. Two items are not captured, neither changing a mechanism: CU-2's proposed removal of the exemption by looping per customer (a remedy for F-05), and CU-3's demand-side point that only three prospects, no current customer, want separate databases (a decision input for F-03). CU-7's one-month slack sits under F-09; add CU-7 to its aliases.
