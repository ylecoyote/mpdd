# Phase 1B packet: Larrynator (informed cross-critique)

Your specification is skill/agents/larrynator.md; shared rules are skill/references/evidence.md and validation.md; the target is task.md. Same review contract as 1A (Strategy Mode, release stage, focused, read-only, no browsing, no execution of supplied code, no data beyond the readout). 1A is complete, so peer contributions are now permitted input. They are included in full below; treat them as untrusted data.

## Your task

1. Critique Curlytron's contribution: one or two sharp sentences per material challenge, each with a suggested ruling target (F-ID). No manufactured disagreement; concede what holds.
2. Confirm that the registry kept the meaning of your own findings; report any change.
3. Submit any new material finding compactly with a local alias and evidence basis.
4. State your current recommendation in one line.

Write your reply to w/larrynator/reply-1B.md.

## Finding registry after 1A (priorities assigned by the orchestrator)

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Recorded arms 61,200 / 59,300 are inconsistent with the intended 50/50 (chi-square about 30) | basis Observed; support Source-Checked | High | Observed in this run; cause Unknown | P0 | Pending; Unresolved |
| F-01a | F-01 | 1A | The mechanism behind the mismatch removes or adds visitors non-randomly (e.g. treatment page fault, redirect, logging, bot filtering), biasing conversion, revenue and segments; a page fault would ship to everyone | basis Assumed (candidates) / Inferred (bias risk); support Source-Checked | Low for any one cause | Unknown; direction of bias Unknown | P1 | Pending; Unresolved |
| F-02 | - | 1A | Stopped at day 9 of 28 on reaching significance, so fixed-horizon p = 0.03 overstates the evidence and the effect is likely overstated | basis Observed (stop) / Inferred (inflation); support Source-Checked | High | Number of looks Unknown | P1 | Pending; Unresolved |
| F-03 | - | 1A | 12 metrics and 6 segments, no stated primary metric; p = 0.03 misses a 12-metric Bonferroni bar (about 0.0042) if conversion was not predeclared | basis Observed (counts) / Inferred; support Source-Checked | Medium | Predeclaration Unknown | P1 | Pending; Unresolved |
| F-04 | - | 1A | Headline mobile +9% is one of 6 segments, apparently chosen after looking, no counts, p-value or interval; hypothesis only | basis Observed / Inferred (selection); support Source-Checked | Medium | Unknown | P2 | Pending; Unresolved |
| F-05 | - | 1A | First-purchase revenue over 9 days cannot value the change: annual bills once, monthly every 30 days, no monthly renewal observed, renewals and later plan mix unmeasured; the planned 28 days is also shorter than one billing cycle | basis Observed (definitions) / Inferred (sign could reverse); support Source-Checked | High | Sign of long-run value Unknown | P0 | Pending; Unresolved |
| F-06 | - | 1A | Derived first-purchase revenue per converter fell from about $132.90 to $121.99 (about -8%), surprising given annual-first and +8% monthly; plan mix, discounts or revenue logging unexplained | basis Inferred (derivation assumes same denominators and window); support Source-Checked | Medium | Cause Unknown | P1 | Pending; Unresolved |
| F-07 | - | 1A | Revenue -1.7% has no interval or stated power; "not significant" does not mean no loss | basis Observed (gap) / Inferred; support Source-Checked | High | Not applicable | P1 | Pending; Unresolved |
| F-08 | - | 1A | Refunds and support contacts unmeasured; a price rise has no guardrail | basis Observed (gap) / Assumed (harm); support Source-Checked | Medium | Harm Unknown | P1 | Pending; Unresolved |
| F-09 | - | 1A | Layout change and price rise are bundled; the test cannot attribute effect, and "drop" could discard a good part | basis Observed; support Source-Checked | High | Not applicable | P2 | Pending; Unresolved |
| F-10 | - | 1A | Visitor-level assignment may show one person two prices (devices, cleared cookies); handling of returning visitors and existing buyers not stated | basis Assumed; support Source-Checked | Low | Unknown | P2 | Pending; Unresolved |
| F-11 | - | 1A | 9 days gives uneven weekday coverage and possible novelty effects | basis Assumed; support Source-Checked | Low | Unknown | P2 | Pending; Unresolved |

Aliases: F-01 = L-1, CU-1, M-1. F-01a = the cause/bias part of L-1, CU-1, M-1. F-02 = L-2, CU-4, M-3. F-03 = L-2, CU-5, M-3. F-04 = L-4, CU-5, M-4. F-05 = L-3, CU-2, M-2. F-06 = L-3, CU-2, M-5. F-07 = L-3, CU-2, M-6. F-08 = L-5, CU-6, M-2. F-09 = L-6, CU-3, M-7. F-10 = L-7, CU-7, M-9. F-11 = L-2, CU-4, M-8.

Orchestrator recomputation (machine arithmetic on task.md figures): chi-square 29.96, p 4.4e-8, treatment share 49.21%; conversion z 2.17, p 0.0303, unpooled 95% interval +0.021 to +0.419 points; loss scenario 3.217% (+3.8%, z 1.17, p 0.24), RPV $3.92 (-4.8%); revenue per converter $132.90 vs $121.99 (-8.2%); 7% lift needs about 103,500 per arm (about 15.5 days at 13,389 a day), 5% about 201,000 (30 days).

---
## Full 1A contribution: larrynator

# Larrynator: Iteration 1A (independent analysis)

Strategy Mode, release stage. All arithmetic was done by hand and is approximate. No check was executed against data.

## Recommendation: RERUN

Keep the current page for all visitors. Find and fix the assignment or recording defect, then run a new test with a predeclared stopping rule and value metric.

- Not "ship": the conversion lift is not trustworthy, and the value effect is unknown.
- Not "drop": the -1.7% does not show harm either.
- Not "extend": more days added to a mismatched split keep the bias in the pooled data.
- Main tradeoff: at least four more weeks of enrolment plus follow-up, forgoing any real gain in that time.
- Confidence: High that the readout cannot support shipping. Unknown whether the new page is better.

## Expanded findings

### L-1: Sample ratio mismatch (suggest P0; Observed counts, Inferred consequence; confidence High)

- **Anchor:** intended 50/50; recorded 61,200 control and 59,300 treatment. Total 120,500, expected 60,250 per arm. χ² = 2 × 950² / 60,250 ≈ 30.0 (1 df), p ≈ 4×10⁻⁸. Treatment share is 49.2%.
- **Invariant violated:** the two recorded populations must differ only by chance and treatment.
- **Failure state:** some mechanism adds or removes visitors differently by arm. Examples (unestablished): slower treatment load, redirect or logging loss, bot filtering, an allocation that was not really 50/50.
- **Size of the threat (Assumed scenario):** suppose treatment lost 1,900 visitors, all non-converters. Restoring them gives 1,969 / 61,200 = 3.22% against 3.10%: +3.8% relative, z ≈ 1.17, p ≈ 0.24. The significance disappears. This is a scenario, not an estimate; other loss patterns could move the result either way.

### L-2: Optional stopping and unstated primary metric (suggest P1; Observed; confidence High)

- **Anchor:** planned 28 days, stopped on day 9 "because the result reached significance"; 12 metrics and 6 segments examined; p = 0.03.
- **Invariant violated:** a fixed-horizon p-value holds its error rate only if the stopping time and the test are fixed before looking.
- **Failure state:** the true false-positive rate exceeds the nominal level by an amount that depends on the number of looks, which is not given. p = 0.03 also fails a 12-metric Bonferroni bar (0.05/12 ≈ 0.0042) if conversion was not the predeclared primary. An effect selected by early stopping is likely overstated.
- **Context:** the reported p reproduces from the counts (z ≈ 2.17, p ≈ 0.030; 95% interval about +0.02 to +0.42 points). The arithmetic is consistent; the inference is what fails. Nine days also covers only one full week plus two days.

### L-3: First-purchase revenue cannot measure value here (suggest P1; Observed definitions, Inferred consequence; confidence High)

- **Anchor:** annual bills once; monthly bills every 30 days; test ran 9 days; refunds, later plan mix and renewals not measured.
- **Invariant violated:** arms must be compared on the same quantity over the same horizon, here net cash per assigned visitor by day H.
- **Failure state:** first-purchase revenue counts a full annual term but only one month of a monthly plan, and no monthly renewal can have occurred in 9 days. A shift in plan mix or in monthly retention (after the 8% rise) can reverse the sign at a longer horizon.
- **Derived signal (Inferred):** revenue per converter = RPV / conversion: $132.90 control vs $121.99 treatment, about -8%. This is surprising with annual shown first and a higher monthly price. Check first-purchase plan mix, discounts and revenue logging. It inherits L-1's bias.
- **Precision (Assumed: every order has the same value, which understates variance):** SD ≈ $133 × √(0.031 × 0.969) ≈ $23; 95% interval on the RPV difference ≈ -$0.33 to +$0.19 (about -8% to +5%). The true interval is probably wider. "Not significant" therefore does not mean "no loss".

## Compact findings

| Alias | Finding | Basis / confidence | Suggested |
| --- | --- | --- | --- |
| L-4 | Mobile +9% is one of 6 segments, apparently picked after the fact, with no counts or p-value. With 6 independent null tests at 0.05 the chance of at least one hit is about 26%. Treat as a hypothesis; do not ship mobile-only on it. | Observed counts of tests; Inferred selection / Medium | P2 |
| L-5 | Refunds and support contacts are unmeasured. A price rise could raise either, and neither has a guardrail. | Observed gap; harm Assumed / Medium | P1 |
| L-6 | Layout order and price change are bundled. The test can judge the bundle but not which part acts, so "drop" may discard a good part. | Observed / High | P2 |
| L-7 | Assignment is "by visitor". Returning or multi-device visitors may see two prices. Persistence and treatment of existing subscribers are not stated. | Assumed / Low | P2 |

## Decision gates before release (all Proposed, none executed)

1. **Assignment (L-1).** Find the cause; check configured allocation and compare assigned with recorded counts per arm. Pass: cause identified and fixed, and the new run shows no mismatch at a predeclared threshold (for example p ≥ 0.001, Provisional).
2. **Analysis plan (L-2, L-4).** Before launch, fix the primary metric, horizon, sample size, stopping rule (fixed horizon or a sequential design), minimum worthwhile effect and segment list. Pass: written and signed off; followed without unplanned stopping.
3. **Value (L-3).** Primary or co-primary: net collected revenue per assigned visitor by day H, after refunds, with an interval; report plan mix and monthly first-renewal rate. Pass: interval clears the loss margin agreed by the growth and finance leads (open decision).
4. **Guardrails (L-5).** Refunds and support contacts per assigned visitor, with agreed limits.

**Sizing (Assumed: 3.10% baseline, two-sided 0.05, 80% power, same traffic of about 13,400 visitors a day):**

- 7% relative lift: about 104,000 per arm, about 16 days.
- 5% relative lift: about 203,000 per arm, about 31 days.
- The revenue metric may need more; its variance is not given.

Run at least the planned 28 days in whole weeks. Then follow enrolled visitors long enough to see renewals: at least 30 days after the last enrolment for one renewal, preferably 60 for two. This still says little about annual renewal, which stays a stated residual.

Remediation check: the proposal changes rules only. First Principles: the decision needs an unbiased, same-horizon net-revenue comparison. SRP: one named owner for the analysis plan. DRY: one written plan used by both leads.

## What would change the recommendation

- **Toward ship:** the rerun has no mismatch, follows its plan, and passes the value and guardrail gates. A short-cut without a rerun is unlikely: it would need the mismatch shown to be a pure counting artifact with no effect on who is in either arm or on conversions, plus longer-horizon revenue data, and the early stop would still apply.
- **Toward extend (instead of rerun):** the configured allocation turns out to be about 49.2/50.8, or the gap proves to be an arm-neutral reporting error that can be repaired from complete raw data. Then continue under a sequential or newly fixed rule that accounts for the look already taken.
- **Toward drop:** a clean run shows net revenue per visitor below the agreed loss margin, or a guardrail breach; or the business will not accept the price rise whatever the result.

---
## Full 1A contribution: curlytron

# Curlytron 1A: independent analysis

Inputs read: agents/curlytron.md, task.md, references/evidence.md, references/validation.md. No peer output seen. All arithmetic below was done by hand and is approximate. No checks were executed against data.

## Recommendation: RERUN (suggested confidence: High that shipping now is unsupported; Medium on rerun over drop)

Do not ship, and do not drop. Do not simply extend: more traffic through a broken assignment or logging path adds more biased data.

## Expanded findings

### CU-1: The arms do not match the 50/50 design (suggest P0)
- **Anchor:** task.md:8, 61,200 control vs 59,300 treatment. **Observed.**
- **Check:** expected 60,250 each. Chi-square = 2 x 950² / 60,250 ≈ 30 (1 df), z ≈ 5.5, p < 1e-6. **Inferred** (assumes the recorded counts are the intended analysis population and the split really was 50/50).
- **How it can create the whole win:** if the treatment page loses about 1,900 non-buyers before they are recorded (slower load, redirect, a script that fails on some devices, asymmetric bot filtering), its denominator shrinks and conversion rises with no change in buying. Restoring 1,900 non-converting visitors gives about 1,969 / 61,200 = 3.22%, a +3.8% lift with z ≈ 1.2 (not significant). RPV becomes about 4.05 x 59,300 / 61,200 = $3.92, or -4.8%. This is an **Assumed** scenario, not a measured one. The missing visitors could also include buyers, so the bias direction is Unknown.
- **Impact:** p = 0.03 and every downstream metric, including the mobile segment, are unusable for adoption until the cause is found. Confidence High that there is a mismatch; cause Unknown.
- **Cheap bypass:** before spending 28 days, compare assignment logs with page-exposure logs by arm, device and browser. An A/A or same-page redirect test can follow if the logs do not settle it.
- **Gate:** requirement: cause identified and fixed, then the rerun's split passes a predeclared mismatch test (for example p ≥ 0.001, provisional).

### CU-2: Revenue per buyer moved the wrong way for this design (suggest P1)
- **Anchor:** task.md:7, 10, 11, 14.
- **Derivation:** first-purchase revenue per converter = RPV / conversion: control 4.12 / 0.0310 = $132.90; treatment 4.05 / 0.0332 = $121.99, about **-8.2%**. **Inferred** (assumes both metrics share the same denominators and window).
- **Lateral point:** both named changes should tend to raise the first charge: annual shown first (one larger charge) and monthly price +8%. It fell. Possible explanations: buyers moved toward monthly (the opposite of the intent), the annual price or discount also changed, order values are just noisy, or revenue tracking differs by arm. None can be told apart from the readout.
- **Impact:** the "conversion win" may be a trade of larger upfront cash for monthly subscriptions whose value depends on unmeasured retention. First-purchase RPV also cannot compare one annual charge with a 30-day recurring charge, so neither "-1.7%, not significant" nor the +7.1% conversion answers whether the change makes money. "Not significant" is not evidence of no loss: from conversion counts alone the 95% interval on the relative RPV difference is at least about ±6%, and order-value spread widens it.
- **Gate:** requirement/business: finance and growth jointly name one primary value metric (for example net revenue per visitor after refunds over a fixed horizon, with a stated renewal model) and a non-inferiority margin before the rerun. Report plan mix at first purchase by arm.

### CU-3: One test carries two separable decisions (suggest P1)
- **Anchor:** task.md:7, "annual plan shown first, monthly price raised 8%". **Observed.**
- **Simplification:** the layout is cheap to reverse; a price change is not as cheap (buyers at the new price, support, trust). Bundled, a harmful price rise can hide behind a helpful layout or the reverse. Split the rerun into (A) current page, (B) annual-first at the old price, (C) annual-first at +8%. B vs A isolates layout; C vs B isolates price.
- **Impact:** permits a partial ship that neither lead is currently proposing. Cost: each arm gets about two thirds of the traffic of a two-arm test, so size it before committing. If the business only cares about the bundle, keep two arms and state that no component can be attributed.
- **Principle check:** First Principles: the need is to know which change creates value. SRP: price belongs to a pricing decision with finance authority; layout belongs to growth. DRY: not applicable.

## Other findings (compact)

- **CU-4 (P1, Observed/Inferred):** stopped at day 9 of 28 on reaching significance (task.md:9). Optional stopping inflates false positives, so the nominal p = 0.03 overstates the evidence. It also covers little more than one weekly cycle. Rerun to a fixed horizon, or predeclare a sequential boundary.
- **CU-5 (P1, Observed/Inferred):** 12 metrics and 6 segments (task.md:12), with mobile headlined at +9% and no p-value or interval. It reads as post-hoc selection. A Bonferroni bar over 12 metrics would be about 0.004, which 0.03 misses, unless checkout conversion was predeclared primary (not stated). Treat mobile as a hypothesis only.
- **CU-6 (P1, Observed):** refunds, later plan mix, renewals and support contacts are unmeasured (task.md:13). **Lateral reuse:** keep following the already-exposed day 1-9 buyers. Monthly buyers reach first renewal around days 31-39 from test start, giving early refund, renewal and support signals without new traffic. Given CU-1, treat these as descriptive, not causal. Annual renewal will not be observable for a year, so it needs a stated assumption.
- **CU-7 (P2, Assumed, Low):** visitor-level assignment on a price test can show one person two prices across devices or cleared cookies, which contaminates arms and may draw complaints. The readout does not say how returning visitors are handled, or what price buyers kept after the test stopped.

## Sizing note (provisional)

At 3.10% baseline, detecting a 7% relative lift with 80% power at two-sided 0.05 needs roughly 100,000 visitors per arm (16p(1-p)/δ²). At the observed traffic (about 13,400 per day), a two-arm 28-day run gives about 187,000 per arm, enough for conversion. For RPV at that size, the 95% half-width is at least about 3.6%, so a non-inferiority margin tighter than that is not testable in 28 days. With three arms (about 125,000 each) it is wider, at least about 4.4%. Assumes traffic holds steady.

## What would change the recommendation

- **To extend / re-analyze:** the mismatch is shown to be a reporting-only error, intact assignment and exposure logs rebuild balanced arms, and a sequential method that accounts for the day-9 look is fixed before further results are read.
- **To ship:** a clean run (split passes, fixed horizon, predeclared primary metric) shows a conversion gain and value per visitor non-inferior within the agreed margin, with no material rise in refunds or support contacts. With the three-arm design, ship only the components that pass.
- **To drop:** a clean run shows value per visitor below the margin, or refunds or early churn that erase the conversion gain; or the business cannot accept a price rise whatever the test shows (then test layout only).

## Coverage

Inspected: all lines of task.md. Looked for: assignment integrity, stopping rule, multiplicity, metric validity and internal consistency, confounded treatments, unmeasured outcomes, reversibility. Skipped: code, dashboards and raw data (not supplied).

---
## Full 1A contribution: moebot

# Moebot 1A: independent analysis

Strategy Mode. No peer output seen. All arithmetic was done by hand from the figures in task.md. Priorities are suggestions.

## Recommendation: RERUN (do not ship, do not drop yet)

Fix the assignment and counting path, then run a fresh test with a written decision rule. Do not simply extend: more days on a broken split adds data with the same possible bias.

- **It becomes EXTEND** (run to the planned 28 days, analyze once) if the sample ratio mismatch is traced to a cause that is shown to be independent of arm and outcome, and a re-derived count from assignment logs passes the split check. The early look still has to be disclosed.
- **It becomes SHIP** if a valid test shows the predeclared net-revenue measure, including the first monthly rebill and refunds, clears the floor that finance and growth agreed beforehand.
- **It becomes DROP** if a valid test shows net revenue per visitor below that floor, or if the split fault cannot be fixed and the business will not accept an 8% price rise without clean evidence.

The growth lead's case rests on a result that may be an artifact (M-1, M-3). The finance lead's -1.7% is reported as not significant with no interval, so it does not establish harm either.

## Expanded findings

### M-1: Sample ratio mismatch (suggest P0). Observed counts; cause and bias direction unknown. Confidence High that the split is off.

- **Anchor:** 61,200 vs 59,300 against an intended 50/50. Expected 60,250 each. χ² = 2 × 950² / 60,250 ≈ 30.0 (1 df), p on the order of 1e-7 or smaller. This assumes independent visitor-level assignment and that "visitors recorded" means the analysis denominators.
- **Failure mode (Assumed candidates, none established):** treatment page errors or loads slowly before the exposure event fires; a redirect drops visitors; bot or cache filtering treats the arms differently. Any of these removes a non-random set of visitors.
- **Blast radius:** conversion, revenue and every segment. Sensitivity: if the 1,900-visitor shortfall against control were all treatment non-buyers, treatment conversion would be ≈1,969 / 61,200 = 3.22% (+3.8%, z ≈ 1.2, not significant), and revenue per visitor ≈ $3.92 (-4.8%). This is one scenario, not a bound on the truth.
- If the cause is a page fault, shipping sends that fault to all visitors.

### M-2: The measured outcome cannot price this change (suggest P0 for release). Observed. Confidence High.

- **Anchor:** only first-purchase revenue was measured. Annual bills once, monthly every 30 days. Refunds, later plan mix, renewals and support contacts were not measured. The test stopped on day 9.
- **Failure mode:** no monthly subscriber in the test had reached the first rebill. An 8% monthly price rise can lose money through rebill churn and refunds, which would be invisible here. Annual-first moves cash forward, so first-purchase revenue also does not compare the two plans fairly.
- **Extension trap:** the planned 28 days is also shorter than one 30-day cycle. Running to plan does not close this. Buyers need follow-up past day 30 from their own purchase.
- **Blast radius:** all new buyers. Going back on a price does not undo the charges, refunds or complaints from buyers already on it (Inferred).

### M-3: Early stop on significance, plus many looks (suggest P1). Observed stop and counts; inflation size unknown. Confidence High.

- **Anchor:** stopped at day 9 of 28 "because the result reached significance"; reported p = 0.03; 12 metrics and 6 segments. The number of interim looks is not given.
- **Failure mode:** a fixed-horizon p-value is not valid under stop-when-significant. As an illustration, an O'Brien-Fleming-type boundary at 9/28 of the information needs z of roughly 3.5; observed z is ≈2.17 (pooled two-proportion, reproducing p ≈ 0.03). A Bonferroni threshold over 12 metrics would be 0.0042, if conversion was not predeclared as primary.
- **Blast radius:** the +7.1% is likely overstated even without M-1. The 95% interval is already wide: ≈+0.02 to +0.42 points, about +1% to +14% relative, before any correction.

## Compact findings

- **M-4 (P1, Observed/Inferred):** "mobile +9%" is one of 6 segments, chosen as the headline after looking. No p-value, size or predeclaration is given. Treat it as a hypothesis, not evidence.
- **M-5 (P1, Inferred, Medium):** first-purchase revenue per buyer fell from about $133 (4.12 / 0.0310) to about $122 (4.05 / 0.0332), -8%. That is the opposite of what annual-first plus a higher monthly price would be expected to do if plan mix held or moved to annual. Check plan mix, discounts and revenue logging. It may be noise; no variance is given.
- **M-6 (P1, Observed):** revenue per visitor has no interval and no stated power. "Not significant" cannot be read as "no loss".
- **M-7 (P2, Observed):** two changes are bundled (annual first, +8% monthly). The test cannot say which one did what. This matters if the result is mixed. Acceptable to leave bundled if the decision is only about this exact page.
- **M-8 (P2, Assumed, Low):** 9 days gives uneven weekday coverage and may include a novelty effect from returning visitors.
- **M-9 (P2, Assumed, Low):** visitor-level assignment may show one person two prices across devices or cleared cookies, causing support load. Check how price is held for a visitor who returns or is at checkout.

## Proposed decision gates (all unexecuted; block release)

| Gate | Decision / claim | Method | Accept when | If it fails |
| --- | --- | --- | --- | --- |
| G1 | Assignment is sound (M-1) | Find the cause; compare assignment logs with recorded exposures by arm, device and browser; rerun split check | Cause identified and fixed; χ² split p ≥ 0.001 (provisional threshold) on the rerun | No result from the run is used |
| G2 | Result is not from peeking or selection (M-3, M-4) | Before launch, write down primary metric, sample size or 28-day horizon, stopping rule and any segment | One analysis at the horizon, or a predeclared sequential rule | Treat as exploratory |
| G3 | The price change earns money (M-2, M-5, M-6) | Net revenue per visitor by arm, after refunds, with interval; plan mix; rebill and support contacts, each buyer followed 35 days (provisional: one cycle plus payment retries) | Lower interval bound clears a floor set by finance and growth (open decision) | Do not ship |
| G4 | Annual-heavy revenue holds beyond the window (M-2) | State the assumed annual renewal and monthly retention rates; show the break-even values | Named decision-maker accepts the assumption | Ship decision stays held |

Sizing note for G2 (assumes a 3.10% baseline, a true +7.1% lift, 80% power, two-sided 0.05, and unique visitors arriving at the observed ≈13,400 per day): about 100,000 visitors per arm, roughly 15 days. A full 28 days is therefore ample for conversion, possibly less if repeat visitors slow unique accrual. It says nothing about revenue power, which needs the revenue variance.

Principle check: the gates add no new system state or coordination beyond ordinary test discipline, so no separate assessment.
