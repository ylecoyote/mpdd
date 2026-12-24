## Adjudications after 1B (orchestrator re-read task.md:7-16 and recomputed the figures)

- A-1 (curlytron->moebot, moebot->larrynator; F-01): an A/A cannot reproduce loss caused by the new page. Accepted. Replace with server-side assignment record written before render, analysis of all assigned visitors, and split monitoring in the real A/B by device and day. Platform support is unknown.
- A-2 (larrynator->curlytron; F-05): revenue per visitor / conversion = revenue / buyers, so losing only non-buyers cannot produce the -8% (same denominators assumed). Accepted. F-05 needs its own check; it also assumes one first purchase per converter. Whether the annual price changed is not stated.
- A-3 (larrynator->curlytron; F-04): a fixed cash window still favours up-front annual billing. Accepted. Assessment (First Principles: the requirement is net value per assigned visitor; SRP: finance owns the value definition; DRY: one written metric definition used for sizing, analysis and ruling): a single metric is kept, but it must carry a stated retention and annual-renewal assumption.
- A-4 (larrynator, moebot; F-06): revenue sizing needs buyer-level variance, and an inconclusive interval needs a predeclared action. Accepted (also F-13).
- A-5 (larrynator->curlytron; F-01): re-analysis needs an assignment record independent of render and event logging; none is described. Accepted.
- A-6 (curlytron->moebot; F-04): fix the follow-up window per visitor from assignment, not as a calendar cutoff. Accepted. Length stays an open finance decision (35 days sees one renewal, 65 two).
- A-7 (curlytron->moebot; F-02): a sequential method chosen after day 9 does not make the old data confirmatory. Accepted. No "extend" route; repaired counts only re-describe the old data.
- A-8 (curlytron->moebot; F-06): flat conversion alone is not a drop reason when net revenue is primary. Accepted.
- A-9 (curlytron->moebot; F-08): a third arm (annual-first, current price) is optional. Accepted as optional only: about 125,000 per arm in 28 days, about 60% power for a 5% conversion lift against about 77% with two arms. The package can be decided without attribution (qualifier restored to F-08).
- A-10 (moebot->larrynator; F-02): 101,000 per arm is sized on the suspect +7.1%. Accepted: enrol at least 28 days (about 187,000 per arm; about 77% power for a 5% relative conversion lift, corrected from "about 80%"). Revenue power unknown.
- A-11 (moebot->larrynator; F-04/F-11): follow-up needs two billed prices with an owner; a decision lands weeks after enrolment closes. Accepted as a capacity gate.
- Registration corrections (all accepted): F-03 adds that the headline p=0.03 does not meet 0.05/12 = 0.0042 unless conversion was predeclared primary (not stated). F-11 adds that renewal harm would surface a billing cycle or more after rollout, leaving two price cohorts on rollback. F-10 adds that a rerun may re-enrol visitors who already saw a price. F-04 priority stays P1 with its gate (curlytron accepted this conditionally).

## Late findings
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-12 | - | 1B | No described linkage from renewals/refunds back to the assigned arm; differential linkage loss would bias net revenue (alias n1) | Assumed gap | Medium | Unknown | P1 | Pending; Unresolved |
| F-13 | - | 1B | No owner, margin or default action for an inconclusive result (alias m9) | Inferred | Medium | Not applicable | P1 | Pending; Unresolved |
| F-14 | - | 1B | Day-9 buyers could be watched through first renewal for early churn/refunds; directional only (alias m10) | Assumed | Low | Unknown | P2 | Pending; Unresolved |

## Materiality Lock
No Material Friction. All three recommend Rerun; the 1B challenges refine the rerun design and were resolved above; the remaining unknowns are business thresholds and facts not in the summary, which more debate cannot supply. No locked issues, Iteration 2 skipped. 1C skipped (no Shempomatic). Iteration 3 runs because F-01 and F-02 remain unresolved P0 operational flaws in the measurement.
