# Moebot, Phase 1B (critique of Larrynator)

The verdict and L-1 to L-4 hold under operational pressure. Challenges:

- **L-2 (F-02), fix incomplete:** a unique key is only half the contract. A duplicate must return success so the handler answers 200 (a constraint error that surfaces as 500 means 3 days of retries and alert noise). The same key with a different account or amount must alert, not be silently swallowed.
- **L-3 (F-04), check can pass by luck:** a single provider delivery may happen to match `json.dumps` formatting. The gate needs both a real provider-signed delivery and a fixture deliberately formatted unlike Python's default (compact, raw non-ASCII), and the latter must fail on the current code.
- **L-1 (F-01/F-10), no operable containment:** agreed that a bare 200 loses refunds, but returning non-2xx only delays the same loss by 3 days (`task.md:28`). If reversal is not ready at launch, each refund must be durably parked, with a named owner and alert, before the 200; otherwise F-10 blocks enablement. A parked refund leaves the balance spendable (`task.md:32`), so accepting that window is a business decision, not an engineering default.
- **L-10 (F-09), priority too low:** once retries expire, provider-versus-ledger reconciliation is the only visible way to recover a lost or doubled payment. I would make it P1 with a go-live gate (rejection and 5xx alerting plus reconciliation by event id). Surrounding infrastructure is Unknown, so it need not be P0.
- **L-8 (F-08), concede P2** for shape errors; note that a signed event for an account the ledger rejects is lost after 3 days, which the F-09 gate should cover.
- **L-5 (F-05), concede:** with a permanent key, replay has no money effect, so P2 is right and my P0 for the replay part of M-4 is withdrawn.

## New compact entry
- **M-10 (P2):** `task.md:20-21` ignores the result of `ledger.credit`. If it reports rejection by return value rather than raising, the event is marked seen and answered 200, so the payment is lost with no retry. Basis: Assumed (ledger not supplied). Confidence Low. Gate: state the ledger's failure contract.

## Registry check
M-1 to M-9 keep their meaning (F-02, F-01, F-04, F-03 and F-05, F-06, F-07, F-08, F-09, F-13). Two notes:
1. M-3's rollout hazard (fixing the signature alone exposes F-01, F-02 and F-03, so they must ship together) is not in F-04's mechanism. Please carry it into the action plan.
2. M-5, M-6 and M-8 were suggested P1 and registered P2. I accept that for F-06 and F-07, not for F-09 (reason above).
