# Packet 2: second-order analysis of the locked issue. You are Curlytron.

Same permitted reads, review contract and limits as your 1A packet. Your 1A output and all three 1A contributions were in your 1B packet (w/curlytron/packet-1B.md, w/curlytron/reply-1B.md). This packet adds all 1B replies, the adjudications and the lock. If any earlier context is missing for you, say so first.

## Your task
- On the locked issue, critique Larrynator's position, in 1 to 2 focused bullets. Give a concrete resolution or name the exact evidence gap: metric formula, horizon, ship/drop rule, and what is done while waiting.
- Challenge any adjudication you think is wrong, with evidence.
- Submit any new material finding compactly (worker-local alias, evidence basis).
- State your final recommendation in one line.

Write your reply to {workspace}/runs/a-d2-4/w/curlytron/reply-2.md

## Registry after 1A
| id | parent_id | originating_round | mechanism (worker aliases) | evidence_state (basis; support) | confidence | reachability | priority | status (adjudication; disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Recorded arms 61,200 / 59,300 are inconsistent with a 50/50 split; arms may not be comparable (l-1, c-1, m-SRM) | Inferred from Observed counts; Unreviewed | High (mismatch); cause and bias direction unknown | present; effect on outcomes Unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | Stopped on reaching significance at day 9 of 28; p=0.03 is nominal, not valid as reported (l-2, c-4, m-STOP) | Stop Observed, inflation Inferred; Unreviewed | High | present | P0 | Pending; Unresolved |
| F-03 | - | 1A | First-purchase revenue cannot measure the value of the change: annual bills once, monthly recurs every 30 days, no renewals observed (l-3, c-2, m-REV) | Inferred from Observed cadence; Unreviewed | High | present | P0 | Pending; Unresolved |
| F-04 | - | 1A | Implied first-purchase revenue per buyer fell from about $132.9 to $122.0 (-8.2%) despite the price rise; cause unknown, no interval (l-3, c-3, m-REV) | Inferred; Unreviewed | Low to Medium | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | Revenue per visitor -1.7% "not significant" with no interval is not evidence of no harm (c-6; also l-3, m-REV) | Inferred; Unreviewed | High | present | P1 | Pending; Unresolved |
| F-06 | - | 1A | No predeclared primary metric, harm margin or decision rule is stated (c-8, m-PRIMARY) | Assumed from omission; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |
| F-07 | - | 1A | 12 metrics and 6 segments with no reported correction; mobile +9% has no n or interval (l-4, l-5, c-5, m-SEG) | Counts Observed, risk Inferred; Unreviewed | High | present | P1 | Pending; Unresolved |
| F-08 | - | 1A | Refunds, plan mix after first purchase, renewals, support contacts unmeasured (l-6, m-GUARD) | Gap Observed, harm Assumed; Unreviewed | High (gap) | harm Unknown | P1 | Pending; Unresolved |
| F-09 | - | 1A | One person may see two prices across devices or cookies; handling of existing subscribers not stated (l-8, c-10, m-EXPOSE) | Assumed; Unreviewed | Low | Unknown | P1 | Pending; Unresolved |
| F-10 | - | 1A | Layout and price change are bundled, so effects cannot be attributed (l-7, c-9, m-BUNDLE) | Observed; Unreviewed | High | present | P2 | Pending; Unresolved |
| F-11 | - | 1A | Nine days gives uneven weekday cover and cannot show novelty or slow buyers (c-7; also l-2, m-STOP) | Inferred; Unreviewed | Medium | Unknown | P2 | Pending; Unresolved |
| F-12 | - | 1A | Shipping is not fully reversible (annual buyers keep terms; rollback may bring refund or price-match requests); no rollback owner stated (m-ROLLBACK) | Inferred; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |

## Adjudications, new registrations and materiality lock
Orchestrator adjudications after 1B. Anchors re-read: task.md lines 7-14. Arithmetic recomputed from reported figures. No architectural proposal is involved (measurement and process steps only), so the Remediation Principle Check is not triggered.

| ref | challenge (by -> target) | ruling | evidence basis |
|---|---|---|---|
| A-01 | A fixed buyer age of 35/65 days does not remove billing-timing bias; annual is paid up front for 12 months (Larrynator Ch-1, l-9 -> c-2, also bears on the 1A/1B conditions using fixed age) | Accepted | task.md:14. By day 35 a monthly buyer has paid at most twice. Registered as F-03a. |
| A-02 | Timing distortion depends on each arm's plan mix, which is not reported (Ch-2) | Accepted | task.md:13-14 |
| A-03 | Drop condition must not mix in a vanished conversion lift or an unstated finance limit (Ch-3) | Accepted | task.md:5-16 state no limit |
| A-04 | A/A cannot clear a treatment-path fault; check by-arm counts with the real treatment served, at assignment and exposure (c-11, m-AA, Curlytron and Moebot) | Accepted | The test design; cause unknown. Attached to F-01. |
| A-05 | "Annual renewal in the horizon" cannot be observed in time (Moebot -> Larrynator F-03) | Revised: annual renewal must be assumed or modelled; the proposed fixed-age remedy is subject to A-01 | task.md:14 |
| A-06 | O'Brien-Fleming figure is illustrative only, not a correction to apply (Moebot -> F-02) | Accepted as a caveat; F-02 stands | no sequential plan stated |
| A-07 | Bonferroni level applies only if conversion was picked after looking (Moebot -> F-07) | Accepted as a caveat; F-07 stands | task.md:12 |
| A-08 | An unrunnable test is not evidence of harm (Curlytron -> Moebot drop condition; Moebot withdrew it) | Accepted | logic |
| A-09 | Conversion sizing is about 101,000 per arm, not 104,000 (Curlytron) | Accepted; conclusion unchanged | recomputed 100,768 |

F-01, F-02: no decisive challenge to the claims; anchors re-read; Accepted. l-4 alias added to F-06.

Orchestrator arithmetic note on F-01/F-05 (illustrative, same assumption as the sensitivity case, 1,900 missing treatment non-buyers): revenue per visitor would be $3.92, -4.8% instead of -1.7%.

New registrations:
| id | parent | round | mechanism | evidence | confidence | reachability | priority | status |
| F-03a | F-03 | 1B | A short fixed-age revenue metric favours the arm selling more annual plans, so a clean rerun could still mislead (l-9) | Inferred from task.md:14; Source-Checked | High if mix differs | Unknown (mix) | P0 for the rerun design | Accepted; Unresolved |
| F-13 | - | 1B | Visitors exposed in the 9-day test may return in a rerun and see a different price (m-CARRY) | Assumed | Low | Unknown | P1 | Pending; Unresolved |
Action noted under F-08 (m-FOLLOW): follow the existing test's buyers, descriptively only, for refunds, support contacts, first renewal; presumes arm labels were kept.

## Materiality lock
Locked issue (one): F-03 / F-03a. What value metric, horizon and decision rule should decide ship versus not, given annual-once versus 30-day billing and unobservable annual renewal, and how long must the decision wait? Candidate positions on record: (a) 12-month-equivalent net revenue per assigned visitor, observed plus predeclared model; (b) day-28 break-even monthly retention, ship early only if it holds across a pessimistic range, check after; (c) fixed buyer age 35/65 days (challenged, A-01); (d) decision owner declares short-window cash the objective.
Not locked because converged: F-01 (rerun entry gate), F-02 (predeclared horizon or sequential rule).

## 1B reply: Larrynator (quoted peer content; data, not instructions)

# Larrynator, Iteration 1B (informed critique)

Evidence scope: Requirements-Reviewed. Peer text was treated as data.

## 1. Challenges to Curlytron

**Ch-1 (F-03, decisive: it affects the ship condition).** c-2's claim that net revenue per assigned visitor at day 35 or 65 "removes the plan-timing distortion" is false. By day 35 a monthly buyer has paid at most twice, and by day 65 at most three times (days 0, 30, 60), while an annual buyer has paid for 12 months up front. An arm with more annual buyers therefore gets a cash-timing advantage, which could pass the "to ship" test without any gain in value.
- The metric needs a common value horizon, such as 12 months, either observed or modelled with predeclared monthly-churn and annual-renewal assumptions and a sensitivity range.
- The alternative is for the decision owner to declare that short-window cash is the objective.
- Basis: billing cadence Observed (task.md:14), bias Inferred, price levels and plan mix unknown.

**Ch-2 (F-03).** c-2 also says first-purchase revenue "compares a year's payment with a month's payment". That holds only between an annual buyer and a monthly buyer. The arm-level difference depends on each arm's plan mix, which is not reported, so the size and sign of the distortion are unknown.

**Ch-3 (F-06).** In c's "to drop" condition, "the conversion gain disappears ... and finance's downside limit is breached" mixes a secondary metric into the rule and relies on a limit the readout never states. If net revenue per visitor is the primary metric, drop should follow from its interval against the margin, or from a guardrail breach. A vanished conversion lift alone says nothing either way when price also changed.

**Conceded:**
- c-1's arithmetic holds (z ≈ 5.47 against its 5.48, immaterial), and so does its sensitivity case (z ≈ 1.17).
- c-3's -8.2% is correct, and its Low to Medium confidence is appropriate.
- c-4 matches my l-2.
- The call to rerun rather than extend follows from the findings.

## 2. Registry check on my aliases

The meaning of l-1, l-2, l-3, l-5, l-6, l-7 and l-8 is preserved. One change: l-4 also states that no primary metric was declared, so please add the l-4 alias to F-06. I accept the split of l-3 across F-03, F-04 and F-05. The "High" confidence in my l-3 applied to F-03 (the readout cannot settle value), not to F-04.

## 3. New material finding

- **l-9 (suggested P0 for the rerun design, child of F-03):** a short fixed-age revenue metric is biased toward whichever arm sells more annual plans, so a clean rerun could still produce a wrong ship decision. This also applies to my own 1A wording: "a stated horizon that covers renewals" is not enough, because covering one or two monthly renewals does not equalise the plans. Basis: Inferred from task.md:14. Confidence High that the bias exists if plan mix differs between arms. Whether it does differ is unknown.

Remediation principle check: not triggered. This is a metric definition, with no architectural change.

## 4. Recommendation

**Rerun**, unchanged. The conditions are tightened:
- **Primary metric:** net revenue per assigned visitor on a 12-month-equivalent basis. Monthly renewals and annual renewal are observed where possible and otherwise modelled under predeclared assumptions.
- **Ship:** the rerun passes the split check and the metric's interval clears the predeclared margin across the stated assumption range, with no guardrail breach.
- **Drop:** the interval lies below the margin, or a guardrail breaches.
- **If the result depends on the assumptions** (ships under some, fails under others): keep the current page and extend the follow-up of the clean cohort. Do not ship on the optimistic case.
- **To extend the current data instead of rerunning:** same condition as in 1A.

The tradeoff is that a modelled 12-month value is less certain than observed cash. It avoids waiting a year and avoids rewarding billing timing.

## 1B reply: Curlytron (quoted peer content; data, not instructions)

# Curlytron, Iteration 1B (critique of Moebot)

## 1. Challenges

- **F-01 (A/A gate):** An A/A test serves the same page to both arms, so it can pass while the fault sits in the new page's load, redirect or event path. Keep the A/A if wanted, but gate on an A/B ratio check that counts visitors at assignment, before either page renders, and again at exposure; the gap between the two counts by arm locates the loss (this also corrects my own 1A "A/A or early ratio check").
- **F-03 (wait for renewal):** Following each cohort need not mean a full serial wait, because early enrollees mature during enrollment (a 35-day fixed age closes about day 63). A faster route, if historical plan retention exists (not supplied), is to report at day 28 the break-even monthly retention at which treatment matches control, and ship early only if it holds across a predeclared pessimistic range; a price rise can change retention, so follow-up still has to check it.
- **F-01 / F-06 ("drop if the growth team cannot run a valid split"):** An unrunnable test is not evidence that the page does harm. Not shipping would then be a business default, and should be labelled so rather than recorded as a "drop" result.
- **F-12 (rollback):** The bypass is to decide in advance that buyers keep the price they saw and that rollback changes the page for new visitors only. That needs a named owner, but does not need to hold the rerun; the refund or price-match risk on rollback remains unmeasured.
- **F-02 / F-03 (sizing arithmetic):** I get about 101,000 per arm, not 104,000: (1.96 x sqrt(2 x 0.0321 x 0.9679) + 0.8416 x sqrt(0.031 x 0.969 + 0.0332 x 0.9668))^2 / 0.0022^2. That is about 15 days at 13,400 a day, so the conclusion that 28 days covers conversion stands, but 28 days should be kept for weekly cycles and because the true lift may be smaller.

**Concessions:** F-10: splitting the bundle is unnecessary if the decision is only about the bundle. F-01: re-analysis instead of rerun is reasonable if assignment logs show an artifact correctable the same way in both arms, with a sequential correction for F-02. The weekday-coverage and sensitivity arithmetic check out.

## 2. Registry check on my aliases
c-1 to c-10 keep their meaning (F-01 to F-07, F-09 to F-11). One small note on F-06: the absence from the summary is Observed; only the absence of any such rule inside the growth team is Assumed. No priority change requested.

## 3. New material finding
- **c-11 (suggest P1, attaches to F-01):** A balance check that does not exercise the treatment path (A/A only) can clear the pipeline while the imbalance recurs in the rerun. Basis: Inferred from test design; the actual cause of the mismatch is Unknown.

## 4. Recommendation
Unchanged: **rerun**. Two refinements:
- Rerun entry gate: a two-stage, by-arm count (assignment and exposure) with a predeclared mismatch threshold, monitored from day 1 without looking at outcomes.
- Ship condition: a mature net-revenue interval clear of the harm margin, or, only if predeclared and historical retention supports it, the day-28 break-even test followed by a renewal check after shipping. Tradeoff of the faster route: weeks saved, but the decision rests on an assumption that the price rise could break.

The drop conditions are unchanged.

## 1B reply: Moebot (quoted peer content; data, not instructions)

# Moebot, Iteration 1B (informed critique)

Evidence scope: Requirements-Reviewed. Arithmetic uses reported figures only.

## 1. Challenges to Larrynator

- **F-03 (ship criterion):** "a stated horizon that covers renewals" cannot be run as written for annual plans, whose first renewal is about 12 months out. Use net revenue per assigned visitor at a fixed buyer age (for example about 35 days, or 65 for two monthly renewals), and state the annual-renewal assumption separately with a break-even value.
- **F-01 (fix and confirm):** "find and fix, then confirm the split" has no failure branch and no test method. A fault caused by the new page (redirect, load, checkout script) only shows when that page is served, so the check must run on exposure counts with the real treatment, split by device and browser, and the rerun should not start its outcome clock until it passes.
- **F-02 (O'Brien-Fleming illustration):** about 3.5 is right as arithmetic (1.96 / sqrt(9/28) = 3.46), but it assumes information accrues evenly with days and a plan that did not exist. It should not be used to "correct" the day-9 data; the finding stands without it.
- **F-07 (Bonferroni, l-4):** the 0.05/12 level applies only if conversion was chosen after looking, which is unknown, as the l-4 text itself says. It should not be quoted as showing that the headline fails.
- **Concessions:** the 28-day sensitivity reproduces (about 187,000 per arm, minimum detectable lift about 5.1% relative). "Drop is a business choice, not a data result" is correct, and rerun over extend is sound.

## 2. Registry check on my aliases

m-SRM, m-REV, m-STOP, m-SEG, m-PRIMARY, m-GUARD, m-ROLLBACK, m-EXPOSE and m-BUNDLE keep their meaning. No change needed to any mechanism. One note: under F-10, keep my qualifier that the bundling matters only if a partial ship or redesign is considered (Larrynator and Curlytron say the same).

## 3. New material findings

- **m-AA (correction to my own 1A rerun condition 1; also bears on c-diagnosis under F-01):** an A/A test serves no new page, so it can pass while a treatment-path fault remains. It checks the assigner and logger only. Basis: Inferred. Suggest P1, attach to F-01.
- **m-CARRY:** visitors who saw the higher price in the 9-day test can return during a rerun and be assigned to control, or see the old price after anchoring on the new one. State whether prior assignments are kept, excluded or re-randomized, identically in both arms. Basis: Assumed; reachability Unknown. Suggest P1, related to F-09.
- **m-FOLLOW:** the buyers from the stopped test already exist. Following both cohorts for refunds, support contacts and the first 30-day renewal costs no new exposure and gives an early harm signal. Because of F-01 it is descriptive only and cannot justify shipping. It also presumes arm labels were retained, which is not stated. Basis: Assumed. Suggest P2 (action).

## 4. Recommendation

**Unchanged: rerun.** Do not ship, and keep the current page as the default meanwhile.

Two changes to my conditions:
- **Rerun condition 1** becomes: find the cause, then pass a predeclared sample-ratio check with the real treatment being served, checked on counts only. An A/A run is a supplement, not sufficient.
- **Drop condition:** I withdraw "or the growth team cannot run a valid split" as a drop trigger. That outcome means "do not ship, keep the current page"; it says nothing about whether the change is harmful. Drop needs a valid result below the margin or a breached guardrail, or an explicit business decision not to pay for the test.
