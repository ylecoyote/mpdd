# Pricing page test: decision review

# Part 1: Decision brief

## Recommendation

**Rerun.** Keep, or restore, the current page for all visitors. Do not ship and do not drop. First find why the two groups came out unequal, then run a new test with its rules fixed in advance and a measure of money earned over time.

The main cost: the new result is at least 63 days after the new test starts, and any real gain is forgone meanwhile.

## Why

1. **The groups do not match the plan.** A 50/50 split should give about 60,250 visitors each. You recorded 61,200 and 59,300. A gap that large is very unlikely to be chance (about 4 in 100 million). The cause is unknown. As an illustration, if the new page had lost 1,900 non-buyers before they were counted, its conversion lift would fall from 7.1% to 3.8% and no longer be significant. The true effect of the fault could run either way.

2. **The test was stopped because it looked good.** It ran 9 of 28 days and stopped on reaching significance. That makes the reported p = 0.03 too favorable and the lift probably too large. The team also looked at 12 metrics and 6 segments, and no main metric is stated. Treat "mobile up 9%" as an idea to test, not a finding.

3. **The test cannot say whether the change makes money.** An annual buyer pays once up front; a monthly buyer pays every 30 days, and no second payment could have happened in 9 days. An 8% price rise may cost later payments or cause refunds, none of which was measured. Running to the planned 28 days would not have fixed this.

4. **The money figure does not clear the change, or condemn it.** Revenue per visitor was down 1.7% with no range given. Our rough minimum range is about -8% to +5%. Also, revenue per buyer fell from about $133 to $122 (about 8%), which is odd when annual is shown first and monthly costs more. This is derived from your figures and assumes both use the same visitors and period.

The growth lead's case rests on a result that may be an artifact. The finance lead's case rests on a drop too uncertain to show harm.

## What to do

All of these are proposed; none has been carried out.

**Blocks the new test**

1. **Do this first:** split assigned and recorded visitor counts by group, day, device and browser, and check the configured split. Spend up to two working days (an assumed limit). If the logs cannot explain the gap, a named owner must sign off on the unexplained part and on new logging that records each visitor's group before any page loads.
2. Test the new setup: both pages, desktop and mobile, first visit, return visit, leaving mid-load, and buying each plan. Every case must pass.
3. Decide, by growth and finance together, and write down:
   - whether release needs a revenue **gain** or only **no loss bigger than a stated margin**, and the margin itself (accepting a margin means accepting a loss of that size);
   - the one measure: net revenue per assigned visitor over 360 days from first visit, after refunds, counting non-buyers as zero;
   - how long after first visit a purchase counts;
   - a pessimistic assumption about how many new-price monthly subscribers stay;
   - test length, a single final reading, any segments, and how returning visitors are handled.
4. Pull from existing billing data how long monthly subscribers stay, how much order values vary and how often refunds happen. Use these to size the test. A 5% margin needs at least about 196,000 visitors per group (about 29 days of traffic), 3% about 545,000 (about 81 days). These are minimums. If the time is too long, change the margin, duration or scope openly.

**Blocks release**

Before release, also explain the drop in revenue per buyer in the 9-day orders (plan mix, discounts, revenue logging), or record why it is judged noise.

5. Run at least 28 days in whole weeks. Follow each cohort through the purchase period plus 35 days, so the first monthly re-payment is seen. Read the value result once.
6. During the run: check the split daily and pause if it fails; check every charge matches the price shown; stop early only for harm or faults, never for success. Set refund and support limits beforehand.
7. Ship only if the revenue result passes under both the normal and pessimistic retention assumptions, with the other checks passing.
8. Before rollout, decide what happens to people already charged the new price if you reverse, and test that switching back works. Switching the page does not undo charges or complaints. Also name who will check retention after release.

**Can wait:** decide how to treat people already charged during the 9-day test, and look at their first re-payments as an early warning only. That does not justify shipping. Testing the new layout separately from the price rise is optional; add it only if shipping one without the other is a real choice.

## What would change this

- **Toward extending the old test:** logs show the unequal split was intended or a harmless counting error, and the data can be fully repaired. Even then, the early stop remains, so the extended result would only be supporting evidence.
- **Toward shipping:** a clean new test passes the rules above. Nothing in the current data can do this.
- **Toward dropping:** a clean test shows revenue below the agreed floor or a breach of refund or support limits, or the business will not accept the price rise at all. In the last case, you could still test the layout alone.
- **If there is no usable retention history:** 35 days cannot settle 360-day value. Then either observe longer, or a named decision-maker accepts a stated, sourced assumption. Otherwise keep the current page.

## How far to trust it

This rests only on the one-page summary. No code, logs, billing data or dashboards were seen, and nothing was run against data. The arithmetic on the reported figures was checked; the sample sizes and ranges are approximations. That the summary does not support shipping is a firm conclusion. Rerun rather than drop is a judgment: it assumes the business is still willing to raise the price if the evidence supports it. Three reviewers working separately all reached "rerun", which is not independent proof.

The full findings and checks are in the review record below.

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** RERUN.
- **Mode:** Mode A, relayed isolated workers. Strategy Mode, release stage, focused breadth.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not active, so 1C was skipped and there are no concepts. All 12 worker turns (1A, 1B, 2, 3) received, no retries.
- **Model-family mix:** not recorded; assume possible shared-family blind spots.
- **Artifact:** `task.md`, SHA-256 (as recorded in the trace) `8857ea66f6fc452d3bc9a62d94c5b3174d95fa988c9345fa05d0ec73a19cb8b3`.
- **Evidence scope:** readout read; decisive figures recomputed from it by the orchestrator (machine arithmetic, recorded after 1A; B5 sizing machine-checked). Later worker arithmetic is by hand. No data, logs or code inspected. All remediations and checks are Proposed; implementation unverified.

## 2. Prioritized action plan

All findings: support Source-Checked against `task.md` unless marked Unreviewed. That support covers the readout anchor, not the inferred consequence.

| ID / Priority / Round | Core synthesis | Concrete remediation | Basis / gate | Confidence / agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Split 61,200 / 59,300 against 50/50; cause unknown | Trace logs; pre-render assignment record | Observed; R1, R3 | High; all three |
| F-05 / P0 / 1A | First-purchase revenue cannot value recurring against annual billing | 360-day net value rule | Observed, Inferred; V | High; rule details revised |
| F-05a / P0 / 1B | Short windows favour annual if plan mix shifts | Same blocker as F-05 | Inferred; V | High; tilt unconfirmed |
| F-01a / P1 / 1A | Mismatch mechanism may bias outcomes; page fault could ship | Find cause; path matrix | Assumed, Inferred; R1, R2 | Low per cause |
| F-02 / P1 / 1A | Stop-on-significance invalidates nominal p; effect likely inflated | Fixed horizon, one read | Observed, Inferred; A | High |
| F-03 / P1 / 1A | 12 metrics, 6 segments, no stated primary | One predeclared primary | Observed, Inferred; A | Medium |
| F-06 / P1 / 1A | Revenue per converter $132.90 to $121.99 unexplained | Reconcile plan mix, discounts, logging | Inferred; R4 | Medium |
| F-07 / P1 / 1A | Revenue -1.7% has no interval or power | Interval and margin | Observed, Inferred; V | High |
| F-08 / P1 / 1A | No refund or support guardrail | Owner limits, weekly check | Observed gap, Assumed harm; R5 | Medium |
| F-13 / P1 / 1B | Value question may be underpowered | Size from billing variance | Inferred, Assumed; S | Medium |
| F-14 / P1 / 2 | Undefined "12 months" changes charge count | Days [0, 360), fixed clock | Inferred; V | High |
| F-15 / P1 / 2 | One rebill cannot show later price-driven churn | Stressed curve; post-release check | Inferred; V, R6 | Medium |
| F-04 / P2 / 1A | Mobile +9% apparently chosen after looking | Hypothesis only | Observed, Inferred; A | Medium |
| F-09 / P2 / 1A | Layout and price bundled | Optional third arm | Observed; A | High; Curlytron suggested P1 |
| F-10 / P2 / 1A | Visitor may see two prices | State persistence handling | Assumed, Unreviewed; A, R2 | Low |
| F-11 / P2 / 1A | Uneven weekdays, possible novelty | Whole weeks, 28 days minimum | Assumed, Unreviewed; A | Low |
| F-12 / P2 / 1B | Returning test visitors contaminate rerun | Predeclare exclude or keep arm | Assumed, Unreviewed; A | Low; Larrynator only |
| F-16 / P2 / 2 | Margin permits shipping a true loss up to m | Owners choose gain or non-inferiority | Inferred, Unreviewed; V | High; Larrynator raised |
| F-17 / P2 / 3 | No fixed purchase window leaves rebills unobserved | Fix W before launch | Inferred, Unreviewed; A | Medium; not cross-reviewed |
| F-18 / P2 / 3 | Passing split check does not prove unbiased arms | State residual; rely on R1, R2 | Inferred, Unreviewed; R1-R3 | High; not cross-reviewed |

## 3. Decision gates and first strike

**First strike:** the experiment owner splits assigned and recorded counts by arm, day, device and browser and checks configured allocation (two working days, Assumed). It decides whether this is a reporting error (possible repair and extension), a harness fault, or a page fault that must not ship. It assumes those logs exist; the readout does not show them.

All gates are Proposed, unexecuted, and block the stated path. Thresholds are Assumed / Provisional. Phase 3 items were not cross-critiqued. The F-06 reconciliation in R4 and the multi-device statement in A were written at synthesis without persona review.

| Gate | Method and accept condition | If it fails | Blocks; value |
| --- | --- | --- | --- |
| R1 Cause (F-01, F-01a) | Compare assignment, exposure, order logs; check allocation. Cause identified and fixed; "not reproducible" is not a pass | After the time box, a named owner signs any unexplained gap and new instrumentation, else no rerun | Rerun, release; makes results usable |
| R2 Path (F-01a, F-10) | Matrix P: 16 of 16 cells pass | Fix, rerun all cells | Rerun, release; catches page and counting faults |
| A Analysis plan (F-02, F-03, F-04, F-09, F-10, F-11, F-12, F-17) | Written, signed before launch: one primary (V), fixed size, ≥28 days whole weeks, one value read, segments, W, returning, multi-device and prior-test visitors, arm count | Do not launch | Rerun; prevents another unreadable result |
| S Sizing (F-13) | Variance (CV) from billing data; chosen m reaches 80% power, two-sided 0.05 | Change m, duration or scope openly, or keep current page | Rerun; avoids an inconclusive test |
| R3 Split in flight (F-01) | Daily chi-square, 1 df, cumulative assigned; p ≥ 0.001 every day and at end | Pause enrolment, diagnose, no outcome read; unexplained discards run | Release; detects recurrence |
| R4 Price and revenue integrity (F-06) | Daily: charged amount and plan match arm's displayed price, zero mismatches. Day 1-9 per-converter gap explained by plan mix, discounts, logging, or judged noise with reasons | Pause, correct charges; resolve before release | Release; protects buyers and the measure |
| V Value (F-05, F-05a, F-07, F-14, F-15, F-16) | Rule below passes in base and stressed cases | No ship; missing input is not a pass | Release; decides the question |
| R5 Harm stop (F-08) | Weekly conversion z > -3; refunds and support per assigned visitor within owner limits (open) | Stop enrolment; no ship from this run | Release; limits exposure |
| R6 Reversal (F-05, F-15) | Matrix V: 6 of 6 pass; signed buyer policy; named post-release retention check | Do not roll out | Release; bounds irreversible harm |

**Value rule**

- Day 0 is the visitor's first exposure; window [0, 360). W is the purchase window from day 0 (open). Purchases at t_p ≥ W count as 0 in both arms.
- Monthly charge k is due at t_p + 30k and counts only if t_p + 30k < 360. Annual is the one charge at t_p; renewal excluded.
- k = 0, 1 are observed (k = 1 collected by t_p + 35). If k = 1 is unpaid, k ≥ 2 = 0. Otherwise charge k = price × H_k/H_1 × λ.
- H_k is the sourced historical share still paying at charge k at the current price. λ = 1 for control. Treatment uses λ = 1 (base) and a predeclared λs < 1 (stressed).
- V_i is this cash net of observed refunds, less historical later-refund expectation; non-buyers are 0. V_arm = sum of V_i / assigned visitors. D = V_treatment / V_control - 1.
- Pass: lower 95% bound of D (two-sided, resampling whole visitors) > -m in base **and** stressed cases. If owners require a gain, replace -m with 0.
- Always report λ*, the treatment λ at which the pass just fails. Report uncertainty in the historical curve separately; the interval excludes it.
- Read once, after last enrolment + W + 35 days. Observed 35-day cash is reported but cannot pass alone.
- m, gain-or-no-loss, W, λs, clock and owner must be fixed before launch. No order variance: do not launch. No H_k: no pass unless a named decision-maker accepts a sourced assumption. No later-refund rate: predeclare a sourced one or hold. Incomplete cash records: no read; keep unpaid and unknown separate.

Calculation checks, all must hold:

| Case | Expected |
| --- | --- |
| Monthly, t_p = 0, all retained | 12 charges, days 0-330 |
| Monthly, t_p = 31, all retained | 11 charges, days 31-331 |
| Annual, t_p = 0 | 1 charge |
| First rebill unpaid | No modelled charges |
| Non-buyer | V_i = 0, still in denominator |
| Identical arms, λ = 1 | D = 0 |

**Sizing floors** (p = 0.031, equal order values, so CV = 0): n per arm = 2 × (2.8/m)² × (0.969 + CV²) / 0.031. m = 5%: about 196,000; 4%: 306,000; 3%: 545,000. At about 13,389 visitors a day, two arms: about 29, 46, 81 days. CV = 1 roughly doubles n (about 400,000 at 5%). For conversion alone, a 7% lift needs about 103,500 per arm. Power must not choose m; 5% is only a placeholder. Enrolment plus follow-up is 28 + W + 35 days, so at least 63.

**Matrix P (16 cells):** arm {control C, treatment T} × device {desktop D, mobile M} × scenario {S1-S4}, IDs C-D-S1 to T-M-S4. 30 synthetic trials per cell, excluded from results; all 30 must pass.

| Scenario | Expected, both arms and devices |
| --- | --- |
| S1 first visit, full load | One assignment, correct page and price, one exposure event |
| S2 return, same browser | Same arm and price, still one visitor |
| S3 leave before load completes | Assignment retained in that arm |
| S4 monthly and annual purchase, 15 each | One order, assigned arm, correct plan and amount |

**Matrix V (6 cells), test billing environment, 30 trials each, all pass, after switching back:**

| Cell | Case | Expected |
| --- | --- | --- |
| V1 | New visitor | Old page and price |
| V2 | Saw new price, did not buy | Old price |
| V3 | Checkout open during switch | Displayed price charged, or reconfirmation |
| V4 | Monthly buyer at new price | Next rebill follows written policy |
| V5 | Annual buyer at new price | No extra charge; recorded price follows policy |
| V6 | Pre-rollout subscriber | Rebill amount unchanged |

**Advisory screen, holds nothing:** on day 1-9 orders, count first-purchase plan mix by arm and the break-even later-survival multiplier, on recorded denominators and with 1,900 non-buyers added to treatment. Add first rebills once due, after confirming the price billed. An implausible break-even under both argues for removing the price rise from the rerun. No result permits shipping.

**Later hardening (non-blocking):** 24-month sensitivity with break-even annual renewal; third arm (annual-first at old price) if partial ship is an option; same-page A/A harness run if logs do not settle R1 (it tests the harness, not page exposure). If no pre-render assignment record exists, stop searching history and add one.

## 4. Evidence, mechanisms and adjudications

**Decisive figures** (from `task.md`): split chi-square 29.96, p 4.4e-8, treatment share 49.21%. Conversion z 2.17, p 0.0303, unpooled 95% interval +0.021 to +0.419 points (the reported p reproduces; the inference is what fails). Loss scenario (Assumed): 1,900 non-buyers restored to treatment gives 3.217% (+3.8%, z 1.17, p 0.24), RPV $3.92 (-4.8%). Revenue per converter $132.90 vs $121.99 (-8.2%). The RPV range of about -8% to +5% is a hand figure assuming equal order values.

**Mechanisms**

- F-01/F-01a: open causes include differential page load failure, redirect or logging loss, bot filtering, and an allocation never really 50/50. Only a pricing-page fault would ship; a harness fault would not.
- F-05/F-05a: annual books its whole term at once; monthly books one charge of up to twelve. The tilt favours treatment only if treatment moved buyers to annual, which F-06 gives a reason to doubt. Switching back does not undo charges, refunds or complaints (Inferred).
- F-06: losing non-buyers does not move revenue per converter, since the visitor denominator cancels. Differential loss of buyers or revenue records would.

**Principle check on the release rule** (assessed before ruling): First Principles: different billing cycles require one same-window value comparison per assigned visitor. SRP: one named owner for the plan; finance and growth own the margin. DRY: one written definition used by both leads. Rule change only, no new system state. Pre-render assignment (R1): denominator precedes treatment; the assignment component owns the record; analysis and split check read it.

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| A1 | No default three-arm design; F-09 stays P2 | Accepted; three arms only if owner wants partial ship |
| A2 | Tight margin "not testable" overstated | Accepted; it is underpowered; floor about 5.1-5.2% |
| A3 | Day 1-9 buyer follow-up is descriptive only | Accepted |
| A4 | Post-hoc boundary or disclosure does not restore error control | Accepted; old data supporting only |
| A5 | Page fault ships only if in the page | Accepted; F-01a revised |
| A6 | Value floor needs precision and sourced break-even | Accepted |
| A7 | Cash by day H favours annual below 12 months | Accepted as limit of observed cash |
| A8 | Follow-up 35 days, not 30 | Accepted, provisional |
| A9 | F-06 does not inherit non-buyer loss bias | Accepted |
| A10 | 26% multiplicity figure assumes unstated selection rule | Accepted; illustration only |
| B1 | Break-even beside cash decides nothing | Accepted; pass rule required |
| B2 | Do not assume equal retention across arms | Accepted |
| B3 | Window days [0, 360) from first exposure | Accepted; annual renewal does not enter |
| B4 | Also require point estimate ≥ 0 | Revised; gain or no-loss is an owner choice |
| B5 | Sizing figures | Revised to the floors above |
| B6 | F-05 and F-05a count | One P0 blocker |
| C1 | B3's 12 charges assumes purchase on day 0 | Accepted |
| C2 | Split failure: discard, or pause and diagnose | Pause and diagnose; unexplained discards |
| C3 | Time-box search versus cause must be identified | Time-box search; named owner signs any unexplained gap |

**Changes to the recommendation:** none in direction across phases. Extension was narrowed (A4) to supporting evidence only. The value measure moved from "cash by day H" to the 360-day rule (A7, B1-B3). Moebot's 365-day version was superseded by B3 (365 days holds 13 monthly charges). Curlytron noted that requiring a point estimate ≥ 0 would pass a truly neutral page only about half the time.

## 5. Finding dispositions and coverage

| ID (parent) | Worker aliases | Adjudication | Disposition |
| --- | --- | --- | --- |
| F-01 | L-1, CU-1, M-1 | Accepted | Unresolved (cause unknown); action planned |
| F-01a (F-01) | cause part of L-1, CU-1, M-1 | Revised (A5) | Unresolved; action planned |
| F-02 | L-2, CU-4, M-3 | Accepted | Action planned |
| F-03 | L-2, CU-5, M-3 | Accepted | Action planned |
| F-04 | L-4, CU-5, M-4 | Accepted (A10) | Action planned |
| F-05 | L-3, CU-2, M-2 | Revised (A7) | Action planned |
| F-05a (F-05) | M-10 | Accepted (B6) | Action planned |
| F-06 | L-3, CU-2, M-5 | Revised (A9) | Unresolved; action planned |
| F-07 | L-3, CU-2, M-6 | Accepted | Action planned |
| F-08 | L-5, CU-6, M-2 | Accepted | Action planned |
| F-09 | L-6, CU-3, M-7 | Accepted (A1) | Deferred unless partial ship wanted |
| F-10 | L-7, CU-7, M-9 | Pending | Action planned; multi-device case untested |
| F-11 | L-2, CU-4, M-8 | Pending | Action planned |
| F-12 | L-8 | Pending | Action planned |
| F-13 | K-1 | Accepted | Action planned |
| F-14 | K-2, M-11 | Accepted (B3) | Action planned |
| F-15 | L-9 | Accepted (B2) | Action planned; later churn stays residual |
| F-16 | L-10 | Pending | Unresolved owner decision |
| F-17 | L-11 | Pending | Action planned; purchases after W residual |
| F-18 | M-12 | Pending | Deferred: stated as residual beside the margin |

History retained: F-05 gained the reversal clause (from M-10's author, Moebot) and its "28 days shorter than one billing cycle" clause originated with Moebot alone, later agreed by others. F-01 keeps "never really 50/50" as an open cause. F-06's bias caveat was narrowed. F-13 stands as "may be underpowered"; 5.2% is a first-purchase lower bound.

**Coverage:** focused review of all of `task.md`. Examined: assignment integrity, stopping, multiplicity, metric validity, internal consistency, bundled treatments, unmeasured outcomes, sizing, billing horizon, rollout and reversal. Not examined: code, raw data, dashboards, logs, billing history, legal or consumer-protection aspects of price testing. No checks executed against data.

## 6. Unresolved disagreements and remaining blind spots

- **Open inputs:** prices, plan mix, historical retention, refund rate, order variance, margin, gain-or-no-loss choice, W, λs, guardrail limits, named owners. None of the value gate can be sized or passed without them.
- **Residuals:** annual renewal and value after day 360; price-driven churn after the first rebill; at about 375,000 visitors a p ≥ 0.001 split check tolerates a gap of about 2,000, which could inflate conversion by about 1% relative if all were lost non-buyers (F-18, hand).
- **Disagreement:** no worker recorded an unresolved objection to the verdict or rulings. Moebot had suggested P0 for the page-fault risk and accepted P1 given that R1 requires the cause.
- **Independence limits:** model families not recorded; agreement is not verification.
