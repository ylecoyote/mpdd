# Decision Brief

## Recommendation
Do not replace the current fraud rules next week. Keep the rules deciding which payments are held, record what the new model would have flagged without holding anything for it, and switch only if it then passes the checks below. This rejects the model **at its tested setting**, not the model itself.

## What decides it
The monthly figures assume 30 review days and that the test's flag rates hold on live traffic (about 4,000 fraudulent and 1,996,000 genuine payments a month).

| Problem | What it causes | How it is known |
| --- | --- | --- |
| The model would flag about 63,640 payments a month, about 2,120 a day, against a capacity of about 1,000. The rules would flag about 770 a day. | About 1,120 more held payments each day than can be reviewed, about 33,600 after 30 days. Genuine customers and real fraud wait in the same queue. | Calculated |
| It catches about 520 more frauds a month (worth about $44,200) but needs about 40,440 more reviews (about $101,100). | About $56,900 a month worse, before any lost customers. Hiring reviewers does not fix this. Even if today's spare review time cost nothing, the reviews beyond capacity alone would cost about $84,100. | Calculated; assumes a review stops the fraud and $85 applies to the extra catches |
| "Right 97% of the time" comes from a test that was half fraud. Live traffic is about 0.2% fraud. | About 6% of the model's flags would be fraud, so about 16 of every 17 held payments would be genuine. The rules would be at about 14%. Genuine payments held would rise from about 19,960 to 59,880 a month. | Calculated |
| 94% against 81% compares different strictness: the model wrongly flags 3% of genuine payments, the rules 1%. | It is unknown which is better at the same review workload. | Given |
| The threshold was chosen on the same test payments that report the result, all from January to June. | 94% and 3% are probably flattering, by an unknown amount. Later months and the holidays are untested. | Method given; effect reasoned, not measured |

## What to do
None of this has been run.

**Now**
1. Compare the rules' actual daily flag count with the predicted 770. If they differ widely, redo the figures above before relying on them. The data lead sets how large a difference matters.
2. Ask the data team how test payments were labelled as fraud or genuine. The fraud lead must accept the method, because undetected fraud counted as genuine could tilt the comparison.
3. Confirm that the system can store the model's score for each payment, not only flag or no flag. The supplied facts promise only the flags. Without scores, fix the stricter threshold before recording starts.

**Set these values before the judging period starts**
4. Head of payments: estimate holiday peak daily volume from last season.
5. Review team lead: set the spare capacity to keep free below 1,000 a day.
6. Head of payments with finance: set an expected customer loss per genuine payment held. Choosing zero must be explicit.
7. Data team: set how long to wait before a payment with no fraud report counts as genuine.
8. Data team, approved by head of payments: set the length of the two recording periods, the minimum number of frauds, and the required statistical certainty.

**Record and test**
9. Record the model beside the rules, holding only what the rules hold. If the model fails or lags, payments follow the rules and the gap is logged.
10. Check whether a reviewer can judge a payment that was not held.
11. If they can, send a random, pre-set share of model-only flags to spare review slots, after the rules' holds are covered. Stop when the queue passes its limit. Treat verdicts as provisional and check them against later fraud reports.
12. Choose the model's threshold on the first recording period: the best dollar value of fraud caught, less $2.50 a flag and the customer-loss figure, among thresholds that fit capacity.
13. Freeze the model and threshold.
14. Judge them once on a later, separate period against the rules, on the same payments and labelled the same way. Changing the threshold afterwards requires a new period.

**To pass, the model must meet all of these**
- Flags on the busiest day, including the holiday estimate, stay at or under 1,000 minus the spare capacity.
- It catches at least as many frauds as the rules, **and** at least as much fraud value.
- The extra fraud value caught exceeds the extra review cost ($2.50 each) plus the extra customer loss.

If a label is still immature, a value is unset or a result is unreadable, it has not passed.

**Before any live hold by the model**
15. Name who releases or reviews model-held payments if it is switched off, in what order and by when.
16. Set the limits that trigger switch-off: unreviewed holds at day end, age of the oldest hold, daily flags and complaints (review team lead).
17. Name an on-call person who can switch the model off without further approval.
18. Rehearse switching off and clearing the queue. It passes if the rules alone decide again within a set time and every held payment has an owner.

**Holidays**
19. Head of payments: set a go or no-go date that leaves time for the rehearsal.
20. Head of payments: decide whether to switch with holiday behaviour untested. My advice is no: keep the rules through the season and keep recording.

| Stage | Must be true first | How to undo |
| --- | --- | --- |
| Record only | Nothing beyond the existing recording facility | Stop recording |
| Limited live holds on a set share of traffic, if the system supports that | All three pass conditions, steps 15 to 18, and the holiday decision in step 20 if before the season ends | Switch to rules; clear the held queue as in step 15 |
| Full switch | Limited stage stays within every limit in step 16; daily checks continue | Same; keep the rules able to take over |

**Can follow later**
- Instead of replacing the rules, consider keeping them and adding a capped number of the model's highest-scoring extra flags. One owner enforces a daily cap, rules holds are never displaced, and each added hold needs better than about a 3% chance of fraud (higher once customer loss counts). It needs its own capacity, economics and switch-off checks, plus an owner for running both and a condition for retiring the rules.
- After any switch, track catch and flag rates monthly.

## What would change this
- A stricter threshold that catches more fraud than the rules within capacity on later live data would turn "no" into "yes". For scale, keeping 94% would require wrongly flagging no more than about 1.3% of genuine payments; in practice the catch rate will probably fall as the threshold tightens.
- Reviewers that work fewer than 30 days a month would mean less capacity than assumed, making the problem worse.
- Fraud report delays longer than the time available would leave the question unanswered before the holidays. The rules then stay.

## What this rests on
Only the supplied summary was examined; the arithmetic was done from its figures, and no data, model or system was inspected or run. The live figures assume test flag rates carry over, which step 1 partly checks.

*The review record below adds the findings, the decision checks, the challenges and how they were ruled.*

---

# Review Record

## 1. Verdict and scope
- **Verdict:** do not switch at the tested threshold next week; record-only run, then gated decision.
- **Mode:** A, isolated relayed workers. Active: Larrynator, Curlytron, Moebot. Shempomatic not used (no greenfield question). No required contribution missing.
- **Model families:** not controlled or verified by the orchestrator; assume shared family, so agreement is not independent corroboration.
- **Artifact:** task.md as supplied. Focused review, Strategy mode, adoption stage.
- **Evidence:** Source-Checked against task.md with arithmetic recomputed; all remediations and gates Proposed; nothing Verified.
- **Phases:** 1A, 1B, 3. 1C not applicable. 2 skipped (No Material Friction). 9 worker turns.

## 2. Prioritized action plan

| ID / P / Round | Finding | Action | Basis, confidence, agreement |
| --- | --- | --- | --- |
| F-01 / P0 / 1A | Flags exceed review capacity about 2x | G2 | Inferred; High; all three |
| F-03 / P0 / 1A | Tested threshold loses about $56,900/month | G4 | Inferred; Medium-High; all three |
| F-02 / P1 / 1A | Live precision 5.9%, not 97% | Stop using 97%; G1 | Inferred; High |
| F-04 / P1 / 1A | Comparison at unequal false-flag rates | G3 | Observed; High |
| F-05 / P1 / 1A | Threshold selected on test set | G1 | Observed practice, Inferred effect |
| F-06 / P1 / 1A | Later months and holidays untested | G1, G7 | Observed scope; effect unknown |
| F-07 / P1 / 1A | Customer loss unmeasured | G4 allowance | Observed gap; High |
| F-08 / P1 / 1A | Cutover timing, limits, owner missing | G5, G6, G7 | Assumed; Medium |
| F-11 / P1 / 1A | Record-only labels late and unlike reviewed holds | G1 | Inferred; Medium |
| F-13 / P1 / 3 | Switch-off leaves held payments undisposed | G5 | Inferred; not peer-critiqued |
| F-09 / P2 / 1A | Counts and one average hide value | G3 uses dollars | Assumed; open unknown |
| F-12 / P2 / 1B | Test labelling method not supplied | G1 | Observed gap; effect unknown |

## 3. Decision gates and first strike
All Proposed, none executed. Gates block adoption. G0 to G6 come from Moebot's and Larrynator's phase 3 work and were not cross-critiqued; G7 and the score-logging condition are orchestrator additions that no persona reviewed.

| Gate | Claim and method | Accept when | Open decision (owner) | If it fails / value |
| --- | --- | --- | --- | --- |
| G0 | Next-week cutover; supplied figures | Not met: 2,121/day vs 1,000 | none | No switch; decides now |
| G1 | Rates trustworthy; freeze on Wsel, judge once on later Wtest | Unchanged threshold, mature labels, acceptable labelling, flag-count check resolved | label delay, windows, sample size, mismatch tolerance (data lead; payments head approves) | New window; prevents tuned results |
| G2 | Capacity; daily flags of the policy that would go live | max_d F_M(d) x s <= 1000 - h | s (payments head), h (review lead) | No holds; prevents backlog |
| G3 | Catch; same Wtest, same labels | C_M >= C_R and V_M >= V_R | uncertainty level (data team) | Keep rules |
| G4 | Economics | (V_M - V_R) > 2.5(F_M - F_R) + k(G_M - G_R) | k (payments head, finance) | Keep rules |
| G5 | Operability; rehearse switch-off and drain | Rules alone decide within set time; every hold owned | time limit, release order (review lead) | No live holds |
| G6 | Live safety; daily check of unreviewed holds, oldest age, daily flags, complaints | No limit crossed; on-call person can revert | limits (review lead) | Revert and drain |
| G7 | Holiday behaviour cannot be tested before the season | Payments head explicitly decides; advised: no switch | head of payments | Rules stay |

Symbols: M is the model alone (or the live policy, for a hybrid), R the rules; F flags, C confirmed frauds flagged, V their dollar value, G genuine flags, all over Wtest; s is holiday peak volume over Wtest volume (assumes unchanged flag rate); h is headroom in payments/day; k is expected dollar loss per genuine hold. Wsel is the threshold-selection window, Wtest a later disjoint one. Selection on Wsel: among thresholds meeting G2, maximise V_M - 2.5 F_M - k G_M. If model-only labels are sampled, scale by the sampling fraction and require a pass at the pessimistic end of the uncertainty range. G2 to G4 failing for every threshold means keep the rules.

**First strike:** compare the rules' actual daily flag count with 773. Cheap, available now, and tests the transfer assumption behind F-01 to F-03 (for the rules' rates only, not the model's).

**Later hardening:** monthly catch and flag-rate tracking after adoption.

## 4. Evidence, mechanisms and adjudications

**Anchors re-read:** test table, live volume and fraud share, capacity, review cost, $85 loss, hold rule, threshold selection, training months, customer-loss gap, recording facility, holiday timing.

**Arithmetic (per month):** model 0.94 x 4,000 = 3,760 and 0.03 x 1,996,000 = 59,880, total 63,640. Rules 3,240 + 19,960 = 23,200. Extra catches 520 x $85 = $44,200; extra reviews 40,440 x $2.50 = $101,100. Precision: model 4,700/4,850 = 96.9% on test, 3,760/63,640 = 5.9% live; rules 98.8% on test, 14.0% live. Capacity 30,000; (63,640 - 30,000) x $2.50 = $84,100. Break-even odds for one hold: 2.50/85 = 2.9%. (30,000 - 3,760)/1,996,000 = 1.31%.

**Principle check** (record-only and capped add-on): the invariant is that no unproven policy holds money and holds stay within capacity. Record-only contains the risk without adding a hold authority. A hybrid needs one owner of the hold decision and cap; running two detectors is deliberate redundancy with a maintenance obligation (owner: head of payments to assign; removal: model beats rules alone on live data at equal load).

**Challenges before the lock**

| Ref | Challenge | Ruling |
| --- | --- | --- |
| A-1 Larrynator | 520/40,440 is not the fraud share of added flags; overlap unknown | Accepted; "1.3%" withdrawn, net stands |
| A-2 Larrynator | Unreviewed fraud stays held, so fewer catches does not follow | Accepted; F-10 rejected |
| A-3 Larrynator | Spare 6,800 is an average; add-ons need a daily cap | Accepted |
| A-4 Larrynator, Moebot | Judging unheld payments is unproven; verdicts are proxies | Accepted |
| A-5 Curlytron | Capacity test must use the load of the live policy | Accepted |
| A-6 all | Catch and economics are separate; customer loss omitted | Accepted |
| A-7 Moebot | Fix threshold before the judging window | Accepted |
| A-8 Moebot | A few days do not show a holiday peak | Accepted |
| A-9 Moebot | 1.31% is an illustration, not a target | Accepted |
| A-10 Curlytron | Sampled review can give earlier labels | Revised: only if feasible |
| A-11 Curlytron | A capped add-on differs from an uncapped union | Accepted |

**Raised at or after phase 3**
- **A-12 (orchestrator), Accepted:** workers assumed scores can be logged; task.md says only that flags can be recorded. Made a step. Without scores, only stricter or looser settings fixed in advance can be judged.
- **A-13 (orchestrator), Revised:** Moebot's holiday decision date assumed the test could support a pre-season switch. It cannot test holiday behaviour, so G7 was added. Personas were not asked.
- **A-14 (orchestrator), Accepted:** partial-traffic rollout depends on a capability not supplied; stated as conditional.

**Dissent:** none on the verdict. Moebot treats the capped add-on as a later option; Curlytron wants it weighed against replacement. Both are met by listing it as a later, separately gated option. F-02 was proposed as P0 by all three and set at P1 because F-01 and F-03 block on their own; only Larrynator recorded explicit acceptance. Moebot accepted P0 for F-03 on condition that the "hiring does not rescue it" clause stays; it does.

## 5. Finding dispositions and coverage

| id | parent | round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Live flags 2,121/day vs 1,000; shared queue of fraud and customers grows; timeout rule unknown | Inferred / Source-Checked | High | If test rates transfer | P0 | Accepted / Action planned |
| F-02 | - | 1A | 97% is a half-fraud test figure; live 5.9% vs rules 14.0%, 3x genuine-flag rate | Inferred / Source-Checked | High | Same | P1 | Accepted / Action planned |
| F-03 | - | 1A | Extra catches cost more than saved; extra capacity does not rescue it | Inferred / Source-Checked | Medium-High | Review stops fraud; $85 applies | P0 | Revised (A-1) / Action planned |
| F-04 | - | 1A | Unequal false-flag rates; relative quality unknown | Observed / Source-Checked | High | N/A | P1 | Accepted / Action planned |
| F-05 | - | 1A | Threshold tuned on reporting data; objective undefined | Inferred / Source-Checked | High | Size unknown | P1 | Accepted / Action planned |
| F-06 | - | 1A | Same Jan-Jun months; later and holiday traffic untested | Observed / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-07 | - | 1A | Customer loss unmeasured; record-only cannot measure it | Observed / Source-Checked | High | Size unknown | P1 | Accepted / Unresolved |
| F-08 | - | 1A | Seven weeks allow record-only; over-capacity queue would meet peak; no rollback trigger, limit, owner | Assumed / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-09 | - | 1A | Value of the particular extra frauds unknown | Assumed / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-10 | F-01 | 1A | Unordered partial review would cut model catches below rules' | Inferred / Source-Checked | Low | Contradicted by hold rule | P1 | Rejected (A-2) / Rejected |
| F-11 | - | 1A | Record-only labels late and biased; sampled review only partly helps | Inferred / Source-Checked | Medium | Delay unknown | P1 | Revised (A-10) / Action planned |
| F-12 | - | 1B | Test labelling method not supplied | Observed / Source-Checked | Medium | Effect unknown | P2 | Accepted / Action planned |
| F-13 | - | 3 | Payments already held have no disposition on switch-off | Inferred / Source-Checked | Medium | Only after live holds | P1 | Accepted / Action planned |

Aliases (L Larrynator, C Curlytron, M Moebot): F-01 L-1, C-1, M-1; F-02 L-2, C-1, M-2; F-03 L-3, C-2, M-3; F-04 L-4, C-4, M-6; F-05 L-5, C-5, M-4; F-06 L-6, C-6, M-5; F-07 L-7, C-7, M-7; F-08 C-8, M-8; F-09 L-8, M-9; F-10 C-1; F-11 L and M proposals; F-12 M-10; F-13 M-11. C-3 is a proposal (the capped add-on), not a finding. F-08's wording was restored after Curlytron reported that registration had changed it.

**Coverage:** all of task.md inspected. Not available: data, model, scores, review process, system behaviour. No searches or runtime checks.

## 6. Unresolved disagreements and blind spots
No open disagreement on the verdict. Material unknowns: model performance at other thresholds, overlap between model and rule flags, fraud-report delay, reviewer accuracy, what happens to a long-unreviewed hold, holiday volume and fraud pattern, review days per month, customer loss. Shared-family limits apply.
