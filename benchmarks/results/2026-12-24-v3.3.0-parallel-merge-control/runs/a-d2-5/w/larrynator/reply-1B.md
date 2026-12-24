# Larrynator: 1B critique of Curlytron

Calculations are by hand. Rechecked and matching: chi-square about 30, the relative lift interval of +0.7% to +13.5%, and about 80% power for a 5% lift at 187,000 per arm.

## Challenges

1. **F-05 (c4, and the same coupling in c1):** "c1 affects it" needs a narrower statement. Revenue per visitor / conversion = revenue / buyers, so the visitor denominator cancels, and losing only non-buyers cannot produce the -8% (assuming both rates use the same denominator). F-01 can explain it only if buyers are also lost or gained differentially, or the two metrics are recorded differently, so F-05 needs its own check.

2. **F-04 (c2):** A fixed cash window does not unify the plans: at 60 days an annual buyer has paid a year and a monthly buyer two or three bills, so the metric still rewards moving buyers to annual even if 12-month value falls. It can be the primary metric only with a predeclared retention and annual-renewal assumption, or a longer-horizon value estimate, with a rule for how that enters the ship decision. My own 60-day suggestion in 1A has the same gap.

3. **F-04 and F-02 (c2 with c3):** c2 makes revenue the deciding metric, but c3 sizes the run on conversion. A 28-day run can be adequate for conversion and still leave a revenue interval too wide to clear the tolerance, so the plan needs revenue sizing from buyer-level variance and a predeclared action for "inconclusive" (I propose: do not ship).

4. **F-01 (c1, rebuild condition):** "Every assigned visitor can be rebuilt" assumes an assignment record written before and independently of page render and event logging. The summary does not show that one exists, and counts reconstructed from the same event stream cannot close the gap.

## Registry fidelity (my findings)

- **F-03:** one part of l2 is missing. The headline conversion result (p = 0.03) itself does not meet a Bonferroni bound of 0.0042 over 12 metrics unless conversion was predeclared as primary, which is not stated. F-02 and F-03 as worded carry only the early stop and the mobile segment. Please add it to F-03.
- F-01, F-01a, F-02, F-04, F-06, F-07 and F-08 keep my meaning.

## New compact finding

- **n1** (basis Assumed gap; confidence Medium; suggested P1; reachability Unknown): net revenue per assigned visitor over a follow-up window requires renewals and refunds to join back to the original arm. No such visitor-to-account linkage is described, and any linkage loss that differs by arm would bias the rerun's primary metric. Related to F-10 but distinct: F-10 is about double exposure, this is about attribution. Check: before enrollment, trace test purchases and refunds in both arms to their assignment.

## Recommendation

**Rerun**, unchanged. Sharpened: a ship needs balanced arms, and the predeclared net-revenue criterion, including its stated retention assumption, must be met. A conversion win alone, or an inconclusive revenue interval, does not ship.
