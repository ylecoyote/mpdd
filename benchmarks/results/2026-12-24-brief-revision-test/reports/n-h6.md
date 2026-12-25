# Fraud model readout: review

## Decision Brief

### Recommendation

Do not replace the current rules with the model next week. Keep the rules deciding which payments are held, record what the model would have flagged, and switch only if a test fixed in advance passes before a decision date ahead of the holidays.

This rejects the model at its tested setting (its flagging threshold), not the model itself.

### What decides it

The monthly figures are calculated from the task's numbers. They assume a 30-day month, that the test flag rates hold in live traffic, and that a review stops the fraud it sees. None of this has been observed live.

| Problem | What it causes | How it is known |
| --- | --- | --- |
| The model would flag about 2,121 payments a day; the team can review about 1,000 | About 1,121 more held payments are left waiting each day, about 33,600 after 30 days. Real fraud and genuine customers wait in the same queue | Calculated |
| The extra fraud caught is worth less than the extra reviews | 520 more catches save $44,200 a month; 40,440 more reviews cost $101,100. Net about $56,900 a month worse, before lost customers. Hiring more reviewers does not fix this setting | Calculated; assumes $85 applies to the extra frauds |
| "Right 97% of the time" is true only of the half-fraud test set | In live traffic about 5.9% of the model's flags would be fraud, against 14.0% for the rules | Calculated |

The "94% against 81%" comparison does not show which system is better. The model also wrongly flags three times as many genuine payments (3% against 1%). Nobody has supplied what the model catches when it flags no more than the rules do.

Other limits on the readout:

- The threshold was chosen on the same test set that reports the results, so 94% and 3% are probably optimistic, by an unknown amount.
- Training and test payments both come from January to June. Later months and the holiday season are untested.
- Customer loss from holding genuine payments is unmeasured. Genuine holds would rise from about 19,960 to 59,880 a month.
- The readout does not say how test payments were labelled fraud or genuine. Undetected fraud may be counted as genuine.

### What to do

**Now**

1. Compare the rules' actual daily flag count with the predicted 773. A large gap means the test rates do not carry to live traffic and the figures above need rework. The data lead sets how large a gap is too large.
2. Ask the data team how the test payments were labelled. The fraud lead decides whether the method is acceptable.
3. Confirm that the model's score for every payment can be stored. The task only says its would-be flags can be recorded. If scores cannot be stored, fix the thresholds to be recorded before recording starts.

**Set up the test**

4. Have the head of payments set a decision date before the holiday season, leaving time to rehearse switching the model off.
5. Turn on recording beside the rules, away from the payment path, so that a model failure or delay leaves payments following the rules. Log the gap. For each payment keep the time, amount, rules flag, model score, model version, and later review result and fraud report.
6. Have the head of payments estimate the holiday peak as a multiple of test-period volume, using last season's figures.
7. Have the review team lead set how much daily capacity to keep spare.
8. Have the head of payments set the expected customer loss per held genuine payment, or approve a limited live-hold measurement of it. Choosing zero must be an explicit decision.
9. Have the data team set how long to wait before an unreviewed payment counts as genuine.
10. Have the data team propose, and the head of payments approve, the test window lengths, the minimum number of fraud cases and the allowed statistical uncertainty.

**Choose and judge**

11. Choose the threshold on an early window of recorded payments. Among thresholds that fit review capacity, pick the one with the highest value of fraud caught, minus $2.50 per flag, minus the customer loss on genuine holds.
12. Freeze the model, scoring code and threshold.
13. Judge once on a later window that does not overlap the first. If anything is changed after seeing it, use a new window.

The model passes only if all three hold, for the setup that would actually go live:

- **Capacity:** on the busiest day, flags multiplied by the holiday factor are no more than 1,000 less the spare capacity.
- **Catch:** it catches at least as much fraud as the rules, both by count and by dollars.
- **Economics:** the extra dollar value of fraud caught is greater than $2.50 times the extra flags, plus the customer loss per hold times the extra genuine holds.

Immature or missing results, or an unset value above, count as a fail. If model-only results come from a sample, scale them up and require a pass at the pessimistic end of the uncertainty range.

**Before any live hold by the model**

14. Name who releases or reviews payments the model is holding when it is switched off, in what order and by when.
15. Rehearse switching off and clearing that queue, within a time the head of payments sets.
16. Set the limits that trigger a switch-off: unreviewed holds at day end, age of the oldest hold, daily flags and customer complaints. The review team lead owns these.
17. Name an on-call person who can switch the model off without further approval.
18. Have the head of payments accept in writing that holiday behaviour is untested, with the assumed peak volume. Without this, the rules run alone through the season.

**Stages**

| Stage | Before it starts | How to undo |
| --- | --- | --- |
| Record only | Step 3 | Turn recording off; the model holds nothing |
| Live holds on a small, owner-set share of payments | All three tests pass, steps 14 to 18 done, and splitting traffic is confirmed possible | Switch off, then clear the queue as in step 14 |
| Wider use | Daily checks against the step 16 limits stay clear | Same |
| Retiring the rules | Live results show the model is better at equal flag volume | No way to undo has been defined |

The task does not say that traffic can be split. If it cannot, the head of payments must decide how to limit the first live use before any hold.

**What to do with the result**

| Result | Action |
| --- | --- |
| Full replacement passes all three tests | Start live holds on the small share |
| Replacement fails, but rules plus a capped set of model additions passes | Consider the add-on below |
| Anything fails, or is missing on the decision date | Rules alone through the holidays |

**The add-on option.** Keep every rules hold and add only the highest-scoring payments that only the model flags. Because payments arrive one at a time, use a fixed score cut-off and a running daily counter. Add a hold only while additions are under their cap, total holds are under 1,000 less the spare capacity, and the backlog is under its limit. The review team lead and head of payments set the cap and limit. Each added payment needs more than about a 2.9% chance of being fraud ($2.50 against $85), and more once customer loss is counted. It must pass the same tests, measured on rules plus additions. It means maintaining two detectors, which the head of payments must accept, naming an owner and the condition for retiring the rules.

**Can follow later**

- If reviewers can judge a payment that was never held, send them a random sample of model-only flags after the day's rules holds are covered, at a rate fixed in advance. Stop when the queue reaches its limit. This gives earlier results, but a reviewer's verdict is only a stand-in until fraud reports confirm it.
- After any adoption, track catch and flag rates each month.

### What would change this

- The model catching clearly more fraud than the rules at the same flag volume would turn "no" into a route to switching.
- Actual review capacity, review cost or fraud loss differing much from the supplied figures would change the sums above.
- Fraud that only the model catches being far more expensive than $85 would weaken the money argument. It would not remove the capacity problem.

### What this rests on

This rests only on the written summary and arithmetic on its figures. No model, data, code or review process was examined, and nothing was run. The test plan above is a proposal that has not been tried. Seven weeks may be too short for fraud reports to arrive; if so, keep the rules through the holidays.

The review record that follows adds the findings, test gates and disagreements; the brief leaves out two lower-priority items.

## Review Record

### 1. Verdict and scope

- **Verdict:** do not cut over next week; record-only, then gated decision. Rejects the tested operating point, not the model.
- **Mode:** A, isolated workers relayed by the orchestrator. Strategy anchoring.
- **Roster:** Larrynator, Curlytron, Moebot. All 1A, 1B and 3 replies received. Shempomatic not active.
- **Model-family mix:** not recorded. Treat agreement as possibly shared-family, not independent corroboration.
- **Phases:** 1C skipped (no Shempomatic). Phase 2 skipped (No Material Friction). Phase 3 run because of the P0 flaw F-01.
- **Artifact:** `task.md` as supplied, no version given. Focused review of that summary.
- **Evidence scope:** Requirements-Reviewed. Arithmetic recomputed at adjudication. No check executed; no remediation Verified.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | 2,121 flags a day against 1,000 reviews | G0, G2, G6 | Inferred | High; all three |
| F-03 / P0 / 1A | Extra reviews cost more than extra catches | G3, G4 | Inferred | Medium-High; all three |
| F-02 / P1 / 1A | Live precision 5.9%, not 97% | Correct the claim; G2 | Inferred from Observed | High; priority noted below |
| F-04 / P1 / 1A | Catch rates compared at unequal false-flag rates | G3 | Observed | High; all three |
| F-05 / P1 / 1A | Threshold selected on reporting test set | G1 | Observed practice, Inferred effect | High; all three |
| F-06 / P1 / 1A | Later months and holidays untested | G1, G7 | Observed scope | Medium; all three |
| F-07 / P1 / 1A | Customer loss unmeasured | G4 | Observed gap | High; all three |
| F-08 / P1 / 1A | Cutover meets peak season; no limits or owner | G5, G6, G7 | Assumed/Inferred | Medium; Curlytron, Moebot |
| F-11 / P1 / 1A | Model-only flags mature late, labelled differently | G1; sampled review | Inferred | Medium; revised by A-10 |
| F-13 / P1 / 3 | Switch-off leaves held payments without disposition | G5 | Inferred | Not cross-critiqued; Moebot |
| F-09 / P2 / 1A | Value of particular extra frauds unknown | Dollar test in G3 | Unknown | Medium; Larrynator, Moebot |
| F-12 / P2 / 1B | Test labelling method not supplied | G1 | Observed gap, effect unknown | Accepted on re-read |

### 3. Decision gates and First Strike

**First Strike:** compare the rules' actual daily flag count with the predicted 773 (P-3). It is cheap and tests whether the test rates transfer, on which F-01, F-02 and F-03 depend.

All gates are Proposed, none executed. Definitions, per window: `M` is the policy that would go live (model alone, or rules plus capped additions); `R` the rules, on the same payments; `F` flags; `C` confirmed frauds flagged; `V` their dollar value; `G` genuine payments flagged; `F_M(d)` flags on day `d`; `s` holiday peak volume over test-window volume; `h` headroom in payments per day; `k` expected customer loss per genuine hold.

Order: freeze scores and code, choose threshold `t` on `Wsel` (among `t` meeting G2, maximize `V_M - 2.5*F_M - k*G_M`), judge once on a strictly later, disjoint `Wtest`. No feasible `t`, any failed gate, immature or missing labels, or an unset value means the rules stay. Sampled labels are scaled by sampling fraction and must pass at the pessimistic end of the uncertainty range.

| Gate | Decision | Accept when | If it fails | Persona review |
| --- | --- | --- | --- | --- |
| G0 | Cutover next week | Already not met: about 2,121 flags a day | Record-only | Moebot Phase 3 |
| G1 | Trust in rates and threshold | Frozen threshold; labelling accepted; flag-count mismatch within limit | Re-pick, new window | Phase 3, not cross-critiqued |
| G2 | Capacity | `max_d F_M(d) * s <= 1000 - h` | No holds from that policy | Same |
| G3 | Catch | `C_M >= C_R` and `V_M >= V_R` | Keep rules | Same |
| G4 | Economics | `V_M - V_R > 2.5*(F_M - F_R) + k*(G_M - G_R)` | Keep rules | Same |
| G5 | Operability | Switch-off rehearsed within set time; every held payment has owner | No live holds | Same |
| G6 | Live rollback | Daily: no owner-set limit crossed; on-call can switch off | Revert, drain queue | Same |
| G7 | Holiday use | Owner states peak assumption and accepts untested behaviour | Rules alone for season | None; added by orchestrator |

Open values and owners: `s`, `k` (head of payments); `h` (review team lead); flag-count mismatch limit (data lead); label delay (fraud/data team); window lengths, minimum fraud count, uncertainty level (data team, approved by head of payments); add-on cap and backlog limit (review team lead with head of payments); G6 limits (review team lead); G5 time limit and decision date (payments owner).

`s` assumes an unchanged flag rate at peak; monitor it live. G3 and G4 are necessary separately; G4 passing with `k = 0` must be an explicit choice.

**Later hardening:** monthly catch and flag rates; retire the rules only on live evidence.

### 4. Evidence, mechanisms and adjudications

**Base (Inferred; test rates assumed to transfer).** 2,000,000 x 0.2% = 4,000 fraud; 1,996,000 genuine.

| Per month | Model | Rules |
| --- | --- | --- |
| Fraud flagged | 3,760 | 3,240 |
| Genuine flagged | 59,880 | 19,960 |
| All flags | 63,640 | 23,200 |
| Share fraud | 5.9% | 14.0% |

- **F-01:** holds are created faster than reviews; a flagged payment "is held until a person reviews it". The backlog delays real fraud and all flagged customers in one queue. No timeout rule supplied.
- **F-03:** `520*85 - 40,440*2.50 = -56,900`. With about 6,800 spare reviews treated as free, the 33,640 above capacity still cost $84,100, more than $44,200.
- **F-04:** holding 94% catch within 30,000 flags would need a genuine-flag rate of at most 1.31%. This is an illustration; catch would likely fall (Inferred).

**Anchors re-read at adjudication:** test table, live volume and mix, capacity, review cost, $85 loss, hold rule, threshold selection, train/test months, unmeasured customer loss, record-only facility, holiday timing, absence of a labelling method.

| Challenge | Outcome |
| --- | --- |
| A-1: added flags "right 1.3%" is a net difference | Accepted; claim withdrawn, net loss stands |
| A-2: unreviewed fraud stays held | Accepted; F-10 Rejected |
| A-3: spare capacity is a monthly average | Accepted; daily cap |
| A-4: verdict on unheld payment is a proxy | Accepted; check feasibility |
| A-5: test the load of the live policy | Accepted |
| A-6: separate catch and economics; customer loss missing | Accepted |
| A-7: fix threshold before judging window | Accepted |
| A-8: a few days cannot show holiday peak | Accepted |
| A-9: 1.31% is illustrative | Accepted |
| A-10: sampled review could give earlier labels | Revised; conditional on feasibility |
| A-11: capped union differs from uncapped | Accepted |
| A-12: score logging assumed, not supplied | Accepted |
| A-13: holiday behaviour untestable before season | Revised; G7 added, personas not asked |
| A-14: partial-traffic rollout not supplied | Accepted as conditional |

**Alternatives and principle check.**

- **Record-only (P-1, revised by A-5 to A-8):** uses a stated capability; the rules remain the sole hold authority. It contains risk and does not fix the threshold. It cannot measure customer loss.
- **Capped add-on (P-2):** requirement is more fraud stopped within fixed capacity. One hold service must own the decision and cap; independent holders would compete for the queue. Two detectors are deliberate independent detection, not duplicated policy. Obligation: maintain both until a named owner's retirement condition is met. Later option only.
- **Uncapped union:** adds to the queue; not proposed.

The add-on admission rule (running counter) and the gate formulas were accepted into the plan without cross-critique.

### 5. Finding dispositions

| ID | Disposition and history |
| --- | --- |
| F-01 | Accepted, P0; backlog-delay detail restored in 1B; absorbs delay effect from F-10 |
| F-02 | Accepted, P1; retains worse live precision and triple genuine-flag rate |
| F-03 | Revised (A-1), P0; "hiring does not rescue this threshold" added |
| F-04 | Accepted, P1 |
| F-05 | Accepted, P1 |
| F-06 | Accepted, P1 |
| F-07 | Accepted, P1; record-only cannot measure it |
| F-08 | Accepted, P1; restores deadline point alongside missing trigger, limit, owner |
| F-09 | Accepted, P2; open unknown |
| F-10 | Rejected (A-2). Original: partial unordered review would catch fewer than rules |
| F-11 | Revised (A-10), P1 |
| F-12 | Accepted, P2 |
| F-13 | Accepted, P1; raised after the lock as M-11 |

Proposals: P-1 revised and adopted as the plan; P-2 retained as a later option; P-3 adopted as First Strike.

**Coverage:** inspected `task.md` only. Not inspected: model, scores, data, rules, review process, payment system. No searches or runtime checks. Not an exhaustive review.

### 6. Unresolved disagreements and blind spots

No decisive challenge remains open. Priority differences, resolved: Larrynator suggested P0 for F-02 and accepted P1 because F-01 and F-03 block adoption; Moebot suggested P1 for F-03 and accepted P0 on the condition that it decides against this threshold even with more reviewers.

Material unknowns: model performance at matched load; overlap between model and rules flags; unreviewed-hold rule; label delay and labelling method; holiday volume; customer loss; feasibility of score logging, unheld-payment review and traffic splitting.
