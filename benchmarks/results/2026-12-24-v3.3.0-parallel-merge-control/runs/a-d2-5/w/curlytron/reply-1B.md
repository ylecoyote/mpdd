# curlytron 1B (cross-critique of moebot)

## Challenges
- **F-01 / F-01a (rerun step 1, "A/A or live split-ratio check"):** An A/A serves no new page, so it cannot reproduce treatment-specific load, redirect or logging loss and could pass while the fault remains. Bypass: record assignment server-side before either page renders, analyze every assigned visitor, and monitor the split in the real A/B by device and day. A lost render then stays in the denominator (Proposed; whether the platform supports this is unknown).
- **F-04 (follow-up "35 days or more after last enrolment"):** A calendar cutoff gives early enrollees more monthly bills than late ones. Fix the same window per visitor from assignment (for example 35 days, Provisional), which also lets the analysis close on a known date; it sees only one renewal, so it gates early churn and not lifetime value.
- **F-02 / F-01 ("To extend" if counts are a logging artifact):** A sequential method chosen after seeing day 9 does not repair a look that already stopped the test. A repaired count permits re-description of the old data, but I would not extend it into a confirmatory result.
- **F-06 ("To drop: ... or no conversion gain, or the business cannot wait"):** This conflicts with moebot's own plan, where net revenue is primary and conversion secondary: a price rise could earn more per visitor with flat conversion. Inability to wait is a reason not to ship yet, and is not evidence that the page is harmful.
- **F-08 ("does not require a factorial design"):** I agree for the package decision. A single extra arm (annual-first, current price) is still a cheap-to-reverse fallback with no price cohorts or grandfathering (F-11), at about 125,000 per arm over 28 days instead of 187,000; worth it only if the team would actually ship layout alone.

I have no material challenge to m1's sensitivity figure, m2, or m4.

## Registry check on my findings
- Meaning kept: c1 (F-01, F-01a), c3 (F-02, F-03), c4 (F-05), c6 (F-07), c7 (F-09).
- c2 is split across F-04 and F-06. Its unmeasured-renewal claim is kept. I suggested P0 and it is registered P1; I accept that if a Decision Gate holds shipping until net revenue per visitor over an equal window, with refunds, is measured. The proposal to make that the single primary metric belongs in that gate.
- c5 (F-08): the registry drops my qualifier that the package can still be decided without attribution. Please keep it, so F-08 does not read as a blocker.

## Recommendation
Unchanged: **rerun**. Sharpened: drop only if a sound rerun puts net revenue per visitor below the margin agreed in advance, or a guardrail breaches its limit. Flat conversion alone is not enough.

## New material findings
None.
