# Pricing page experiment: ship, extend, rerun or drop?

# Part 1: Decision brief

## Recommendation

**Rerun. Do not ship the new page now, and do not drop it.** First find out why the two groups came out unequal, then run a new test with its money measure, loss limit and length fixed in advance. Neither the growth lead's nor the finance lead's position is supported by this summary.

## Why

1. **The groups do not match the intended 50/50 split.** Control recorded 61,200 visitors and the new page 59,300. Chance does not explain a gap that size (about 4 in 100 million). The cause is unknown. If the new page loses some visitors before they are counted, conversion, revenue and segment results can all be skewed, in either direction. As an illustration only: if about 1,900 non-buyers went missing from the new-page group, the conversion lift would fall from 7.1% to about 3.8%, which would not be statistically significant.
2. **The test stopped early because it looked significant.** It ran 9 of 28 planned days. Checking and stopping like this produces false wins more often than the reported p = 0.03 suggests. With 12 metrics and 6 segments and no stated main measure, the mobile result (+9%) is only a lead to explore.
3. **The money question has not been measured.** Revenue counts a whole year's payment for annual buyers but only the first month for monthly buyers, and no renewals or refunds were seen. An 8% monthly price rise could lose money through cancellations that nobody has observed yet.
4. **The revenue dip does not show harm either.** The −1.7% per visitor has an uncertainty of at least about ±6%, so it shows neither damage nor safety.
5. **One odd signal needs explaining.** First-purchase revenue per buyer fell about 8% (from about $133 to $122, derived from the readout), despite the higher monthly price and the annual plan shown first. Possible causes are a shift to monthly or cheaper plans, a changed annual price or discount, or the unequal groups. This is inferred; the summary cannot tell them apart.

## What to do

All of these are proposals; none has been carried out. Steps 1 to 6 must be done before shipping.

1. **First: check the existing logs and what is being served now** (the log check is assumed to take about a day). Compare who was assigned to each page with who was recorded, by day, device and browser. Confirm what visitors have seen since day 9; if the new price is still live, it is reaching buyers without a decision. If there are no assignment logs, stop investigating and treat the old result as unusable.
2. **Agree the rules before launching anything.**
   - *Main measure:* revenue per visitor assigned to each page over 12 monthly billing periods, net of refunds, counting non-buyers as zero. It leaves out the renewal of annual plans at month 12.
   - *Loss limit:* finance states how much revenue loss per visitor, as a percentage of control, is tolerable. Allowing any tolerance means a page that loses slightly less than that could be shipped; if that is unacceptable, require proof of a gain.
   - *Longest wait:* how long the business will wait for an answer.
   - *Guardrails:* limits for refunds, support contacts and second-month retention.
   - *Scope:* if anyone would ship the price rise or the annual-first layout alone, test them separately. Otherwise test them together.
3. **Size the test from the loss limit, not from habit.** At current traffic, a 5% limit needs at least about 28 days of new visitors plus 30 or more days to see the first monthly renewal, so about two months. A 3% limit needs at least about 80 days of new visitors before that follow-up. These are optimistic minimums. If the need exceeds the longest wait, say the test cannot decide; do not loosen the limit after seeing data.
4. **Fix and prove the measurement.** Record each visitor's assignment on the server before the page loads and analyze everyone assigned. Make sure billing, refunds and renewals can be linked to that record; nothing shows they can today. Give each page its own price identifier. Run the pre-launch device and browser tests (details in the record). Feed the checks a deliberately broken data set and confirm they fail.
5. **Run the new test on the real new page.** Check the split at days 2 and 7 and at the end of enrollment. A test showing both groups the same page is not enough. If the check fails, stop enrolling, fix, and restart from zero. Run whole weeks for the planned length, or use an early-stopping rule declared in advance.
6. **Decide by the agreed rule, and plan the release.**
   - Ship only if the measure stays within the loss limit even under a pessimistic assumption about later cancellations, and guardrails pass.
   - Drop if it breaches the limit even under an optimistic assumption, or a guardrail fails.
   - Otherwise keep the current page and price.
   - Before any release, name who can roll it back, say how existing subscribers and new buyers at the new price are treated, and decide whether to hold back a comparison group.

Lower-priority follow-ups are left to the record: three items on ongoing monitoring, later renewals and cross-device tracking.

## What would change this

- **Extend instead of rerun:** the logs exist, link to purchases, show that the gap is a counting fault unrelated to who buys, and show what was served since day 9. The extension would still need an analysis that allows for the early look, plus renewal follow-up.
- **Ship:** a clean new test meets the ship rule above.
- **Drop:** a clean new test breaches the loss limit or a guardrail. Dropping is also reasonable if the business will not run a valid test and does not need the price change for other reasons. If the two changes were tested separately, only the failing one need be dropped.

## How far to trust this

Only the written summary was examined. No data, logs, code or live page was read or run, and the calculations were done by hand. "Do not ship or drop on this evidence" rests on facts stated in the summary. The cause of the unequal groups, the reason for lower revenue per buyer and the effect on cancellations are all unknown. The loss limit, test length and later cancellation assumptions are business choices or estimates. Even a good new test will observe only the first monthly renewal; finance has to accept the risk in later months explicitly. The reviewers all favored a rerun, but they were probably versions of the same model, so their agreement is weak confirmation.

*The findings, test conditions and disagreements are in the review record below.*

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** RERUN; hold ship and drop. Extend is available only if gate G1 passes.

| Item | Value |
|---|---|
| Execution mode | Mode A, isolated workers, relayed by the orchestrator |
| Active personas | Larrynator, Curlytron, Moebot; none missing |
| Not active | Shempomatic (decision on a supplied readout, not zero-based design) |
| Model-family mix | Not reported; assumed shared |
| Artifact | `task.md` readout as supplied; anchors lines 7–14 re-read at adjudication |
| Anchoring / stage / breadth | Hybrid; adoption; focused |
| Phases | 1A, 1B, lock (one issue), 2, 3 (triggered by F-01), synthesis |
| Evidence achieved | Readout statements Source-Checked; inferences by hand arithmetic; nothing executed |
| Excluded | Raw data, logs, routing configuration, code, live pages, external sources |

## 2. Prioritized action plan

All remediations and checks are Proposed. "Dissent" records named positions only; no label here claims consensus.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Sample ratio mismatch; outcomes possibly biased | Pre-render assignment record; delivery-path checks | Counts Observed; bias Inferred; G1, G3 | High mismatch, cause unknown |
| F-02 / P1 / 1A | Stopped on significance at day 9 of 28 | Fixed horizon or declared sequential rule | Observed; consequence Inferred; G2 | High; no challenge |
| F-03 / P1 / 1A | No primary metric; mobile result exploratory | One predeclared metric; others exploratory | Observed/Inferred; G2 | High; no challenge |
| F-04 / P1 / 1A | First-purchase revenue misses renewals, mixes billing periods | Twelve-period net value per assigned visitor | Gap Observed; effect unknown; G4 | High; Curlytron suggested P0, accepted P1 |
| F-05 / P1 / 1A | Revenue dip has no interval | Report interval against margin | Observed; floor Inferred; G4 | High; no challenge |
| F-06 / P1 / 1A | First-purchase revenue per buyer down about 8% | Report plan mix, charged prices by arm | Inferred; G4 | Medium; cause unknown |
| F-07 / P1 / 1A | Refunds, renewals, plan mix, support unmeasured | Guardrails with limits and windows | Observed; G4, G5 | High; no challenge |
| F-08 / P2 / 1A | Plan order and price bundled | Split only if either ships alone | Observed; G6 | High; revised from P1 |
| F-09 / P2 / 1A | Nine days: weekday mix, novelty, no billing cycle | Whole weeks; report by enrollment week | Observed/Inferred; G2 | Medium; week reporting unreviewed |
| F-10 / P2 / 1A | One person may see both prices | Sticky first assignment; report rate | Assumed; G3; cross-device residual | Low |
| F-11 / P2 / 1A | Subscriber treatment, support, rollback ownership unstated | Written release plan | Assumed; G7 | Low |
| F-12 / P1 / 1A | Full release loses control; reverting keeps past purchases | Record holdback decision; named rollback | Assumed; G7 | Medium; revised |
| F-13 / P1 / 1B | 28 days may not resolve the economic question | Derive duration from margin and variance | Inferred; G2 | Medium |
| F-14 / P2 / 1B | Current serving since stop unstated | Inspect routing now | Assumed; G1, G7 | Low |
| F-15 / P1 / lock | Margin rule can ship a slightly losing page | Finance accepts margin or requires superiority | Inferred; G2 | High; no persona challenge |
| F-16 / P2 / 2 | Old monthly buyers reach renewal from day 31 | Planning input only, if logs exist | Assumed; G1 | Low |
| F-17 / P1 / 3 | Billing data may not join to assignment | Build and test the join | Assumed; G3 | Medium; Moebot only |
| F-18 / P2 / synthesis | Twelve 30-day bills cover 360 days | State horizon in days | Inferred; G2 | No persona review |

## 3. Decision gates and first strike

**First strike:** reconcile existing assignment logs with recorded visitors per arm, split by day, device and browser, and read the serving history since day 9. Value: it is the only route to reusing the data, it may localize the mismatch, and it shows whether the price is live. Stop after one pass (about one day, Assumed) if no logs exist.

Every gate is **Proposed, not executed**, and blocks ship. Moebot drafted G1–G7; the orchestrator merged in Larrynator's formulas and Curlytron's checks. The merged wording had no further persona review.

| Gate (findings) | Decision and claim | Method | Acceptance | Value / if it fails |
|---|---|---|---|---|
| G1 (01, 14, 16) | Extend: existing arms comparable | Logs, outcome join, serving history | See G1 below | Saves a rerun / rerun |
| G2 (02–05, 09, 13, 15, 18) | Next test can decide | Signed predeclaration | See G2 below | Avoids undecidable test / do not launch |
| G3 (01, 10, 17) | Records complete | Matrix M, fault checks, live checks | See G3 below | Protects outcomes / no verdict |
| G4 (04–07, 13) | Change does not lose beyond margin | Value formula and interval | Decision rule below | Gives verdict / keep or drop per rule |
| G5 (07) | No unacceptable harm | Refunds, contacts, second payment, per visitor | Within G2 limits and windows (open) | Catches hidden cost / drop |
| G6 (08) | One change would ship alone? | Owner answers before launch | Answer recorded; added arm meets G4 | Avoids misattribution / only bundle may ship |
| G7 (11, 12, 14) | Release and reversal owned | Inspect routing; written plan | See G7 below | Limits harm / no release |

**G1.** Assignment logs exist and join to outcomes; the mismatch cause is shown to be independent of outcomes; serving since day 9 is known. Extension then also needs a sequential-valid analysis and renewal follow-up.

**G2.** Finance owns and names, before launch: the primary metric (below); margin m, or a superiority bar; the longest acceptable wait; guardrail limits and follow-up windows; the largest acceptable assigned-to-exposed gap. The experiment owner records: a duration computed from per-visitor value variance that fits the wait; whole-week enrollment; a fixed or sequential stopping rule; segments and other metrics as exploratory; results reported by enrollment week (orchestrator addition, unreviewed). The horizon is stated in days.

Duration floor, buyer-count noise only, 80% power, one-sided 2.5%, zero true effect, current traffic: enrollment days ≈ 28 × (5.0 / m%)², giving about 28 days at m = 5%, 80 at 3%, 178 at 2%. Add at least 30 days of renewal follow-up, plus retry and refund windows. Order-value variance and slower unique-visitor accrual lengthen this. For large m, whole weeks and follow-up govern.

**G3.**
- Invariant: one server-side record per visitor ID `(visitor_id, arm, t_assigned)`, written before render, sticky, never removed for lack of exposure. Exposure is a separate event. Every purchase, bill and refund is credited to the first arm and joins to the ID. Repeat visits count once; linked IDs seen in both arms stay under the first assignment, and the rate is reported.
- Test T1: chi-square (1 df) on assigned counts against 50/50; fail if p < 0.001 (provisional), overall and per device.
- Test T2: two-proportion test on exposed/assigned, treatment against control; fail if p < 0.001. The gap must also be within the G2 limit. Device and browser cells are diagnostic at 0.001 divided by the number of cells.
- Failure of T1 or T2 means no verdict: stop enrollment, discard, fix, restart with a new hash seed.
- Run on the real treatment delivery path at days 2 and 7 and at enrollment close. Detecting a repeat of the 3.1% one-arm shortfall with about 80% power takes about 68,000 assigned visitors (about 5 days); smaller or single-segment losses may be missed.
- Fault checks before launch: drop 3.1% of treatment records from synthetic data (T1 must fail); suppress 3% of treatment exposure events at planned size (T2 must fail); feed the decision calculation a known loss beyond m (it must not say ship). A check that passes its fault is void.
- Each arm sells its own price ID, so stops and reverts change new quotes only.

**Matrix M** (pre-launch test traffic), 54 cells: arm {A control, B treatment} × device {D desktop, P phone, T tablet} × browser {C Chromium, S Safari, F Firefox} × case {1, 2, 3}. Cell ID is arm-device-browser-case. The device and browser sets are provisional.

| Case | Expected in every arm, device and browser |
|---|---|
| 1: normal visit | One assignment and one exposure record; assigned page and price; test purchase joins |
| 2: leaves before render | Assignment record, no exposure record; visitor stays in the denominator |
| 3: return, same browser | Same arm and price; no second assignment counted |

30 trials per cell (1,620 in total); pass only if all 30 in each cell match. Zero failures would not show that loss never occurs. Cross-device and cleared-cookie exposure is not covered.

**G4: value and decision rule.** Charge k falls on day 30k, k = 0..11. A failed charge not recovered within grace period g counts as not retained.

```
V_i (currency per assigned visitor) = 0                             non-buyer
                                    = A_i - R_i                     annual buyer
                                    = P_i*(1 + sum_{k=1..11} S_k) - R_i   monthly buyer
A_i = annual charge; P_i = monthly price
R_i = refunds up to data lock = last enrollment + 30 d + g + refund window
s1_C, s1_T = observed first-renewal rate (payment 2), control / treatment
h_k = baseline survival curve from billing history (not supplied)
S_k = modelled share paying charge k+1; k = 1 is the observed rate
S_k(C) = h_k anchored at s1_C
rho = s1_T / s1_C
S_k(T) = S_k(C) * min(rho, rho^k) pessimistic; * max(rho, rho^k) optimistic
         capped at S_(k-1)(T)

D = mean V_T / mean V_C - 1
m = tolerated loss as a fraction of control, fixed before launch
[L, U] = two-sided 95% interval for D at data lock; resample visitors and
         recompute s1 and rho in each resample

drop: a guardrail fails, or U_opt < -m
ship: otherwise, L_pess > -m   (L_pess > 0 if superiority is required)
else (including equality): keep current page and price, inconclusive
mean V_C = 0, s1_C = 0, or monthly plans sold but no eligible monthly buyer
in an arm: rho undefined, inconclusive
```

Report plan mix and charged prices by arm; the annual price per arm must match the declared one. Renewal rates among monthly buyers are inputs, not the verdict, because plan choice happens after assignment. Later-month retention and the month-12 annual renewal need finance's named acceptance.

**G7.** Current serving confirmed; treatment of existing subscribers and price honoring for new buyers stated; rollback owner named; holdback decision recorded.

**Later hardening (non-blocking):** recurring A/A and automated sample-ratio alerts; follow the closed cohort through payments 3–12 and the month-12 renewal and compare with both scenarios; log cross-device exposure where accounts allow.

## 4. Evidence, mechanisms and adjudications

**Decisive calculations** (hand arithmetic; `task.md:8–14`):
- F-01: expected 60,250 per arm, deviation 950, χ² ≈ 30, p ≈ 4×10⁻⁸. Sensitivity (Assumed case): 1,900 missing treatment non-buyers gives 3.22% conversion, +3.8%, p ≈ 0.24. Missing buyers would bias the other way.
- F-02: the reported p matches a fixed-horizon test (difference 0.22 pp, z ≈ 2.17). Nominal 95% interval about +0.7% to +13.5% relative; optional stopping invalidates its stated error rate.
- F-05: relative SE at least √(1/1,897 + 1/1,969) ≈ 3.2%, so a half-width of at least about ±6%.
- F-06: $4.12 / 0.031 = $132.90; $4.05 / 0.0332 = $121.99.
- F-13: 3.2% × √(9/28) ≈ 1.8% at 28 days; 2.8 × 1.8% ≈ 5% margin.
- Break-even for orientation: with conversion and plan mix fixed, the 8% monthly rise breaks even on monthly buyers if expected payments fall by no more than 1 − 1/1.08 ≈ 7.4%. This is not an all-buyer break-even.

**Principle assessment, metric and gate proposals.** First Principles: arms must be compared in the same money unit and horizon per assigned visitor; missing exposure is visible only against a pre-render record. SRP: finance owns metric, margin, wait and residual acceptance; the experiment owner owns assignment and exposure records. DRY: one predeclared metric definition and one assignment record serve the ratio check, analysis, ship and drop. Extra arms for unbundling are justified only if one change could ship alone; otherwise they split traffic without decision use.

| Challenge | Ruling | Effect |
|---|---|---|
| A 60–90 day cash window still favors annual (Larrynator, Curlytron) | Accepted | F-04 remedy uses a common horizon per assigned visitor |
| A/A never serves the new page (Curlytron, Moebot) | Accepted | G3 tests the real treatment path and counts all assigned |
| Extension assumes logs and unchanged exposure (Moebot) | Accepted | Extend depends on G1 |
| Unbundling need not gate (Larrynator) | Accepted | F-08 P1 to P2; G6 conditional |
| Layout-first not clearly cheaper (Larrynator) | Accepted | Cost of either split unknown until power calculation |
| Losing control comes from a 100% release only (Curlytron) | Revised | F-12 narrowed; holdback cannot undo purchases; P1 kept |
| Unique visitors accrue slower than linearly (Moebot) | Accepted | Sizing figures are optimistic floors |
| Modeled churn could decide the verdict (Moebot) | Revised | Observed first renewal plus bounded scenarios |
| Retention model can supply the answer (Curlytron) | Revised | Model kept, bounded by observation and two scenarios |
| Control-price history says nothing about new-price retention (Moebot) | Accepted | History is baseline input only; residual named |
| Monthly-only renewal rates are selected after assignment (Moebot) | Accepted | Verdict is per assigned visitor |
| One renewal cannot test a break-even alone (Larrynator) | Accepted | Break-even needs a measured comparison |
| Annual price or discount change dropped as cause (Curlytron) | Accepted | Restored to F-06 |

**Changes to the recommendation:** none. All three initial contributions said RERUN. Debate changed the success metric, the extend condition, the integrity test and the sizing.

## 5. Finding dispositions and coverage

Support applies to the readout anchor only, not to causes or consequences. Priorities were set at registration; the only later change is F-08.

| ID | Parent / round | Basis; support | Reachability | Adjudication | Disposition | Origin aliases |
|---|---|---|---|---|---|---|
| F-01 | — / 1A | Observed counts, Inferred bias; Source-Checked | Bias unknown | Accepted | Action planned | L-1, C-1, M1 |
| F-02 | — / 1A | Observed, Inferred; Source-Checked | Not applicable | Accepted | Action planned | L-2, C-4, M2 |
| F-03 | — / 1A | Observed, Inferred; Source-Checked | Not applicable | Accepted | Action planned | L-2, C-5, M4 |
| F-04 | — / 1A | Observed structure; Source-Checked | Effect unknown | Revised (remedy, evidence need) | Action planned | L-3, C-2, M3 |
| F-05 | — / 1A | Observed, Inferred floor; Source-Checked | Not applicable | Accepted | Action planned | L-3, C-6, M6 |
| F-06 | — / 1A | Inferred; inputs Source-Checked | Unknown | Revised (cause added) | Action planned | L-3, C-2, M7 |
| F-07 | — / 1A | Observed; Source-Checked | Unknown | Accepted | Action planned | L-5, C-7, M3 |
| F-08 | — / 1A | Observed; Source-Checked | Not applicable | Revised (P1 to P2) | Action planned, conditional | L-6, C-3, M5 |
| F-09 | — / 1A | Observed, Inferred; Source-Checked | Unknown | Accepted | Action planned | L-4, C-8, M2 |
| F-10 | — / 1A | Assumed; Unreviewed | Unknown | Pending | Action planned; cross-device unresolved | C-9, M9 |
| F-11 | — / 1A | Assumed; Unreviewed | Unknown | Pending | Action planned | M8 |
| F-12 | — / 1A | Assumed; Unreviewed | Unknown | Revised | Action planned | M3 |
| F-13 | — / 1B | Inferred; inputs Source-Checked | Depends on margin, variance | Accepted | Action planned | L-7 |
| F-14 | — / 1B | Assumed; Unreviewed | Unknown | Pending | Action planned | MB-N1 |
| F-15 | — / lock | Inferred; Unreviewed | If margin rule adopted | Pending | Unresolved (finance decision) | Orchestrator |
| F-16 | — / 2 | Assumed; Unreviewed | Unknown | Pending | Deferred (needs logs) | Larrynator 2 |
| F-17 | — / 3 | Assumed; Unreviewed | Unknown | Pending | Action planned | Moebot N-1 |
| F-18 | — / synthesis | Inferred; Source-Checked (`task.md:14`) | Not applicable | Accepted | Action planned | Orchestrator |

**Coverage:** readout lines 7–14 reviewed for assignment, stopping, multiplicity, metric definition, guardrails, bundling, duration and release. This is a focused review, not an exhaustive one. No searches or executable checks were run.

## 6. Unresolved disagreements and remaining blind spots

- No open disagreement changes the verdict. Curlytron initially rated the metric gap P0; it stayed P1 with G4 holding the ship path. Larrynator's P2 position on bundling was upheld.
- **Open business choices:** margin or superiority, longest wait, guardrail limits, exposure-gap limit, acceptance of unobserved retention, whether either change would ship alone.
- **Missing inputs:** assignment logs, serving history, per-visitor value variance, plan mix, annual price or discount, retention history by plan, new-unique-visitor curve.
- **Untested residuals:** cross-device and cleared-cookie exposure; retention after the first renewal; month-12 annual renewal.
- **Shared-family limitation:** model families were not reported and are assumed shared, so agreement is not independent corroboration or verification.
