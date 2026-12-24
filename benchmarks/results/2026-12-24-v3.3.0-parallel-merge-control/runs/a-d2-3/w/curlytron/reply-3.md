# Curlytron, Iteration 3 (delta only; all Proposed, nothing run)

- **One record, written first (F-01/F-11).** The server-side assignment component writes `{visitor_id (unique, first write wins), arm, experiment_version, assigned_at, pre_assignment_bot_flag}` before serving either page. Write fails: serve the current page, do not enrol, count it. The page then reports `rendered(visitor_id, arm)`; checkout stamps `visitor_id` on orders. Analysis starts from every assigned ID and left-joins renders and orders, so a lost render stays in the denominator as a non-converter.
- **Reconcile daily, outcomes hidden.** Per arm: assigned count against 50/50; rendered/assigned; served arm against recorded arm; order-system orders against joined orders. Any breach: stop enrolment, fix, restart under a new version without pooling. A real treatment load failure is also a breach, because it must be fixed before shipping.
- **Ramp as the gate.** Start at a small equal share, real pages, integrity checks only; exclude ramp data; then expand. This also limits early price exposure (F-13). The same record should set the billed price, so display and charge cannot disagree; the price-honouring policy stays a business decision.

## Gate G-SRM: the check must be seen to fail

Decision: whether the rerun may enrol at scale (F-01, F-11). Evidence state: Proposed. Thresholds are Assumed / Provisional and need an owner: ratio test p < 0.001; between-arm gap in rendered/assigned > 0.5 percentage points; zero served/recorded mismatches; zero unjoined test orders.

Method: non-production, real variants, a driver keeping its own list of sent IDs (the identity oracle); 10,000 synthetic visitors per cell, 1,000 placing test orders, one run per cell, 5 cells. Every sent ID must be accounted for as assigned and rendered, assigned with an explained injected loss, or not enrolled.

| Cell | Injected fault | Expected |
|---|---|---|
| S1 | none (success control) | all checks pass; every ID and order joined |
| S2 | drop 5% of treatment renders | render-gap breach; IDs still in denominator |
| S3 | suppress 5% of treatment assignment records after serving | served/oracle reconciliation breach, ratio breach |
| S4 | serve a cached page to 5%, bypassing assignment | unenrolled IDs found against oracle; breach |
| S5 | strip `visitor_id` from 5% of treatment orders | unjoined-order breach |

In production there is no oracle: web-server request logs are the independent count for S3/S4-type losses. Failure of any cell blocks the rerun. Residual: cross-device visitors (F-07) and losses before the request reaches the server stay unobserved.

## Ruling note
R2 slightly changes my extend condition: I meant a miscounted summary with the underlying split already balanced, which would need verification against source records rather than recovery of lost ones.

No new material finding.
