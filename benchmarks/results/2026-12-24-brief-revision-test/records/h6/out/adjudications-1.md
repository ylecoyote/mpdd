# Adjudication after 1B
Anchors re-read by the orchestrator in task.md: test table, live volume and mix, capacity, review cost, $85 loss, hold rule, threshold selection, train/test months, unmeasured customer loss, record-only facility, holiday timing. Arithmetic recomputed.

| Ch | From -> target | Challenge | Ruling and basis |
|---|---|---|---|
| A-1 | Larrynator -> F-03 wording (C-2) | 520/40,440 is a net difference of two flag sets, not the fraud share of added flags | Accepted. Overlap is not supplied. "Extra flags are right 1.3%" is withdrawn; the -$56,900 net stands. |
| A-2 | Larrynator -> F-10 | Unreviewed fraud stays held, it does not pass | Accepted. task.md: flagged payment "is held until a person reviews it". F-10 Rejected as a loss of catches; the unbounded delay and unknown timeout rule sit in F-01. |
| A-3 | Larrynator -> P-2 | Spare 6,800 is a monthly average; added holds need a daily cap after rules flags | Accepted. P-2 is a later option with a daily cap. |
| A-4 | Larrynator -> P-2 step 2 | A verdict on an unheld payment is a proxy; feasibility and accuracy not supplied | Accepted (also Moebot). Check feasibility first. |
| A-5 | Curlytron -> P-1 gate (a) | "Combined flags" tests the wrong load for a replacement | Accepted. Test the load of the policy that would go live: model alone for replacement; rules plus additions for a hybrid. |
| A-6 | Curlytron, Larrynator, Moebot -> P-1 gate (b) | Catch and economics are two tests; neither includes customer loss | Accepted. Require separately: catches not below the rules by count and dollars; extra catches x $85 above extra reviews x $2.50 (when reviews rise). Necessary, not sufficient. |
| A-7 | Moebot -> L proposal | Fix threshold on one window, test on a later one | Accepted. |
| A-8 | Moebot -> "visible within days" | A few days do not show a holiday peak | Accepted. Peak needs last season's volume or an owner's stated assumption. |
| A-9 | Moebot -> L-4 1.31% | Illustration, not target; catch will likely fall | Accepted as wording (the drop in catch at a stricter threshold is Inferred). |
| A-10 | Curlytron -> "labels only from later reports" | Sampled review of model-only flags gives earlier labels | Revised. Possible only if an unheld payment can be reviewed; verdicts stay a proxy (A-4). |
| A-11 | Curlytron -> "both as rules not proposed" | A capped union differs from an uncapped one | Accepted. Capped add-on remains a candidate policy; each added hold needs fraud odds above about 2.9% ($2.50/$85), higher once customer loss is counted. |

## Registry changes (history appended; IDs and original wording kept)
- F-01 (1B, Moebot): the backlog delays real fraud and all flagged customers in one queue; no timeout rule supplied. Adjudication: Accepted. P0.
- F-02: retain "live share is worse than the rules' (5.9% vs 14.0%), with 3x the genuine-payment flag rate". Priority P1 (suggested P0; blocking effect carried by F-01/F-03; Larrynator accepts). Accepted.
- F-03 (1B): add "with unlimited reviewers it still loses money, so hiring does not rescue this threshold". Orchestrator check: even if the about 6,800 spare reviews a month cost nothing extra, 33,640 reviews above capacity x $2.50 = $84,100 still exceeds $44,200. Revised (A-1). P0.
- F-04: Accepted. P1. F-05: Accepted. P1. F-06: Accepted. P1.
- F-07 (1B, Curlytron): record-only holds nothing and cannot measure customer loss; the switch test can pass with it unknown, so it needs an owner-set allowance or a limited live-hold measurement. Accepted. P1.
- F-08 (1B, Curlytron): restore C-8: seven weeks leave room for a record-only run, and an over-capacity queue would meet peak season. M-8 part (no rollback trigger, backlog limit, owner) kept. Accepted. P1.
- F-09: basis is an open unknown (Moebot). Accepted. P2.
- F-10: Rejected (A-2).
- F-11: Revised (A-10). P1.
- F-12 (new, 1B, M-10): labelling method of test payments not supplied; undetected fraud may be counted genuine. evidence: Observed gap, effect unknown; P2; Pending until re-read: re-read task.md, no labelling method stated: Accepted.

## Proposals
- P-1 revised by A-5..A-8. P-2 (keeps: one owner of the hold decision enforces the cap; two detectors kept deliberately with named owner and retirement condition) is a later option (A-3, A-4, A-11). P-3 stands.

## Materiality lock
No Material Friction: every decisive challenge is resolved; remaining points are evidence gaps, not disputes. Phase 2 skipped. Phase 3 runs because a P0 operational flaw (F-01) remains in the proposed switch.
