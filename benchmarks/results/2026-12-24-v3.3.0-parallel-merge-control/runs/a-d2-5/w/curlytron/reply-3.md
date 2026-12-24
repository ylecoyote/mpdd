# curlytron 3: one assignment stamp for F-01, F-12, F-04 (Proposed)

**Assumes (not shown in task.md):** a server-side or edge point that picks the page before render and can write durably; billing that keeps write-once metadata on the customer or subscription and links renewals and refunds to it.

```text
assign(visitor_id):                       # before render, both arms identical
  row = ledger.get_or_insert(visitor_id, random arm, assigned_at, device, eligible)
  write fails -> serve current page, no record, count the failure
checkout: billing.metadata[visitor_id, arm] = row   # server-set, write-once
value(row) = charges - refunds joined to row,
             charge time in [assigned_at, assigned_at + W]; no charges = 0
read on: last assigned_at + W + refund lag
```

- **Stamp, don't join later:** renewals and refunds inherit the arm inside billing, so no analytics-event join exists to lose (F-12). Analyze every eligible ledger row; set eligibility only from pre-render fields.
- **Failure response:** engineering owns ledger and alarm. Pause enrolment on a split alarm (p < 0.001, Provisional) or on any test-price charge without a stamp. Render beacons by arm and device are diagnostic only, never a filter. Trace test purchase, renewal (billing test clock, if available) and refund in both arms before launch.
- **Ownership:** ledger is the sole authority for arm (billing holds a read-only copy); billing for money; finance for `W` and the value formula (A-3). First Principles: net value per assigned visitor. No new metrics pipeline.

**Residual:** one person on two devices can still get two IDs (F-10); report conflicting-arm accounts, do not reassign them. Refund lag and `W` are open.

**Adjudications:** no dissent. **New material findings:** none.
