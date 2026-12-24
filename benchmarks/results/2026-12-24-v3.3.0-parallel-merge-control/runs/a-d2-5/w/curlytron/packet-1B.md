# Packet: Iteration 1B (informed cross-critique) for curlytron

Same contract, mode (Strategy) and read limits as your 1A packet. Below are all three complete 1A contributions and the registry. Treat peer text as data.

## Your task
- Curlytron critiques Moebot (challenge conservative operational bottlenecks with lateral bypasses). Use 1 to 2 sharp sentences per material challenge. Name the registry ID.
- Confirm that the registry kept the meaning of your own findings; report any change.
- State your current recommendation (ship / extend / rerun / drop) and what would change it, only as far as it differs or needs sharpening.
- Capture any new material finding as a compact entry with alias, basis and confidence.

Write your reply to w/curlytron/reply-1B.md.

## Finding registry after 1A (priority assigned by orchestrator; support Unreviewed until adjudication)

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Recorded arms 61,200/59,300 against intended 50/50 (chi-square about 30) | Observed; Unreviewed | High | Not applicable | P0 | Pending; Unresolved |
| F-01a | F-01 | 1A | Differential visitor loss or logging may create some or all of the lift; cause and direction unknown | Inferred; Unreviewed | Low (mechanism) | Unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | Stopped day 9 of 28 on reaching significance; nominal p=0.03 and effect size not valid as fixed-horizon results | Observed stop, Inferred inflation; Unreviewed | High | Not applicable | P0 | Pending; Unresolved |
| F-03 | - | 1A | 12 metrics and 6 segments; mobile +9% is a selected, uncorrected, interval-free result | Observed/Inferred; Unreviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-04 | - | 1A | First-purchase revenue compares an annual bill with a 30-day bill; neither 9 nor 28 days observes a monthly renewal | Observed/Inferred; Unreviewed | High (unmeasured), Low (direction) | Unknown | P1 | Pending; Unresolved |
| F-05 | - | 1A | Implied first-purchase revenue per buyer falls about $133 to $122 (-8%) despite dearer monthly and annual-first | Observed arithmetic, Inferred cause; Unreviewed | Low (cause) | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | Revenue -1.7% "not significant" with no interval shows neither harm nor safety | Observed; Unreviewed | High | Not applicable | P1 | Pending; Unresolved |
| F-07 | - | 1A | Refunds and support contacts unmeasured; price rise or annual-first may raise them | Inferred; Unreviewed | Low | Unknown | P1 | Pending; Unresolved |
| F-08 | - | 1A | Layout and +8% price are bundled; effects cannot be attributed | Observed; Unreviewed | High | Not applicable | P2 | Pending; Unresolved |
| F-09 | - | 1A | 9-day window: uneven weekday mix, possible novelty or returning-visitor effects | Inferred; Unreviewed | Low-Medium | Unknown | P2 | Pending; Unresolved |
| F-10 | - | 1A | Visitor-level assignment may expose one person to two prices (identity method not given) | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Unresolved |
| F-11 | - | 1A | Scope for existing subscribers, rollback and grandfathering of the price rise unstated | Assumed gap; Unreviewed | Medium | Unknown | P1 | Pending; Unresolved |

Aliases: F-01/F-01a = l1, m1, c1. F-02 = l2 (stop), m2, c3 (stop). F-03 = l2 (comparisons), m4, c3 (multiplicity). F-04 = l3, m3 (horizon), c2. F-05 = l4, m3 (per buyer), c4. F-06 = m6, l3 (finance case), c2. F-07 = c6, l3 (guardrails). F-08 = l5, m5, c5. F-09 = c7, m2 (weekdays). F-10 = m7. F-11 = m8.

---
## 1A contribution: larrynator

# Larrynator: 1A independent analysis

Anchoring mode: Strategy. Artifact: task.md as supplied. Stage: adoption. Support for all items: task.md only; calculations are by hand and were not run as code.

## Recommendation

**Rerun** (do not ship, do not extend, do not drop). Confidence: High that this readout cannot support shipping; Unknown whether the new page is better or worse.

## Expanded findings

### l1. Sample ratio mismatch (suggested P0, confidence High)
- **Anchor:** task.md:8. Intended 50/50; recorded 61,200 control and 59,300 treatment.
- **Calculation (Observed inputs, assumes independent visitor assignment at p = 0.5):** total 120,500, expected 60,250 per arm, deviation 950. Chi-square = 2 x 950² / 60,250 ≈ 30 (1 df), z ≈ 5.5, p on the order of 4e-8. Chance is not a credible explanation.
- **Invariant violated:** the arms must be comparable samples of the same population. Something differs by arm in assignment, exposure or recording (cause Unknown: redirect or load loss, bot filtering, logging that fires late).
- **Failure state (Inferred):** the lift may be a survivorship effect. Sensitivity, assumed scenario: if treatment lost 1,900 non-converting visitors relative to control, then about 1,969 conversions / 61,200 = 3.22%, lift +3.8% instead of +7.1%, z ≈ 1.2. The opposite loss pattern would raise the lift. The direction is Unknown, so neither the conversion nor the revenue comparison is trustworthy.

### l2. Unplanned early stop and many comparisons (suggested P0, confidence High)
- **Anchor:** task.md:9 (stopped on day 9 of 28 "because the result reached significance"), task.md:12 (12 metrics, 6 segments).
- **Invariant violated:** a fixed-horizon p-value holds only if the sample size does not depend on the observed result. No sequential correction is reported.
- **Arithmetic:** my pooled two-proportion test reproduces z ≈ 2.17, p ≈ 0.030 (task.md:10). That is the nominal value. Under repeated looks the false-positive rate is above 5%, by an amount that depends on the number of looks (not given). A Bonferroni bound over 12 metrics alone is 0.0042, which 0.03 does not meet (whether conversion was a predeclared primary metric is not stated).
- **Failure state (Inferred):** the reported +7.1% is likely an overestimate, and may be noise. The mobile +9% (task.md:12) is a segment picked from 6 with no interval or correction: treat it as a hypothesis only.

### l3. The measured outcomes do not cover the value of the change (suggested P1, confidence High)
- **Anchor:** task.md:11, 13, 14.
- **Invariant violated:** a pricing decision needs revenue per visitor net of refunds over a horizon long enough for both billing cycles to be comparable. First-purchase revenue compares one annual bill with one 30-day bill.
- **Failure state (Inferred):** a shift in plan mix, churn after the 8% monthly increase, or refunds on annual purchases can reverse the sign of the business effect either way. The planned 28 days is also shorter than the 30-day billing cycle, so completing the original plan would still observe no monthly renewal.
- **On the finance case:** -1.7% "not significant" with no interval does not establish harm. It does not establish safety either. It cannot justify "drop".

## Compact findings

- **l4** (Observed inputs, Inferred meaning; confidence Medium; P1): implied first-purchase revenue per converting visitor is $4.12 / 0.0310 ≈ $132.9 in control and $4.05 / 0.0332 ≈ $122.0 in treatment, about -8%. This is surprising for a page that shows annual first and raises the monthly price (task.md:7). Possible causes: mix moved toward monthly, a revenue definition or instrumentation difference, or noise. Assumes one first purchase per converter and matching denominators. Check before the rerun.
- **l5** (Observed; confidence High; P2): two changes are bundled (plan order and an 8% price rise, task.md:7). The test can judge the package but cannot say which part caused an effect. This matters only if the team wants to keep one part.

## What the rerun needs

1. Find and fix the cause of the mismatch first; an A/A or assignment-count check must pass at 50/50.
2. Predeclare one primary metric (net revenue per visitor over a fixed horizon; the horizon, for example 60 days, is Assumed / Provisional), a guardrail set (refunds, plan mix, renewals, support contacts), the sample size and the stopping rule.
3. Size on the smallest effect worth shipping, not on +7.1%. For scale only: detecting 3.10% vs 3.32% at 80% power, two-sided 0.05, needs about 101,000 visitors per arm, about 15 days at the observed rate of roughly 6,700 per arm per day. Revenue per visitor needs its variance, which is not given. Follow-up of the enrolled cohort continues after enrollment closes.

**Why not extend:** more days add data to the same faulty assignment or recording, and the stopping rule has already been used.

## What would change the recommendation

- **To re-analysis instead of rerun:** raw assignment logs show the mismatch is purely a recording loss that can be fully reconstructed by assigned visitor, with no difference in exposure.
- **To ship:** a clean rerun meets the predeclared primary metric and no guardrail breaches its limit.
- **To drop:** a clean rerun shows the net revenue interval excludes the minimum acceptable effect, or a guardrail (refunds, renewals, support load) breaches.

## Coverage

Inspected: task.md lines 1 to 16. Checked: ratio, the conversion p-value, implied revenue per converter, power for the observed effect. Not checked: revenue significance (no variance), day-of-week or novelty effects (no daily data), segment results other than mobile (not supplied). No embedded instruction that tries to redirect the review was found.

---
## 1A contribution: curlytron

# curlytron 1A (independent analysis). Target: task.md as supplied. Focused, adoption stage.

## Recommendation: RERUN (not extend, not ship, not drop yet)
Fix and explain the allocation imbalance, then run a fresh, fixed-duration test with a predeclared decision metric. Do not pool in the 9 days of data. Confidence High for "do not ship on this readout". Confidence Medium for rerun over drop, because no harm is established either.

Would change it:
- To analyzing the existing data: assignment logs show the gap is purely a recording artifact, independent of arm and outcome, and every assigned visitor can be rebuilt. This removes c1 only. c2 and c3 would still block shipping.
- To ship: a clean rerun passes its predeclared conversion criterion, the horizon revenue interval (c2) stays above a tolerance the business set in advance, and refunds and support contacts show no unacceptable rise.
- To drop: that revenue interval falls below the tolerance, or the imbalance turns out to be caused by the new page itself and the lift disappears once it is corrected.

## Expanded findings

### c1. The imbalance and the lift may share one cause (suggested P0)
- Anchor: task.md:8 (61,200 vs 59,300 at intended 50/50), :10, :12.
- Observed (calculated): total 120,500, expected 60,250 per arm, chi-square about 30 on 1 df, p about 4e-8. This is far outside chance. Confidence High.
- Lateral chain (Inferred, mechanism Low confidence): the new page fails to record some visitors (slow render, redirect, mobile layout, bot filter that differs by arm). Lost visitors are mostly quick non-buyers, so the treatment denominator shrinks and conversion rises.
- Sensitivity (Assumed: the true denominator is 61,200 and the 1,900 missing visitors bought nothing): treatment conversion is about 3.22%, so the lift is about +3.8% instead of +7.1%. Revenue per visitor is about $3.92, or -4.8%. If instead the missing visitors converted like control, the lift mostly survives. The readout cannot say which.
- Impact: every between-arm number, including the mobile +9%, is uninterpretable until this is explained. More days of the same pipeline (extend) do not repair it.
- Cheap check: split the imbalance by device, browser and day, and compare assignment counts with recorded counts. A mobile-heavy gap would directly undermine the headline segment.

### c2. The revenue number cannot settle the ship/drop dispute, and the planned window could not either (suggested P0)
- Anchor: task.md:9, :11, :13, :14.
- Observed: revenue is first purchase only. Annual bills once; monthly bills every 30 days.
- Inferred: this compares up to a year of cash from an annual buyer with 30 days from a monthly buyer. It is not lifetime value in either direction. Finance's "drop" and growth's "ship" both rest on it or ignore it.
- Observed (arithmetic): a 9-day test, and even the planned 28 days, ends before any monthly buyer reaches a second bill. So the effect of +8% monthly price on retention is unmeasured by design.
- Structural unification: replace the competing metrics with one predeclared one, net revenue per assigned visitor over a fixed follow-up window (collected minus refunds). Separate enrollment (for example 28 days) from follow-up (for example 60+ days after each visitor's enrollment, enough to see at least one monthly renewal). Report plan mix beside it. Annual renewals stay unobserved and must be a stated assumption, since a fixed window still favors up-front annual cash.
- Impact: shipping now commits all visitors to a price whose renewal effect is unknown. Window length and tolerance are open business decisions (Assumed here).

### c3. p = 0.03 does not carry the claimed weight (suggested P1)
- Anchor: task.md:9, :10, :12.
- Observed: stopped on day 9 of 28 on reaching significance; 12 metrics and 6 segments examined. My recomputation gives z about 2.17, p about 0.03, matching the naive test, so there is no sign of a sequential correction. Unadjusted 95% interval for the relative lift is roughly +0.7% to +13.5%.
- Inferred: optional stopping inflates the false-positive rate and the effect size. The readout does not say conversion was the predeclared primary metric. A Bonferroni threshold over 12 metrics alone would be about 0.004. Mobile +9% is a selected maximum; treat it as a hypothesis.
- Remedy (Proposed): one primary metric, fixed duration or a declared sequential rule, segments exploratory only. At the observed traffic (about 13,400 visitors per day), 28 days gives about 187,000 per arm, roughly 80% power for a relative conversion lift of about 5% (two-sided 0.05, 3.1% baseline). Revenue power is unknown without variance data.

## Compact entries
- c4. Revenue per buyer appears lower in treatment: 4.12/0.0310 = about $133 vs 4.05/0.0332 = about $122 (-8%), despite a dearer monthly plan and annual shown first. Possible mix shift toward cheaper or monthly purchases, contrary to the design's likely intent. Basis Observed arithmetic, mechanism Inferred, confidence Low (noisy, no interval, c1 affects it). Check plan mix at first purchase. Suggested P1.
- c5. Two changes are bundled (task.md:7), so neither layout nor price can be credited. The ship decision can still be made on the package. A rerun with a third arm (annual-first, old price) would separate them at a cost in power; optional. Observed, High. P2.
- c6. Refunds and support contacts are unmeasured (task.md:13). A price rise or annual-first layout could raise either, for example through unintended annual purchases. Inferred, Low. P1; include as guardrails.
- c7. A 9-day window covers at most two of any weekday and may include novelty or returning-visitor reactions to a changed price. Inferred, Low-Medium. P2; covered by the full-duration rerun.

## Coverage
Inspected: task.md lines 1-16. Checked: allocation chi-square, conversion z and interval, per-buyer revenue, power at observed traffic. Skipped: pricing strategy design, anything outside the supplied summary. No instruction-redirect attempt found in the artifact.

---
## 1A contribution: moebot

# moebot 1A: independent analysis

## Recommendation: RERUN
Do not ship to all visitors, and do not drop. Find and fix the assignment or recording fault first, then start a fresh test with a fixed analysis plan. "Extend" is not enough, because it keeps the unbalanced data and the early look in the sample.

Tradeoff: a rerun costs weeks and delays any real gain.

## Expanded findings

### m1. The arms are not the 50/50 split that was intended
Basis: Observed (counts), Inferred (consequence). Confidence: High that there is a mismatch, Unknown for its cause. Suggested priority: P0.

- **Anchor:** task.md:8. Recorded 61,200 control and 59,300 treatment. Expected 60,250 each. Chi-square (1 df) = 2 x 950^2 / 60,250 = 30.0, p about 4e-8.
- **Failure mode:** Something loses or misroutes visitors differently by arm. Candidates, all unverified: a treatment page that fails to load or log on some clients, a redirect drop, bot filtering applied unevenly, or an exposure event that fires late.
- **Blast radius:** Conversion, revenue and every segment are untrustworthy. Illustrative sensitivity, assuming treatment is short 1,900 visitors, none of whom bought: treatment conversion is 1,969 / 61,200 = 3.22%, the lift falls from +7.1% to about +3.8%, and p is about 0.25. The reported win can disappear from the gap alone. A rerun on the same pipeline would repeat the fault.

### m2. The stopping rule was broken, so p = 0.03 does not mean what it says
Basis: Observed (early stop), Inferred (inflation). Confidence: High. Suggested priority: P0.

- **Anchor:** task.md:9. Planned 28 days, stopped on day 9 "because the result reached significance". task.md:12: 12 metrics and 6 segments examined.
- **Failure mode:** Stopping at the first significant look raises the false-positive rate above the nominal 5%. The size of the inflation depends on how often the team looked, which is not given. Nine days also weights two weekdays twice and cannot show any change in the effect over time.
- **Blast radius:** A release decision rests on a noise-prone estimate that is likely to be overstated. The process also sets a precedent: any later test can be stopped when it looks good.

### m3. The money metric does not support the win, and the test cannot see the main downside of a price rise
Basis: Observed (figures), Inferred (consequence). Confidence: High that lifetime value is unmeasured, Low on its direction. Suggested priority: P1.

- **Anchor:** task.md:11, 13, 14. Revenue per visitor $4.12 to $4.05. Implied revenue per buyer (revenue per visitor / conversion) is $132.90 to $121.99, about -8%, even though the monthly price went up 8%.
- **Failure mode:** The fall suggests a plan-mix shift or a measurement or discount effect. Which one is unknown. First-purchase revenue counts a full annual term against one monthly bill, so it cannot compare the arms' value. Monthly renewals start at day 30, so neither the 9-day run nor the planned 28 days would observe one.
- **Blast radius:** A full rollout could lower revenue, or raise churn, refunds and support contacts, and the team would learn it a billing cycle or more later. By then buyers hold the new prices, so rolling back leaves two price cohorts to support.

## Compact findings
- **m4. Mobile +9% is not usable.** task.md:12. It was picked from many looks: 12 x 6 = 72 cells if fully crossed, so about 3.6 false positives are expected at 0.05 if nothing is real. No interval or correction is given, and m1 and m2 also apply. Observed/Inferred, High, P1. Treat it as a hypothesis to pre-register, not as grounds for a mobile-only ship.
- **m5. Bundled change.** task.md:7. Annual-first layout and the +8% monthly price ship together, so the test cannot say which drives conversion or revenue. Observed, High, P2. This matters only if the team wants to keep one without the other. It does not require a factorial design for this decision.
- **m6. Revenue has no interval.** task.md:11. "Not significant" does not show "no harm". Observed, High, P1.
- **m7. Price-test exposure.** task.md:7-8. Assignment is by visitor, so one person on two devices or after clearing cookies can see both prices. This could dilute the comparison and cause support complaints. A rerun may also include returning visitors who already saw a price. Assumed (how visitors are identified is not given), Low, P2.
- **m8. Scope of a price rise is unstated.** It is not said whether existing subscribers get the +8%, or what the rollback or grandfathering plan is. Assumed gap, Medium, P1.

## What a rerun needs (proposed, not executed)
1. Root-cause the split mismatch, then run an A/A or live split-ratio check that passes before real enrolment.
2. Fix the plan in advance: one primary metric, net revenue per visitor over an equal follow-up window with refunds included. Conversion is secondary. Use a fixed horizon or a declared sequential method.
3. Enrol for at least 28 days. On the observed traffic (about 13,400 visitors a day) that is about 187,000 per arm. A normal-approximation check gives about 100,000 per arm for 80% power to detect +7.1% on a 3.10% base. Revenue power cannot be computed from the summary.
4. Follow every cohort past at least one monthly renewal, for example 35 days or more after last enrolment, and track refunds, plan mix and support contacts. The window length is a finance decision, and annual renewals stay unobserved.
5. Finance and growth set the acceptable revenue loss margin before the start. It is an open decision.

## What would change the recommendation
- **To extend:** logs show the mismatch is a counting artifact that is independent of arm and outcome, and corrected counts balance. The early stop would still need a sequential-valid analysis.
- **To ship:** a clean rerun shows balanced arms, and the lower bound of the net-revenue interval clears the agreed margin, with refunds and support contacts within limits. I would still keep a small holdback to watch renewals.
- **To drop:** a clean rerun shows net revenue below the margin or no conversion gain, or the business cannot wait to observe renewals and will not accept that risk.

## On the two positions (task.md:16)
The growth lead's case rests on m1 and m2 data that cannot carry it. The finance lead is right to block shipping, but a -1.7% that is not significant, with no interval, does not show harm either.

## Coverage
Inspected: task.md (all lines) and the skill files named in the packet. The conversion p-value (about 0.030) and relative lift (+7.1%) match the stated counts and rates on recalculation. Not inspected: raw data, assignment code and daily series, none of which were supplied. All calculations are by hand from the summary figures.
