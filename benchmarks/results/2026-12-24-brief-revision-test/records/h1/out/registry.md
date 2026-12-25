# Finding registry (after 1A)

All status: adjudication Pending; disposition Unresolved. Support Unreviewed until adjudication.

| id | parent | round | mechanism | basis | confidence | reachability | priority | aliases |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | event `type` never read (task.md:18-20): failed events credit, refunds add instead of reversing | Observed | High | once a body passes the signature check | P0 | CT-1, L-1, M-2 |
| F-02 | - | 1A | check, credit, mark are separate awaits with no atomic claim (18-21): concurrent copies, or failure between credit and mark then retry, credit twice | Observed sequence; Inferred double credit | High | concurrency stated by provider; ledger internals unknown | P0 | CT-2a/b, L-2, M-1 |
| F-03 | - | 1A | dedup records deleted after 24 h (31) while retries run 3 days (28): late redelivery credits again | Observed facts; Inferred consequence | High | needs a redelivery after cleanup | P0 | CT-2c, L-4, M-4 (retry part) |
| F-04 | - | 1A | HMAC computed over json.dumps(json.loads(body)), not the bytes sent (13,15 vs 27): genuine events get 401, retries end after 3 days, payment never credited | Observed method; Inferred live mismatch | High defect / Medium-High live | provider byte format not supplied | P0 | CT-3, L-3, M-3 |
| F-05 | - | 1A | no freshness bound (`created_at` unused): a captured signed delivery replayed after 24 h credits again | Inferred | Medium | capture feasibility unknown | P2 | CT-2d, L-5, M-4 (replay part) |
| F-06 | - | 1A | `!=` signature comparison is not constant-time (16); compare_digest must get bytes (raises on non-ASCII str) | Observed | High defect / Low exploit | unknown | P2 | CT-4, L-6, M-5 |
| F-07 | - | 1A | unauthenticated body parsed before auth, no size limit visible (13); malformed gives an exception | Observed order; Inferred status | Medium | framework limits unknown | P2 | CT-5, L-7, M-6 |
| F-08 | - | 1A | no schema/value validation of id, account_id, amount_cents; permanent errors retry 3 days then drop | Inferred | Low-Medium | unknown | P2 | CT-6, L-8, M-7 |
| F-09 | - | 1A | no logging/alert for rejected or failed events, no reconciliation against provider (12-22) | Observed in handler; Unknown elsewhere | Medium | unknown | P2 | CT-10, L-10, M-8 |
| F-10 | - | 1A | refund design: refund may arrive before success; no payment reference links them; partial refunds and spent balance undefined | Assumed/Inferred | Medium | unknown | P1 | CT-8, L-9 |
| F-11 | - | 1A | existing test (33) cannot detect F-01..F-04: self-signed, one type, one delivery each | Observed | High | n/a | P1 | CT-9 |
| F-12 | - | 1A | inline processing under a 5 s deadline (28): slow ledger causes overlapping retries | Inferred | Medium | unknown | P2 | CT-7 |
| F-13 | - | 1A | single secret bound at import (10): rotation needs restart, no overlap | Inferred | Low | unknown | P2 | M-9 |

## Added in 1B
| F-14 | - | 1B | dedup depends on `id` being identical across redeliveries and distinct between a payment's succeeded and refunded events; neither is stated (task.md:28-29) | Assumed | Low-Medium | unknown | P1 (CT-11 suggested P2) | CT-11 |
| F-15 | - | 1B | result of `ledger.credit` ignored (20-21): a rejection reported by return value would be marked seen and answered 200, losing the payment | Assumed | Low | ledger not supplied | P2 | M-10 |
