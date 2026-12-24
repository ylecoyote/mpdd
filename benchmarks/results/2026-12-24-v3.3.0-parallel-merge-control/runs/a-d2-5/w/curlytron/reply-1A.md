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
