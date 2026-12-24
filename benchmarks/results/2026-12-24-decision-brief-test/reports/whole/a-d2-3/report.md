# Pricing page experiment: review

# Part 1: Decision brief

## Recommendation

**Rerun.** Do not ship the new page to all visitors, do not drop it, and do not extend the current test. First find out why the two groups are unequal. Then run a fresh test with the decision rule written down before it starts.

## Why

1. **The test did not split visitors as designed.** It was meant to be 50/50 but recorded 61,200 on the current page and 59,300 on the new one. A gap that large is very unlikely by chance (about 4 in 100 million). The cause is unknown. If the new page loses some visitors before they are counted, its results could look better or worse than they are. As an illustration only: if the 1,900 visitors in the gap belonged to the new page and none bought, the conversion gain would fall from 7.1% to about 3.8% and would no longer be statistically significant. More days on the same setup would likely carry the same fault.
2. **The reported p = 0.03 does not mean what it appears to.** The test was stopped on day 9 of 28 because it had reached significance, and no plan for early looks is reported. Stopping that way raises the chance of a false win, and the 7.1% is probably overstated. The 9% mobile figure was picked from 6 segments and has no sample size or interval, so give it no weight.
3. **The test cannot see whether the change makes money.** Only the first payment was measured. An annual buyer pays once and a monthly buyer pays every 30 days, and no renewals, refunds or later plan changes were observed. The reported 1.7% drop in first-purchase revenue per visitor has no interval, so it shows neither harm nor safety. The finance lead's case is not established either.
4. **One number needs explaining.** First-purchase revenue per buyer fell from about $132.90 to $121.99 (8.2%), even though the new page raised the monthly price and showed the annual plan first. It could be a shift to cheaper plans, discounts or a data fault. The summary cannot tell which.

## What to do

All of these block the decision. Start with the first.

1. **First: find the cause of the unequal groups.** Compare who was assigned to each page with who was recorded, by page, device and day. Also check the plan and price on orders. We do not know whether a record of assignment exists. If it does not, have the server record each visitor's assigned page before either page loads.
2. **Settle customer protection before anyone new sees the higher price.** Write down what monthly and annual buyers pay and can get refunded if you ship, drop, stop for harm or end without an answer. Include what earlier buyers from this test and existing customers see, and whether a visitor keeps the same page across visits and devices. Name an owner. Set limits for refunds and support contacts, a review schedule, and a switch that turns the new page off, and try the switch.
3. **Write and sign the decision rule before the restart.** It should state:
   - The deciding measure: collected revenue per assigned visitor, after refunds. Checkout conversion is supporting information.
   - The time window after each visitor's assignment. It should include at least one monthly renewal.
   - How annual payments are counted (see below).
   - The smallest result worth shipping.
   - The sample size, a duration in whole weeks of at least 28 days, and either no early stop or a stated early-stop rule.
   - Which segments count, and who decides.

   A window under a year that counts cash when collected favours the annual plan. Choose in advance between cash, value earned inside the window, or a modelled lifetime value with stated retention assumptions. A full year of cash is not neutral either: it can count 13 monthly charges against one annual payment.
4. **Prove the fix, then ramp.** In a test environment, break the tracking on purpose and confirm your checks catch it. Then send a limited ramp of real traffic to the real new page and reconcile assigned against recorded visitors. Running two copies of the current page is not enough, because it cannot reproduce a fault caused by the new page. Do not read sales results from the ramp or include them later.
5. **Run the test and read the result once,** after the last visitor's time window and refund window have closed.
   - Ship if the low end of the interval for the revenue difference is at or above your smallest worthwhile result, and refunds and support are within limits.
   - Drop if the high end is below it, or a refund or support limit is breached.
   - Otherwise keep the current page. Do not extend without a rule set in advance.
   - If the groups fail the integrity check again, draw no conclusion either way.

## What would change this

- **Extend instead of rerun:** only if source records show the summary's counts were wrong and the real split was balanced, or the lost records can be recovered from a record made at assignment and the recovered split balances. The extension rule must allow for the day-9 look and be fixed before anyone sees corrected results.
- **Ship or drop:** only the clean rerun's result against the rule above.
- **Drop without a rerun:** the business decides it will not raise the monthly price whatever the result. The annual-first layout at the current price would then need its own test. This readout does not support releasing it.

## How far to trust this

The only material was the one-page summary. Its figures were recalculated, but no raw data, tracking code, billing setup or traffic by day was examined, and no proposed check has been run. Confidence is high that the split is wrong and that the significance claim is unsound. The cause, the direction of the bias and the true effect on revenue are unknown. Three reviewers working separately all advised rerunning, but they share one model family, so their agreement is weak corroboration. Two points remain open among them: how large the ramp should be (large enough to detect a repeat of the gap, or small to limit exposure to the new price), and how long to follow buyers (one monthly renewal or two).

Lower-priority matters are in the record: four items on separating the layout from the price rise, visitors seeing both prices, misleading revenue totals and the unevenness of a one-year window.

The review record follows.

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** RERUN. Not ship, drop or extend.
- **Mode:** A (isolated workers, relayed). Strategy anchoring, focused breadth, release stage.
- **Roster:** Larrynator, Curlytron, Moebot; all contributions received. Shempomatic not used (binary readout review), so no 1C. One shared model family.
- **Phases:** 1A, 1B, adjudication, Iteration 3. Materiality Lock: No Material Friction; Iteration 2 skipped.
- **Artifact:** `task.md` as supplied (lines 7 to 14 and 16 re-read at adjudication).
- **Evidence scope:** findings Source-Checked against the summary only. All remediations and checks Proposed. Implementation unverified. Arithmetic on supplied figures only; no code run.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | 61,200 vs 59,300 breaks intended 50/50; cause unknown | Assignment-time record; reconcile per arm | G1; counts Observed, invalidation Inferred | High mismatch, Low direction |
| F-02 / P1 / 1A | Stop on significance; many comparisons; p overstated | Predeclare sample, stop rule | G2; Inferred inflation | High |
| F-03 / P1 / 1A | First payment cannot show value of price change | Net revenue per assigned visitor over horizon | G2; Observed omission | High blind, Low sign |
| F-04 / P1 / 1A | Revenue per converter down 8.2% | Check order plan and price; report mix | G1, G2; arithmetic Observed | Medium |
| F-05 / P1 / 1A | Mobile +9% chosen after the fact | No weight; predeclare segments | G2; Inferred | High |
| F-08 / P1 / 1A | No refund or support guardrail | Limits, owner, switch-off | G3; harm Assumed | High omission, Low harm |
| F-10 / P1 / 1A | Revenue -1.7% lacks interval | Report interval against margin | G2; Observed | High |
| F-11 / P1 / 1B | A/A alone misses treatment-specific loss | Check real variants | G1; Inferred | High |
| F-12 / P1 / 1B | Short cash horizon favours annual mix | Predeclare annual-revenue treatment | G2; Inferred | High |
| F-13 / P1 / 1B | Higher price exposed without honouring policy or harm stop | Signed policy and stop rule | G3, G4; harm Assumed | Medium |
| F-14 / P1 / 1B | Rerun sample size unestablished | Supply variance and minimum effect | G2; Inferred | High |
| F-06 / P2 / 1A | Layout and price bundled | Decide as bundle, or add powered arm | G2; Observed | High; Moebot first suggested P1 |
| F-07 / P2 / 1A | Visitors may see both prices | State identity and price persistence | G4; Assumed | Low |
| F-09 / P2 / 1A | Total revenue gap reflects unequal allocation | Quote per-visitor figures only | G2; Observed | Medium |
| F-15 / P2 / 3 | 365-day cash counts 13 monthly charges | Prorate or disclose | G2; Inferred | High; Larrynator only |

## 3. Decision gates and first strike

**First strike:** reconcile assigned against recorded visitors for the stopped test, by arm, device and day. Decision value: it shows whether any of the existing data can be recovered and what must be fixed. If no assignment-time record exists, that is the first thing to build.

**Order:** G4 and G3, then G1, then the rerun, then G2. G1a is non-production and can be prepared in parallel. Every gate blocks. Thresholds marked provisional are Assumed and need an owner.

### G1. Exposure integrity (F-01, F-04, F-11)

Decision: start the ramp's expansion and the rerun. Value: separates a fixed pipeline from a repeat of the mismatch.

**Design requirement.** The assignment component writes one authoritative record `{visitor_id (unique, first write wins), arm, experiment_version, assigned_at, pre_assignment_bot_flag}` before either page is served. If the write fails, serve the current page, do not enrol, and count the failure. Pages report `rendered(visitor_id, arm)`; orders carry `visitor_id`. Analysis starts from all assigned IDs, so a lost render stays in the denominator as a non-converter. The same record sets the billed price.

**G1a, synthetic (non-production, real variants).** A driver keeps its own list of sent IDs (the oracle). 5 cells, 10,000 visitors each, 1,000 of them placing test orders, one run per cell. Every sent ID must be assigned and rendered, assigned with an explained injected loss, or not enrolled.

| Cell | Injected fault | Expected |
|---|---|---|
| S1 | none (success control) | all checks pass; every ID and order joined |
| S2 | drop 5% of treatment renders | render-gap breach; IDs stay in denominator |
| S3 | suppress 5% of treatment assignment records after serving | served-versus-oracle reconciliation breach |
| S4 | serve cached page to 5%, bypassing assignment | unenrolled IDs found against oracle |
| S5 | strip `visitor_id` from 5% of treatment orders | unjoined-order breach |

A ratio-test breach is not required in S3: about 250 missing of 5,000 gives p of about 0.011, above the 0.001 threshold.

**G1b, ramp.** 6 cells, one run each.

| Cell | Traffic | Device | Expected |
|---|---|---|---|
| P1 | test, 100 treatment records dropped on purpose | mobile | all 100 listed |
| P2 | test, 100 treatment records dropped on purpose | non-mobile | all 100 listed |
| A1 | real, current page | mobile | reconciles; test checkout completes |
| A2 | real, current page | non-mobile | reconciles; test checkout completes |
| A3 | real, new page | mobile | reconciles; test checkout completes |
| A4 | real, new page | non-mobile | reconciles; test checkout completes |

**Acceptance (provisional):** every assigned identity is recorded or has a named arm-blind exclusion applied before assignment; arm split against 50/50 passes at p >= 0.001; between-arm difference in rendered/assigned at most 0.5 percentage points; zero served/recorded arm mismatches; zero unjoined test orders; order-system plan and price match the assigned arm. A real treatment load failure is a breach. The limit on unexplained loss per arm is open.

**Operation:** reconcile daily with outcomes hidden. In production there is no oracle, so web-server request logs are the independent count. Ramp outcomes are unread and excluded. **On failure:** stop enrolment, fix, restart under a new version without pooling; no rerun until passed.

**Open ramp size:** Moebot proposes at least 83,700 assigned visitors over whole weeks (provisional; about 90% power against a 50.79/49.21 split). Curlytron proposes a small equal share first to limit price exposure.

**Residual:** cross-device visitors and losses before a request reaches the server stay unobserved.

### G2. Decision rule (F-02, F-03, F-04, F-05, F-06, F-09, F-10, F-12, F-14, F-15)

Decision: ship or drop. Method: a signed, dated plan before first exposure. Value: stops the reading being chosen after the results.

**Acceptance:** every field filled: metric (net collected revenue per assigned visitor after refunds); horizon H; annual-revenue treatment; margin M and its sign; confidence level; minimum effect; revenue variance; sample size; whole-week duration of at least 28 days; stop rule; segments; refund window; decision owner; whether the bundle is the decision unit (a third arm needs its own power statement). H, M, the model, variance and sample size are open. Without them: no ship and no drop.

```
V_arm = sum(net revenue in window) / assigned visitors     [USD per assigned visitor]
D     = V_treatment - V_control;   interval [lo, hi];   M in the same units
Window per visitor: [assignment, assignment + H) days
Read after the last window plus the refund window has closed

0 INVALID       G1 fails                                   -> no ship or drop verdict
1 DROP          valid and a guardrail limit is breached
2 SHIP          valid, guardrails assessed and passing, lo >= M
3 DROP          valid, guardrails assessed and passing, hi <  M
4 INCONCLUSIVE  every other valid case                     -> keep current page

Annual purchase, price P_A, billed at day t (apply one option to both arms):
 CASH     P_A - refunds at day t. H < 365 favours annual mix.
 EARNED   P_A x min(H - t, 365)/365 - refunds; monthly prorated by days served/30
 MODELLED expected discounted value over a declared lifetime and retention for both plans
```

Plan mix, renewals and conversion are diagnostics. Total (not per-visitor) revenue is never quoted as the effect. A guardrail that cannot be assessed counts as not passed. No unplanned extension.

### G3. Guardrails and harm stop (F-08, F-13)

Decision: continue and ship. Method: refunds and support contacts per assigned visitor by arm, on a predeclared review schedule, with a named on-call owner who can switch treatment off. **Acceptance:** limits, schedule and repeated-look rule fixed before the ramp (values open); a switch-off drill on the test path shows new visitors get the current page and price. Value: bounds customer harm. **On failure:** breach stops enrolment and blocks ship. No interim read can ship.

### G4. Price honouring and exposed customers (F-07, F-13)

Decision: start the ramp, and ship. Method: written policy for monthly and annual buyers under ship, drop, inconclusive and harm stop. **Acceptance:** each outcome has price, renewal treatment, refund position and named owner; billing can carry it out, shown on a test account for each plan. It also covers buyers from the stopped test and what existing customers see. It states whether a returning or cross-device visitor keeps the same arm and price (this last question was added at synthesis and had no persona review). Value: makes a drop or halt executable. **On failure:** no exposure to the new price.

**Extend path (only if its condition is met):** recovered or corrected counts verified against source records, balanced split, and a rule counting the day-9 look fixed before corrected outcomes are viewed. G2 to G4 still apply.

**Later hardening:** a layout-only test at the current price, if the business wants to separate the two changes.

The merged plan was assembled at synthesis; no persona reviewed the merged version.

## 4. Evidence, mechanisms and adjudications

**F-01.** Total 120,500; expected 60,250 per arm; chi-square = 2 x 950^2 / 60,250 = 29.96 (1 df), z = 5.47, p about 4e-8 (`task.md:8`). Possible causes, none established: load or redirect loss, logging at render, uneven bot or duplicate filtering, re-bucketing, a miscounted summary. Sensitivity (Assumed scenario): adding 1,900 non-converters to treatment gives about 1,969/61,200 = 3.22%, lift +3.8%, z about 1.2, p about 0.24; revenue per visitor $3.92 (-4.8%). Other compositions could raise the lift.

**F-02.** Day 9 of 28 (`task.md:9`); 12 metrics, 6 segments (`task.md:12`). Recomputed z about 2.17, 95% interval for the difference about +0.02 to +0.42 points, which assumes a fixed horizon and comparable arms. An O'Brien-Fleming-type value of about 3.5 is illustration only. Nine days also weights two weekdays twice. Absence of a sequential plan is Assumed.

**F-03 / F-04.** $4.12/0.0310 = $132.90; $4.05/0.0332 = $121.99 (`task.md:10-11, 13-14`). No interval or plan mix is given.

**F-09.** $252,144 against $240,165 total first-purchase revenue (-4.7%), partly from unequal allocation.

**Power note (illustration only, not a basis for sizing).** Larrynator estimated about 103,000 per arm for a 7% conversion lift at 80% power. It rests on the rejected lift and baseline and on conversion, not the value metric.

**Principle check, assignment-time record.** First Principles: comparable arms need a denominator that cannot depend on rendering. SRP: the assignment component owns it. DRY: one authoritative exposure record, not a second count beside client analytics. Current logging design is unknown, so this is a requirement to verify. Accepted as a gate requirement. Larrynator and Moebot had judged the check not triggered for their own changes.

| # | Challenge | Ruling | Effect |
|---|---|---|---|
| R1 | A/A alone cannot verify a treatment-specific loss | Accepted | Gate runs real variants (F-11) |
| R2 | A symmetric filter cannot rescue the data | Accepted | Extend needs records recovered or counts corrected from source |
| R3 | Extension rule chosen after p=0.03 is not predeclared | Accepted | Day-9 look counted |
| R4 | O'Brien-Fleming 3.5 is not an acceptance bar | Accepted | Illustration only |
| R5 | 12-metric correction applies only if any could win | Accepted | F-02 Revised |
| R6 | Sub-12-month horizon biases toward annual | Revised | No mandatory 12-month read; treatment predeclared (F-12) |
| R7 | Renewal rate compares self-selected buyers | Accepted | Renewal is diagnostic only |
| R8 | Ship and drop criteria can overlap | Accepted | One margin, exclusive rule |
| R9 | Power note sizes the wrong metric | Accepted | F-14 registered |
| R10 | Layout option is test only; third arm needs power | Accepted | F-06 stays P2 |
| R11 | F-03 is P1 with gate, not P0 | Accepted | Moebot conceded |

**Iteration 3 rulings.** Merged the three validation contributions. Rejected the expectation that cell S3 trips the ratio test. Accepted Curlytron's clarification that extension also covers a miscounted summary verified against source records, and Moebot's ordering of G3/G4 before the ramp. Registered F-15. Added order plan/price matching to G1 and stopped-test buyers to G4. Ramp size stays an open trade-off.

**Material dissent and differences.** Follow-up length: Curlytron asked for at least two monthly renewals; Larrynator and Moebot for at least the first. Since R6 leaves H a business choice, the brief sets at least one renewal as the recommendation. Moebot suggested P0 for F-03 and later conceded P1. The gate, not the priority, holds both ship and drop.

## 5. Finding dispositions and coverage

All are Source-Checked against the summary; remedies are Proposed. "Action planned" does not mean done.

| ID | Adjudication | Disposition | History / aliases |
|---|---|---|---|
| F-01 | Accepted | Action planned (G1) | L-1, C-A1, M-1 |
| F-02 | Revised | Action planned (G2) | Multiplicity weight depends on unknown primary metric; L-2, C-A3, M-3 |
| F-03 | Accepted | Action planned (G2) | L-3, C-A2, M-2 |
| F-04 | Accepted | Action planned (G1, G2) | Causes include discounts; L-3, C-A2, M-2 |
| F-05 | Accepted | Action planned (G2) | L-4, M-4, C-A3 |
| F-06 | Accepted | Action planned (G2) | L-5, C-A4, M-5 |
| F-07 | Accepted as open question | Action planned (G4) | L-6, C-A5, M-7 |
| F-08 | Accepted | Action planned (G3, G4) | Moebot: billed buyers cannot be cleanly rolled back; C-A6, M-2 |
| F-09 | Accepted | Action planned (G2) | C-A7 |
| F-10 | Accepted | Action planned (G2) | M-6, L-3 |
| F-11 | Accepted | Action planned (G1) | Child of F-01; L-7, M-8 |
| F-12 | Revised | Action planned (G2) | Child of F-03; L-8 |
| F-13 | Accepted | Action planned (G3, G4) | Pending at 1B; unchallenged, anchor re-read; M-9 |
| F-14 | Accepted | Action planned (G2) | Moebot 1B |
| F-15 | Accepted | Action planned (G2) | Child of F-12; L-9 |

**Coverage.** Inspected: the summary (`task.md`). Not available: raw data, intervals, daily traffic, plan prices, plan mix, discounts, assignment and logging implementation, billing. Not done: browsing, code execution, any gate.

## 6. Unresolved disagreements and remaining blind spots

- Ramp size against price exposure (G1b).
- Follow-up length (section 4).
- Unknown: cause and direction of the mismatch; whether an assignment-time record exists; the pre-declared primary metric, if any; revenue variance; long-run retention. Annual renewal will stay unobserved in any short rerun, and a named owner should accept that risk.
- All workers share one model family.

**Single most useful next action:** the assignment-versus-recorded reconciliation in section 3.
