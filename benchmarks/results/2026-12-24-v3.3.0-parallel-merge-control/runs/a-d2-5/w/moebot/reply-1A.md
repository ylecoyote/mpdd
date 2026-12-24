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
