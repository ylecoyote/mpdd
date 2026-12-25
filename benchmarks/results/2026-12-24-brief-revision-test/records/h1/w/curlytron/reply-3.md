# Curlytron Phase 3: remediation delta (Proposed, not applied or executed)

No disagreement with the adjudication. No new findings.

- **One home per event, so no cross-database transaction.** Money events live only in the ledger, under its permanent unique `event_id`. Parked events (refund until policy exists, unknown type) live only in a `parked` table in `db`, insert-if-absent, never cleaned. `event_seen`, `mark_seen` and the cleanup leave this path, shared database or not.
- **One ledger operation for credit and reversal.** `apply` atomically inserts `(event_id, type, account_id, amount_cents)` and the signed balance change, returning `APPLIED`, `DUPLICATE` (all fields equal) or `CONFLICT`. Because `type` is compared, a refund reusing a payment's id (F-14) surfaces as a conflict instead of a silent drop. A ledger unable to do this blocks enablement; handler-side marking cannot replace it.
- **Parked is a work item, not a sink.** Its owner resolves a parked refund through the same `apply`, then marks the row resolved, so a crash between the two repeats harmlessly.

```python
raw = await request.body()                       # verify raw bytes, then parse
if type == "payment.succeeded":
    r = await ledger.apply(id, type, account, +amount)
elif type == "payment.failed":
    return 200                                   # no money effect; log it
else:                                            # refund (until policy), unknown
    await db.park(id, raw); alert(); return 200  # park raises -> non-2xx
if r in ("APPLIED", "DUPLICATE"):
    return 200
alert(); return 409                              # CONFLICT; any error/timeout -> non-2xx
```

Gates:

| Case | Expected |
|---|---|
| timeout after `apply` commits, then redelivery | 200, one credit |
| same id, different amount or type | non-2xx, alert, balance unchanged |
| `park` fails | non-2xx |
| parked event delivered twice | one row |
| crash between refund `apply` and resolve, rerun | one debit |
