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
