# Moebot, Phase 3: gates and hardening (all Proposed, none executed)

- **Races must be forced:** hold both deliveries at a barrier just before the claim/apply. A test that only fires two requests can pass on the current code. Show G2-G4 cases failing on `task.md:12-22` before trusting a pass.
- **Rollback:** to stop processing after launch, answer non-2xx (never 200) and alert. There are at most 3 days (`task.md:28`) to restore or reconcile.
- **Adjudication:** no disagreement. One refinement to F-02: a same-id/different-content delivery gets 200 only after it is durably parked; otherwise non-2xx.

## Decision Gates (decision: enable live payments; all block; evidence: not executed)

| Gate (findings) | Method and acceptance criterion | Value / consequence of failure |
|---|---|---|
| G1 ledger contract (F-02, F-03, F-05, F-15) | Artifact inspection of ledger/db: permanent unique key on event id, written atomically with every credit and debit, untouched by cleanup; duplicate and rejection results documented | Decides whether the fix is buildable / double credit or lost payment |
| G2 signature (F-04, F-06, F-07) | Matrix A, all cells pass; static: HMAC over raw bytes, `compare_digest`, parse after verify | Genuine events accepted, forgeries refused / payments lost |
| G3 types and refunds (F-01, F-10) | Matrix B; business owner decides spent-balance and refund-first policy (open) | Money moves in the right direction / free balance |
| G4 applied once (F-02, F-03, F-05, F-12) | Matrix C | No observed duplicate or loss / unrecoverable spend |
| G5 provider semantics (F-14, F-10) | Written provider answer: id stable across retries; refund id differs from payment id; refund `amount_cents` is the refunded amount. A "no" reopens key design | Cheap / refunds dropped or wrong |
| G6 failure visibility (F-08, F-09, F-15) | Matrix D; named owner; alert drill; reconciliation by event id finds 1 injected missing and 1 injected duplicate entry. Alert thresholds and reconciliation interval: open | Recovery inside 3 days / silent loss |
| G7 release (F-04 ordering, F-11, F-13) | Artifact check: F-01 to F-04 fixes in one release; G2-G4 run on that version; provider sandbox delivery accepted by the deployed endpoint; live secret source confirmed without printing it | Tested version is shipped version / exposed money path |

**Matrix A (8 cells, 1 trial each; deterministic).** Correctly signed over raw bytes, expect 200 and one effect: A1 compact JSON; A2 raw non-ASCII; A3 Python-default format; A4 real provider sandbox delivery. Expect 401 and no effect: A5 one body byte changed; A6 header missing; A7 non-ASCII header; A8 malformed body with bad signature.

**Matrix B (8 cells, 1 trial each).** B1 succeeded: +amount, 200. B2 failed: no money, 200. B3 refund after success: -amount, 200. B4 that refund again: no further change, 200. B5 refund before success: the decided policy. B6 refund exceeding remaining balance: the decided policy. B7 unknown type: no money; parked and alerted, then 200. B8 parking write fails for unknown type: no money, non-2xx. B5/B6 stay blocked until decided; if reversal is deferred, each expects parked, owner alerted, then 200.

**Matrix C (8 faults x {succeeded, refunded} = 16 cells; 30 trials per cell, provisional; pass only if all 30 pass).** C1 concurrent copies, one process; C2 concurrent copies, two processes; C3 kill before ledger commit, redeliver; C4 kill after commit before response, redeliver; C5 ledger delayed 6 s, overlapping retry; C6 redeliver 25 h later, after cleanup; C7 redeliver 73 h later, after cleanup; C8 same id, different amount. Oracle per event id: exactly one ledger effect of the right sign and amount (C3 must not end at zero); redelivery ends 2xx (C8: alert, first amount unchanged). Success control: two distinct ids give two effects.

**Matrix D (4 cells, 1 trial each).** D1 ledger raises; D2 ledger returns rejection; D3 unknown account; D4 signed event missing `amount_cents`. Each expects no money, not marked applied, alert, and non-2xx (or durably parked, then 200).

## Later Hardening (non-blocking)
Body size cap, tested at limit and limit+1 (limit open); overlapping-secret rotation; fuzz the parser and field types; response-latency tracking against the 5 s deadline.

No new material findings.
