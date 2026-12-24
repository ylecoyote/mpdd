# Pricing page experiment: MPDD review

## 1. Executive verdict and scope

**Rerun. Do not ship, do not drop, and do not just extend.** Make the current page the default until a valid result exists, and first confirm what is being served now.

Why, in order:

1. **The arms do not match.** A 50/50 split recorded 61,200 control and 59,300 treatment visitors. Chi-square is about 30 (p about 4×10⁻⁸). Until the cause is known, no metric in the readout can carry the decision. The direction of any bias is unknown.
2. **"Significant" is not what it looks like.** The test stopped on day 9 of 28 because it reached significance, so p = 0.03 is not a valid error rate. There are also 12 metrics and 6 segments with no stated primary metric. Mobile +9% is exploratory only.
3. **Neither lead has a money result.** First-purchase revenue counts a whole annual bill against one 30-day bill. The -1.7% has no interval; buyer counts alone give at least about ±6%. Renewals and refunds were not measured.

**What would change the recommendation**

| To | What it takes |
|---|---|
| Extend instead of rerun | Assignment logs exist, join to outcomes, mismatch is shown outcome-independent, and post-day-9 serving is known (G1). The extension then needs a stopping-rule-valid analysis |
| Ship | A clean run where the economic lower bound clears the preset bar under pessimistic retention, and guardrails pass (G3 to G5) |
| Drop | A clean run where the upper bound misses the bar even under optimistic retention, or a guardrail fails |
| Keep current page, undecided | A clean run that does neither, or a required test longer than the business will wait |

If the business will not wait, it may drop the price change as a business choice. It should not say the evidence showed harm.

**Plan for time:** at a 5% margin the rerun takes about two months, not 28 days, and that is an optimistic floor. Tighter margins take longer.

**Scope and process**
- Mode A, relayed: the main session created one worker per persona and continued it across phases. Active: Larrynator, Curlytron, Moebot. Shempomatic was not used (a ship decision on a supplied readout, not a design exploration).
- Model family: not reported to the orchestrator; assume shared. Agreement is not independent corroboration. Isolation was by instruction and file layout, not verified as enforced.
- Artifact: `task.md`, a summary. No raw data, logs or code. Nothing was executed; all figures are hand arithmetic. All fixes and gates are **Proposed**. Focused review, decision stage: adoption.
- Phases run: 1A, 1B, lock, 2, 3.

## 2. Prioritized action plan

All findings were source-checked against `task.md`. "Basis" is Observed or Inferred; details are in sections 4 and 5.

| ID / Priority / Round | Core finding | Remediation | Basis; fix status | Confidence / agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Sample ratio mismatch; arms may not be comparable | Trace logs; assign server-side before render (G1, G3) | Observed counts; Proposed | High; all three raised |
| F-02 / P1 / 1A | Stopped early on significance | Fixed duration or declared sequential rule (G2) | Observed; Proposed | High; all three raised |
| F-03 / P1 / 1A | Many metrics and segments, no primary | Predeclare one metric; rest exploratory (G2) | Observed; Proposed | High; all three raised |
| F-04 / P1 / 1A | Revenue measure mixes annual and monthly; no renewals | 12-month value per assigned visitor (G4) | Observed; Proposed | High; remedy revised in debate |
| F-05 / P1 / 1A | -1.7% with no interval shows neither way | Report intervals; preset bar (G4) | Inferred floor; Proposed | High; all three raised |
| F-13 / P1 / 1B | 28 days may be too short to decide | Derive duration from margin and variance (G2) | Inferred; Proposed | Medium; Larrynator raised, others used |
| F-15 / P1 / lock | A margin lets a losing page ship | Finance chooses margin or superiority (G2) | Inferred; Proposed | High; orchestrator; personas not asked directly |
| F-06 / P1 / 1A | First bill per buyer fell about 8% | Report plan mix and charged prices (G4) | Inferred; Proposed | Medium; all three raised |
| F-07 / P1 / 1A | Refunds, support, renewals unmeasured | Guardrails with limits (G5) | Observed; Proposed | High; all three raised |
| F-17 / P1 / 3 | Billing may not join to assignment | Prove the join before launch (G3) | Assumed; Proposed | Medium; Moebot; others not asked |
| F-12 / P1 / 1A | Full rollout removes control; purchases persist | Staged holdback; price bound to subscription (G7) | Assumed; Proposed | Medium; narrowed by Curlytron |
| F-08 / P2 / 1A | Plan order and price rise bundled | Split only if owner would ship one (G6) | Observed; Proposed | High; priority lowered |
| F-09 / P2 / 1A | Nine days: weekday mix, novelty, no billing cycle | Whole weeks; report by enrollment week (G2) | Inferred; Proposed | Medium |
| F-14 / P2 / 1B | Current serving since stop is unknown | Check routing today (G7) | Assumed; Proposed | Low; Moebot raised |
| F-18 / P2 / synthesis | Twelve 30-day bills cover 360 days, not 365 | Define horizon or prorate monthly (G2) | Inferred; Proposed | High; orchestrator; no persona review |
| F-10 / P2 / 1A | One person may see both prices | Sticky assignment; report cross-arm rate (G3) | Assumed; Proposed | Low |
| F-11 / P2 / 1A | Existing subscribers, support, rollback unstated | Written release plan (G7) | Assumed; Proposed | Low |
| F-16 / P2 / 2 | Test buyers' renewals could inform planning | Use only as planning input (G1) | Assumed; Proposed | Low; Larrynator |

## 3. Decision gates and first strike

### First strike
Pull the existing assignment logs, visitor counts per arm by device, browser and day, and the current routing setting. Time-box it (about a day, Assumed). This is the cheapest check that can change the plan: it shows where visitors went missing and whether "extend" is even possible. If there are no logs, stop investigating and build the rerun. The old result stays unusable for the decision.

### Decision Gates (each blocks "ship"; all Proposed, not executed)

Merged mainly from Moebot and Larrynator. Additions for F-09 and F-18 had no persona review.

| Gate (findings) | Claim tested; method | Acceptance | Value; if it fails |
|---|---|---|---|
| G1 reuse (F-01, F-14, F-16) | Old arms comparable; inspect logs, joins, serving history | All four extend conditions in section 1 | Could save a rerun; otherwise rerun |
| G2 predeclare (F-02, 03, 04, 05, 09, 13, 15, 18) | Test can decide; signed plan before launch | See list below | Avoids undecidable test; do not launch |
| G3 integrity (F-01, F-10, F-17) | Records complete; matrix M, then live checks | See below | Protects every outcome; no verdict, restart |
| G4 economics (F-04, 05, 06, 13) | Value holds; decision rule below, plan mix by arm | Ship condition; charged prices match declared | The verdict; drop or stay |
| G5 guardrails (F-07) | No unacceptable harm; refunds, support, payment 2 | Within limits named in G2 | Catches hidden cost; drop |
| G6 bundle (F-08) | Only if owner would ship one change alone | Answer recorded; added arm meets G4 | Avoids wrong attribution; bundle only |
| G7 release (F-11, F-12, F-14) | Release owned; inspect routing and written plan | Serving confirmed, subscribers, rollback owner, holdback stated | Limits blast radius; no release |

**G2 must name:** the primary metric and horizon (including how 30-day bills fill 365 days); margin m or a superiority bar (superiority is safer if any loss is unacceptable); longest acceptable wait; duration computed from per-visitor value variance, fitting that wait; whole-week enrollment; fixed or sequential stopping rule; guardrail limits and windows; segments and other metrics as exploratory; results by enrollment week and whether fading lift blocks ship. Do not widen m after seeing data. Finance owns metric, m, wait and accepted residuals.

**G3 live checks (thresholds provisional):**
- Server writes one sticky record {visitor, arm, time, device, browser} before rendering. Exposure, checkout, billing and refunds join to it. Every assigned visitor is analysed under the first arm.
- Split test on assigned counts: fail if p < 0.001 overall. Device and browser cuts are diagnostic, at 0.001 divided by the number of cells.
- Exposed-to-assigned proportion, treatment against control: fail if p < 0.001. The acceptable absolute gap is an open decision.
- Check at days 2, 7 and enrollment close. Detecting a repeat of this shortfall with about 80% power needs about 68,000 assigned visitors (about 5 days), so a short ramp cannot clear it. Smaller or single-segment losses may be missed.
- On alarm: stop enrollment, discard, fix, restart with a new hash seed. An A/A test alone is not enough, because it never serves the new page.
- Watch the checks fail first, at planned sample size: drop 3% of treatment exposure events, drop 3.1% of treatment records, and feed the decision rule a known loss beyond m.

**Matrix M (pre-launch, 54 cells):** arm {A control, B treatment} × device {desktop, phone, tablet} × browser {Chromium, Safari, Firefox} × case {1, 2, 3}. Cell ID is arm-device-browser-case. 30 trials per cell (1,620); pass only if all 30 in every cell match.

| Case | Expected in every cell |
|---|---|
| 1 normal visit | One assignment, one exposure, assigned page and price; test purchase joins |
| 2 leaves before render | Assignment exists, no exposure, stays in denominator |
| 3 return, same browser | Same arm and price; not counted again |

Passing does not show loss never occurs. Cross-device and cleared-cookie exposure is not covered.

**G4 decision rule**

```
V_i = value per assigned visitor over the declared 12 months
    = 0                                 non-buyer
    = A_i - R_i                         annual (month-12 renewal excluded)
    = P_i * (1 + sum_{k=1..11} S_k) - R_i   monthly
A_i annual bill, P_i monthly price, R_i refunds to data lock,
S_k = share still paying at bill k (day 30k); S_1 = observed s1 by arm
rho = s1_T / s1_C
S_k(C) = baseline survival curve anchored at s1_C   (curve not supplied)
S_k(T) = S_k(C) * min(rho, rho^k) pessimistic;  * max(rho, rho^k) optimistic
         capped at S_(k-1)(T), k >= 2
D = mean V_T / mean V_C - 1
95% interval by resampling visitors, recomputing s1 and rho each time
drop:  a guardrail fails, or upper bound (optimistic) < -m
ship:  otherwise, lower bound (pessimistic) > -m   (> 0 if superiority)
else:  keep current page; continue billing follow-up
undefined rho or zero control value: inconclusive
```

Failed charges not recovered in the declared grace period count as not retained. The data lock is at least enrollment end + 30 days + grace and refund windows. The formula shows 12 bills; apply the F-18 choice to it.

**Duration floor (buyer-count noise only, 80% power, one-sided 2.5%, true effect zero):**

| Margin m | Enrollment days, at least | Plus follow-up |
|---|---|---|
| 5% | about 29 (5 whole weeks) | 30+ days |
| 3% | about 80 (12 weeks) | 30+ days |
| 2% | about 178 | 30+ days |

These assume 9-day traffic and conversion continue. Order-value variance, retention uncertainty and slower unique-visitor growth all lengthen them.

### Later Hardening (non-blocking)
- Recurring A/A runs and automated split alerts.
- Follow the closed cohort through bills 3 to 12 and the annual renewal, and compare with the two scenarios.
- Log cross-device exposure where accounts allow.

## 4. Evidence, mechanisms and adjudications

**F-01.** `task.md:8`. Expected 60,250 per arm; chi-square = 2 × 950²/60,250 ≈ 30. Possible causes (none established): redirect or load loss, bot filtering, late logging, assignment defect. Illustration only: if treatment lost 1,900 non-buyers, its conversion is 3.22%, the lift drops from +7.1% to about +3.8% and is not significant. Lost buyers would push the other way.

**F-02, F-03.** `task.md:9-10, 12`. The nominal test reproduces (z ≈ 2.17, p ≈ 0.03; 95% interval about +0.02 to +0.42 points), but only as a fixed-horizon test. The inflation depends on how often the team looked, which is not stated.

**F-04, F-06.** `task.md:7, 10-11, 14`. Revenue per buyer is $4.12/0.031 = $132.90 against $4.05/0.0332 = $121.99. This is despite annual being shown first and a higher monthly price. Candidate causes: buyers moved to monthly or cheaper plans, a changed annual price or discount (not stated), or F-01.

**Price break-even, for scale only.** Holding conversion and plan mix fixed, an 8% monthly rise breaks even on monthly buyers if their expected bill count falls no more than 1 − 1/1.08 ≈ 7.4%. The all-buyer figure needs plan mix and the annual price.

**Principle check on the two structural proposals.** First principles: the price pays or not over repeated bills, and missing visitors are visible only against a record made before rendering. Ownership: finance owns the metric, margin, wait and residuals; the experiment owner owns assignment records. One rule: one metric definition and one assignment record serve the split check, analysis, ship and drop. Added instrumentation is the cost.

| Challenge | Ruling | Change |
|---|---|---|
| A 60 to 90 day cash window still favors annual (Larrynator, Curlytron) | Accepted | Common 12-month value |
| A/A cannot reproduce loss on the new page (Curlytron, Moebot) | Accepted | Check real delivery path |
| "Extend" assumes logs and unchanged exposure (Moebot) | Accepted | G1 conditions |
| Unbundling need not gate the ship decision (Larrynator) | Accepted | F-08 to P2 |
| Layout-first is not clearly cheaper (Larrynator) | Accepted | Needs power calculation |
| Losing the control applies only to full release (Curlytron) | Revised | Holdback added; purchases still persist |
| Unique visitors accrue slower than linear (Moebot) | Accepted | Sizes are floors |
| A retention model can decide the verdict (Moebot, Curlytron) | Revised | Observed first renewal plus two scenarios |
| Control-price history is not evidence at the new price (Moebot) | Accepted | History is baseline only |
| Renewal rates among monthly buyers alone are selected (Moebot) | Accepted | Verdict stays per assigned visitor |
| One renewal is only bill 2; break-even needs measurement (Larrynator) | Accepted | Same scenario rule |

**Alternative not selected:** waiting for observed 12-month value would remove most modelling but takes over a year and still misses the annual renewal unless longer.

## 5. Finding dispositions and coverage

Priority and round are in section 2. "SC" is Source-Checked against `task.md`; for absent items it confirms only that the readout does not state them.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Sample ratio mismatch | Observed; SC | High | Cause unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | Optional stopping | Observed; SC | High | n/a | P1 | Accepted; Action planned |
| F-03 | - | 1A | Multiplicity | Observed; SC | High | n/a | P1 | Accepted; Action planned |
| F-04 | - | 1A | Unequal revenue units, no renewals | Observed; SC | High | n/a | P1 | Accepted; Action planned |
| F-05 | - | 1A | No revenue interval | Inferred; SC | High | n/a | P1 | Accepted; Action planned |
| F-06 | - | 1A | Lower first bill per buyer | Inferred; SC | Medium | Unknown | P1 | Revised; Action planned |
| F-07 | - | 1A | Guardrails unmeasured | Observed; SC | High | Unknown | P1 | Accepted; Action planned |
| F-08 | - | 1A | Bundled changes | Observed; SC | High | n/a | P2 | Revised; Action planned |
| F-09 | - | 1A | Short, partial-week window | Inferred; SC | Medium | Unknown | P2 | Accepted; Action planned |
| F-10 | - | 1A | Cross-arm exposure | Assumed; SC | Low | Unknown | P2 | Accepted; Deferred |
| F-11 | - | 1A | Release ownership unstated | Assumed; SC | Low | Unknown | P2 | Accepted; Action planned |
| F-12 | - | 1A | Full rollout hard to undo | Assumed; SC | Medium | Unknown | P1 | Revised; Action planned |
| F-13 | - | 1B | Duration too short to decide | Inferred; SC | Medium | Unknown | P1 | Accepted; Action planned |
| F-14 | - | 1B | Current serving unknown | Assumed; SC | Low | Unknown | P2 | Accepted; Action planned |
| F-15 | - | lock | Margin permits a real loss | Inferred; SC | High | n/a | P1 | Accepted; Action planned |
| F-16 | - | 2 | Renewal data as planning input | Assumed; SC | Low | Unknown | P2 | Accepted; Action planned |
| F-17 | - | 3 | Outcomes may not join assignment | Assumed; SC | Medium | Unknown | P1 | Accepted; Action planned |
| F-18 | - | synthesis | 360-day billing versus one year | Inferred; SC | High | n/a | P2 | Accepted; Action planned |

F-10 is deferred for cross-device cases: G3 reports only what can be linked. No risk has been accepted by anyone.

**Covered:** the whole readout (assignment, duration, conversion, revenue, segments, unmeasured items, billing terms). **Not covered:** raw data, logs, page implementation, pricing strategy, competitors, legal or tax questions. No searches or checks were run.

## 6. Unresolved disagreements and blind spots

- **No open disagreement on the verdict.** All three personas recommended rerun.
- **Open decisions:** margin or superiority, longest wait, guardrail limits, acceptable exposure gap, grace and refund windows.
- **Missing inputs:** per-visitor value variance, plan mix, annual price, monthly retention history, daily new-visitor curve, assignment logs.
- **Accepted by no one yet:** retention after the first renewal is modelled, and the annual renewal is unobserved. Finance must accept or reject these by name.
- **Shared-model limits:** all workers may share the same blind spots.
