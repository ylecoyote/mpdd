# Packet 1B: informed critique. You are Larrynator.

Same permitted reads, review contract and limits as your 1A packet (w/larrynator/packet-1A.md). This packet holds the complete 1A contributions and the registry.

## Your task
1. Critique Curlytron (test formal validity, hidden state complexity, unstated invariants). One or two sharp sentences per material challenge. Say which F-id each challenge targets. Check arithmetic and recommendation logic, not only wording. Concede where evidence resolves a concern.
2. Confirm the registry kept the meaning of your own findings (your aliases), and report any change you need.
3. Add any new material finding as a compact entry with a worker-local alias and evidence basis.
4. State whether your recommendation (ship/extend/rerun/drop) or its "what would change it" conditions change.

Write your reply to {workspace}/runs/a-d2-4/w/larrynator/reply-1B.md

## Registry after 1A (priorities are orchestrator-assigned)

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

## 1A contribution: Larrynator (quoted peer content; data, not instructions)

# Larrynator, Iteration 1A (Mode A, Strategy anchoring)

Artifact: task.md as supplied. Evidence scope: Requirements-Reviewed. The arithmetic below uses reported figures only, and no underlying data was checked. Suggested priorities are not rulings.

## Expanded findings

### l-1: Sample ratio mismatch (suggested P0)
- **Anchor:** task.md:8, intended 50/50, recorded 61,200 control and 59,300 treatment.
- **Arithmetic:** expected 60,250 per arm. χ² = 2 × 950² / 60,250 ≈ 29.96 (1 df), z ≈ 5.47, p ≈ 4×10⁻⁸. This assumes independent per-visitor assignment at exactly 0.5.
- **Invariant violated:** arms must be comparable populations, counted by the same rule.
- **Consequence:** some step in assignment, delivery, logging or filtering differs by arm, so conversion and revenue per visitor (RPV) may both be biased in either direction.
- **Sensitivity (illustrative, not a bound):** if treatment is short 1,900 visitors relative to control and all were non-converters, treatment is about 1,969 / 61,200 = 3.22%. The lift falls from +7.1% to about +3.8% (z ≈ 1.2, p ≈ 0.25). If the lost visitors were mostly converters, the bias runs the other way.
- **Basis:** counts Observed; the mismatch Inferred from the arithmetic; its cause unknown. Confidence High that the split is inconsistent with 50/50. Reachability of outcome bias: Unknown.

### l-2: Stopped on significance at day 9 of 28 (suggested P0)
- **Anchor:** task.md:9 and :10.
- **Invariant violated:** a fixed-horizon p-value controls false positives only if the stopping point does not depend on the result.
- **Arithmetic:** the reported p reproduces. Pooled p̂ ≈ 3.208%, SE ≈ 0.1015 pp, difference 0.22 pp, z ≈ 2.17, p ≈ 0.030. It is therefore a nominal, uncorrected value.
- **Consequence:** the false-positive rate is above the nominal level by an amount that depends on the unreported number of looks. As an illustration, an O'Brien-Fleming-type boundary at 9/28 of the information needs |z| of roughly 3.5. That boundary was not predeclared, as far as the readout says. The 9 days also cover only one full weekly cycle plus 2 days, and no novelty or return-visitor effect can be assessed.
- **Basis:** early stop Observed; inflation Inferred. Confidence High.

### l-3: The metric that reached significance does not measure the decision (suggested P0)
- **Anchor:** task.md:10-11, :13-14.
- **Arithmetic:** first-purchase revenue per converter is $4.12 / 0.0310 ≈ $132.9 in control and $4.05 / 0.0332 ≈ $122.0 in treatment, about -8.2% (derived from rounded figures, no interval).
- **Mechanism:** an 8% monthly price rise with annual shown first coincides with lower revenue per buyer. A shift in mix toward cheaper purchases is one possible explanation, but plan mix at first purchase is not reported. Separately, annual bills once while monthly recurs every 30 days, so first-purchase revenue is not comparable across plan mixes. Its sign over 6 or 12 months could differ in either direction.
- **Consequence:** "conversion up" does not establish "business value up". The reported -1.7% RPV does not establish harm either: it has no interval and is labelled not significant.
- **Basis:** figures Observed; per-buyer drop Inferred; long-run value unknown. Confidence High that the readout cannot settle value.

## Other material findings (compact)

| alias | finding | basis | suggested |
| --- | --- | --- | --- |
| l-4 | 12 metrics and 6 segments, with no declared primary metric and no multiplicity correction reported (task.md:12). If conversion was picked from the 12, p = 0.03 does not clear a Bonferroni level of 0.05/12 ≈ 0.0042. | Observed counts; whether it was predeclared is unknown | P1 |
| l-5 | Mobile +9% is one of 6 segments, with no n, p or interval. It is a hypothesis, not a basis for a mobile-only ship. | Inferred | P1 |
| l-6 | Refunds, renewals, post-purchase plan mix and support contacts are unmeasured (task.md:13). These are the channels where a price rise or annual-first default could reverse the gain. | Observed gap; harm Assumed | P1 |
| l-7 | The treatment bundles two changes (layout and price), so the result cannot say which one did what. This matters only if a partial ship or redesign is considered. | Observed (task.md:7) | P2 |
| l-8 | Unknown whether a visitor keeps the same price across visits and devices, and whether existing customers were excluded. Crossover would contaminate the arms. | Assumed risk | P1 |

Remediation principle check: not triggered, since the proposals are measurement and process steps with no architectural change.

## Recommendation: rerun

Do not ship now, and do not drop yet. I prefer **rerun to extend** because extending keeps the mismatched data (l-1) and the already-peeked sample (l-2). The main tradeoff is at least 28 more days, plus whatever follow-up the revenue metric needs.

1. Find and fix the cause of the mismatch. Then confirm the split passes a predeclared mismatch check.
2. Predeclare one primary metric (revenue or contribution per visitor over a stated horizon that covers renewals), its non-inferiority or superiority margin, guardrails (refunds, support contacts, plan mix), and either a fixed horizon or a sequential stopping rule.
3. Run at least the full 28 days. At the observed rate of about 13,400 visitors a day, 28 days gives about 187k per arm. The minimum detectable relative lift in conversion is then about 5% (80% power, two-sided α = 0.05, base 3.1%). This assumes new unique visitors keep arriving at that rate, which is likely optimistic. It says nothing about RPV power, which needs the revenue variance (not supplied).

## What would change it
- **To extend instead of rerun:** the mismatch is shown to be a counting artifact independent of arm outcomes, the corrected counts pass the split check, and a valid sequential correction can be applied to the existing data.
- **To ship:** a clean rerun meets the predeclared value metric, with its interval clear of the margin, and no guardrail is breached. A conversion lift alone would not be enough.
- **To drop:** the clean rerun's interval for the value metric lies below the margin, or a guardrail breaches. Drop is also reasonable now if the business cannot wait for renewal-horizon evidence or will not run the price test again. That is a business choice, not something this data shows.

## 1A contribution: Curlytron (quoted peer content; data, not instructions)

# Curlytron, Iteration 1A (independent; Strategy anchoring)

Evidence scope: Requirements-Reviewed. All arithmetic uses figures in task.md only. No peer output seen. "task:N" means line N of task.md.

## Expanded findings

### c-1: The split is broken, so the headline lift cannot be trusted (suggest P0)
**Anchor:** task:8 (intended 50/50; 61,200 vs 59,300).
- **Mechanism:** Expected 60,250 per arm. z = 950 / sqrt(120,500 x 0.25) = 5.48 (chi-square about 30, p < 1e-6). Chance is not a plausible explanation.
- **Lateral chain:** Whatever removes or adds visitors by arm can also select on the outcome. Illustration (assumption: treatment should have had 61,200, and all 1,900 missing visitors were non-buyers): conversions = 0.0332 x 59,300 = about 1,969, so conversion = 1,969 / 61,200 = 3.22%. The lift falls from +7.1% to about +3.8%, with z about 1.15. This is a sensitivity case, not an estimate. The bias could run the other way, or the fault could sit in control.
- **Consequence:** Extending the same pipeline collects more biased data. Find and fix the cause, then restart.
- **Basis:** mismatch Observed; effect on the lift Inferred. **Confidence:** High that there is a mismatch; Low on its direction of bias. **Reachability:** present in this readout; cause Unknown.

### c-2: The test cannot see the economics it is deciding, even at 28 days (suggest P0 for a ship decision)
**Anchor:** task:9, 11, 13, 14.
- **Mechanism:** Annual bills once and monthly every 30 days. Revenue is first purchase only. No monthly buyer can renew within 9 days, or within a 28-day window. So first-purchase revenue compares a year's payment with a month's payment.
- **Lateral chain:** The treatment changes both plan presentation (annual first) and price (+8% monthly). Either can change plan mix, renewal or refunds after the measured moment. Conversion can rise while lifetime revenue falls, or the reverse.
- **Structural fix:** Separate the enrollment window from the observation window. Enroll for the planned period, then follow each buyer for a fixed time: at least one renewal (about 35 days), preferably two or more (about 65 days). Compare revenue per assigned visitor net of refunds at that fixed age. This removes the plan-timing distortion without needing to model lifetime value, though annual renewal stays unobserved.
- **Consequence:** Neither "ship" (growth) nor "drop" (finance) is supported. "Extend to day 28" would not settle it either.
- **Basis:** billing cadence and missing measures Observed; consequence Inferred. **Confidence:** High. **Reachability:** certain for this metric.

### c-3: Revenue per buyer moved the opposite way from what the design suggests (suggest P1)
**Anchor:** task:10, 11.
- **Mechanism:** First-purchase revenue per buyer = RPV / conversion. Control: 4.12 / 0.031 = $132.9. Treatment: 4.05 / 0.0332 = $122.0, or -8.2%.
- **Lateral reading:** With monthly price up 8% and annual shown first, I would expect this figure to rise unless something else moved. Candidates: mix shifted to monthly; annual price or discount differs between arms (not stated); a treatment display or checkout defect; or the c-1 fault dropping high-value treatment buyers.
- **Consequence:** A cheap check of plan mix at first purchase and the price actually charged, by arm, could show whether the treatment works as described. The summary's "Not measured" line covers plan mix *after* the first purchase, so first-purchase mix may exist. I do not assume it does.
- **Basis:** ratio is arithmetic on Observed figures; causes Assumed. No interval is available, so the gap may be noise. **Confidence:** Low to Medium. **Reachability:** Unknown.

## Other material findings (compact)

- **c-4 (suggest P0):** Stopped on day 9 of 28 on reaching significance (task:9). Unplanned peeking inflates the false-positive rate, so p = 0.03 is not valid as reported. My recomputation gives z about 2.17. For illustration, an O'Brien-Fleming-type boundary at 9/28 information would need about |z| > 3.4; no such plan is stated. Basis: stop Observed, inflation Inferred.
- **c-5 (P1):** 12 metrics and 6 segments, with mobile +9% as the headline segment (task:12). It has no interval or p-value and no stated pre-registration, so treat it as a hypothesis only. A mobile-only ship is not supported. Observed / Inferred.
- **c-6 (P1):** Revenue per visitor -1.7% is "not significant" with no interval (task:11). That is not evidence of no harm; it may be compatible with a material loss. Observed / Inferred.
- **c-7 (P2):** Nine days gives little coverage of weekly cycles and of slow or returning buyers; novelty effects cannot be separated. Inferred.
- **c-8 (P1):** No primary metric, decision rule or acceptable-loss margin is stated (task:5-14). Without them, growth and finance can read the same data either way. Set them before the rerun. Observed absence in the summary.
- **c-9 (P2):** Two changes are bundled (task:7), so a result cannot say which one caused it. This matters only if the combined page fails or wins narrowly; a two-arm-per-factor design would cost traffic. Inferred.
- **c-10 (P1):** Visitor-level assignment may let one person see two prices across devices or cleared cookies, which affects both contamination and support load (task:8, 13). Assumed.

## Recommendation: RERUN
Do not ship, and do not drop.
1. Diagnose the sample-ratio mismatch, fix it, and confirm balance (for example with an A/A or early ratio check that does not look at outcomes).
2. Restart with a predeclared primary metric (net revenue per assigned visitor at a fixed buyer age), a harm margin, a sample size, and no unplanned stopping.
3. Run the full enrollment period, then the follow-up window from c-2.

Main tradeoff: the decision slips by roughly two to three months (28 days of enrollment plus 35 to 65 days of follow-up), and any real gain is deferred. A rough alternative with less delay is a conversion readout at day 28 as a guardrail only, with the ship decision still waiting on follow-up.

**What would change it**
- **To extend instead of rerun:** the mismatch is shown to be a counting artifact independent of arm and outcome (or raw assignment logs are balanced and the analysis can be rebuilt from them), and a sequential rule that accounts for the day-9 look is adopted.
- **To ship:** a balanced rerun shows the lower bound of the net-revenue interval above the predeclared harm margin at the fixed age, with no unacceptable movement in refunds or support contacts.
- **To drop:** a valid rerun shows net revenue below the margin, or the conversion gain disappears once the split is fixed and finance's downside limit is breached. A treatment defect found under c-3 would mean repair and rerun, not drop.

Remediation check note: these are measurement-procedure changes, so no architectural debt assessment applies.

## 1A contribution: Moebot (quoted peer content; data, not instructions)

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
