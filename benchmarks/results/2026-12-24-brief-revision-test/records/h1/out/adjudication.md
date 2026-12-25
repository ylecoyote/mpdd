# Adjudication and Materiality Lock (after 1B)

Anchors re-read by orchestrator: task.md:10, 13-22, 27-34. Support for F-01 to F-15: Source-Checked (not executed).

Principle check for the fix to F-02/F-03 (before ruling): First Principles: the invariant is "one money effect per event id"; a permanent unique key written atomically with the balance change eliminates the class, a lock or reordered mark only narrows it. SRP: the ledger owns the balance, so it owns applied-once. DRY: today the rule is split across event_seen, mark_seen and the cleanup job; it moves to one constraint. Cost: needs ledger support that is not supplied.

- F-01 Accepted. No challenge.
- F-02 Revised (fix contract): duplicate returns success (200); same id with different account/amount/type alerts; the key covers every money effect, including refund debits; a shared-DB transaction is safe only if its dedup row is never cleaned up.
- F-03 Accepted. Closed by the same permanent key.
- F-04 Accepted. Gate revised: a real provider delivery AND a fixture formatted unlike Python's default that fails on current code; changing json.dumps separators is not an acceptable fix. Fixing F-04 alone exposes F-01/02/03: ship together (bodies matching json.dumps output reach them today).
- F-05 Revised: repeat credit is open only on current code; with the permanent key replay has no money effect. P2.
- F-06, F-07, F-08 Accepted at P2.
- F-09 Revised: priority P2 -> P1, go-live gate (rejection/5xx alerting, reconciliation by event id). Reconciliation detects and repairs; it is not containment.
- F-10 Revised: a missing payment reference limits matching/audit, it does not block a balance debit; assumption that refund amount_cents is the refunded amount is unstated. Open: policy for spent balance and refund-before-success. Until reversal is ready, answer a refund 200 only after it is durably parked with an owner and alert; accepting a spendable-balance window is a business decision.
- F-11, F-12, F-13 Accepted.
- F-14 Accepted as an open question (P1, provider gate). F-15 Accepted as ledger-contract gate (P2).
- Unknown types: 200 only after durably parked; otherwise non-2xx and alert.

## Materiality Lock
No Material Friction: after 1B the three personas converge on mechanisms and fix direction; the open items (ledger capability, refund policy, provider id semantics) need facts from outside, not more debate. Iteration 2 skipped. Iteration 3 runs (comprehensive security review).
