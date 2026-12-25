# Moebot Phase 3: checks and rollout gates (all Proposed, none executed)

## New remediation detail
- **Rollback must drain, not only stop.** Turning model holds off leaves the already held model-only payments in the queue. Before any live hold, name who releases or reviews them, in what order, and by when.
- **Put a decision date before the holidays.** The payments owner sets it, with time to rehearse switch-off. If any of G1 to G5 is unmet or unreadable on that date, the rules stay alone through the season. Missing data counts as unmet.
- **Start small.** Any first live use applies to an owner-set share of traffic, with rules deciding the rest, and widens only while G6 stays clear.

## Decision gates
| ID | Decision affected | Method | Accept when | Evidence status | If it fails |
|---|---|---|---|---|---|
| G0 | Cutover next week | Supplied figures | Not met: about 2,121 flags a day against 1,000 | Inferred | No switch; start record-only |
| G1 | Trust in rates and threshold | Fix model and threshold on one window; judge once on later payments. Ask how labels were made. Compare rules' actual daily flags with 773 | Threshold unchanged during judging; labelling method acceptable to fraud lead; allowed mismatch with 773 and label-maturity period: open (data lead) | Proposed | Re-pick and use a new window |
| G2 | Capacity | Daily flags of the policy that would go live (model alone, or rules plus capped additions) | Peak day, including holiday estimate, at or under 1,000 less headroom. Estimate and headroom: open (review lead, payments head) | Proposed | No holds from that policy |
| G3 | Catch | Same later window, same labelling for both, at no more than the capacity in G2 | Catches not below rules by count and by dollars | Proposed | Keep rules |
| G4 | Economics | Extra catches x measured dollar value against extra reviews x $2.50, plus customer-loss allowance | Value exceeds cost. Allowance: open (payments head with finance) | Proposed | Keep rules |
| G5 | Operability | Rehearse switch-off and queue drain | Rules alone decide again within an owner-set time; every held payment has an owner | Proposed | No live holds |
| G6 | Live rollback | Check at least daily: unreviewed holds at day end, age of oldest hold, daily flags, customer complaints about holds | Trigger on any owner-set limit crossed (open: review lead). A named on-call person can switch off without further approval | Proposed | Revert to rules, drain queue |

## Later hardening
Track catch and flag rate by month after any adoption; retire the rules only on live evidence.

## New compact entry
- **M-11** (Inferred from the hold rule; suggest P1): no disposition is stated for payments already held when the model is switched off, so reverting does not clear the harm. Basis: "A flagged payment is held until a person reviews it".
