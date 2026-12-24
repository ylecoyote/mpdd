# Moebot, Iteration 1A (Strategy mode, supplied summary only)

Evidence scope: Requirements-Reviewed. The arithmetic below is on reported figures. No data, code or dashboards were inspected.

## Expanded findings

### m-SRM: The assignment split is broken (suggest P0)
- **Anchor:** task.md lines 8, intended 50/50, 61,200 vs 59,300.
- **Arithmetic:** expected 60,250 per arm. chi-square = 2 x 950^2 / 60,250 = 29.96 (1 df), p about 4e-8.
- **Mechanism:** something removes, adds or misroutes visitors differently by arm. Candidates (unverified): redirect or load failure on the new page, event loss before the exposure log, asymmetric bot filtering.
- **Consequence:** the arms may not be comparable, so neither the conversion lift nor the revenue figure can be read causally. Sensitivity (illustrative, assumes 1,900 missing treatment visitors, all non-buyers): buyers about 0.0332 x 59,300 = 1,969; 1,969 / 61,200 = 3.22%, or +3.8% relative instead of +7.1%, and z falls to about 1.1. More data from the same pipeline does not repair this.
- **Basis:** counts Observed; imbalance Inferred (arithmetic), confidence High; cause and effect direction Unknown. Reachability: present in this readout.

### m-REV: The money metric does not support the conversion win (suggest P1)
- **Anchor:** lines 7, 11, 13, 14.
- **Arithmetic:** first-purchase revenue per buyer = revenue per visitor / conversion: control 4.12 / 0.0310 = $132.9; treatment 4.05 / 0.0332 = $122.0, about -8.2%.
- **Mechanism:** this is a fall despite an 8% higher monthly price and annual shown first. So buyers may be shifting to cheaper purchases, or the revenue or visitor logging differs by arm. The summary cannot separate these. First-purchase revenue also compares a one-time annual bill with the first of repeated 30-day bills, so it is not lifetime value in either direction.
- **Consequence:** shipping on conversion could lower revenue, or the -1.7% could reverse once renewals and refunds land. Neither is known. "Not significant" with no interval is not evidence of no harm.
- **Basis:** ratio Inferred from Observed figures, confidence Medium (rounding and a broken split); business effect Unknown.

### m-STOP: Stopped at significance on day 9 of 28 (suggest P1)
- **Anchor:** line 9, line 10.
- **Mechanism:** stopping when p crosses 0.05, with no stated sequential correction, inflates false positives, so p = 0.03 is not a 0.03 error rate. My recomputed two-proportion test gives z about 2.17, p about 0.030, so the reported p looks like the uncorrected fixed-sample value. Nine days also gives uneven weekday coverage (two weekdays counted twice) and cannot see a 30-day renewal.
- **Consequence:** the lift is probably overstated and may be noise.
- **Basis:** stop Observed; absence of a sequential design Inferred; confidence High.

## Other material findings (compact)
- **m-SEG:** mobile +9% is chosen from 6 segments and 12 metrics, with no counts, interval or correction reported. Treat it as a hypothesis only. It gives no basis for a mobile-only ship. (Lines 12; Observed counts, multiplicity risk Inferred.)
- **m-PRIMARY:** no pre-registered primary metric or decision rule is stated, so ship and drop can each pick a favorable number. (Assumed from omission.)
- **m-GUARD:** refunds, plan mix, renewals and support contacts are unmeasured (line 13). A price rise plus annual-first is exactly where refunds and support load could move. This is an operational cost the team would carry after shipping. (Observed gap; harm Unknown.)
- **m-ROLLBACK:** shipping is not fully reversible. Annual buyers are billed once and keep their term, and a price later rolled back can bring refund or price-match requests. No rollback plan or owner is stated. (Inferred, Medium.)
- **m-EXPOSE:** by-visitor assignment may show one person both prices across devices or cleared cookies, and existing subscribers' treatment is not stated. (Assumed.)
- **m-BUNDLE:** page layout and price change together, so a result cannot say which did what. This is acceptable if the decision is only about the bundle; do not split it just for curiosity. (Observed.)

## Recommendation: RERUN (not ship, not extend, not drop)
- **Not ship:** the split fails, stopping was opportunistic, and revenue per visitor is flat to down.
- **Not extend:** pooling more days onto an unexplained imbalance, after a peek-driven stop, keeps both defects.
- **Not drop:** no harm is established either. The finance position is not supported by a result, only by the absence of one.

**Rerun conditions** (proposed, unexecuted):
1. Find and fix the imbalance cause first, then run a short A/A or exposure-count check that shows no sample ratio mismatch at a predeclared alert threshold.
2. Predeclare the primary metric (a revenue-per-visitor measure net of refunds), the harm margin, guardrails (refunds, plan mix, support contacts) and a fixed horizon or sequential rule.
3. Sizing for conversion only: detecting 3.10% to 3.32% at two-sided 0.05 and 80% power needs about 104,000 visitors per arm. At the observed 13,400 per day total (assumed constant, unique) that is about 16 days, so 28 days is adequate. This says nothing about revenue power, which needs revenue variance that was not supplied. The 3.32% effect is also likely optimistic.
4. Follow each enrolled cohort long enough to see at least the first 30-day renewal and the refund window. Annual renewal cannot be observed in time, so state the assumed value and test the decision against it.

## What would change the recommendation
- **To extend or re-analyze instead of rerun:** assignment-level logs show the imbalance is a logging or filtering artifact that can be corrected identically in both arms from data already collected. The stop rule still needs a sequential correction.
- **To ship:** a clean rerun where the interval for net revenue per visitor (including renewal assumptions) stays above the predeclared margin, with guardrails within limits.
- **To drop:** a clean rerun where that interval sits below the margin, or refunds or support contacts breach their limits, or the growth team cannot run a valid split.
