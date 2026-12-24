# New pricing page: decision brief

## Recommendation

**Rerun the test. Do not ship now, and do not record the change as harmful and drop it.** Keep the current page for all visitors outside the new test. Start the rerun only after the cause of the uneven visitor split is found and fixed.

## Why

1. **The two groups may not be comparable.** A 50/50 split should give about 60,250 visitors each. You recorded 61,200 and 59,300, a gap far too large to be chance. The cause is unknown, so the bias could run either way. As an illustration only: if the new-page group is missing 1,900 visitors relative to the current-page group and none of them would have bought, the conversion lift falls from +7.1% to about +3.8% and is no longer statistically significant.
2. **The test was stopped because it looked significant.** Stopping at day 9 of a planned 28 for that reason makes false wins more likely. The reported p = 0.03 cannot be taken at face value.
3. **The revenue figure cannot show what the change is worth.** An annual buyer pays once and a monthly buyer pays every 30 days, and no renewals were observed. Revenue per first-time buyer works out to about $132.90 on the current page and $122.00 on the new one (-8.2%, no interval), despite the price rise. The cause is unknown. The -1.7% in revenue per visitor, "not significant" with no interval, shows neither harm nor safety.

So the growth case is not supported by this readout, and neither is the finance case.

**Why not just extend?** Adding days keeps the unexplained split and the stop-on-a-good-result problem in the data.

## What to do

These are proposed steps. None has been carried out.

**Before the rerun starts**

1. **First step: find the cause of the split.** Count visitors by group both when they are assigned and when the page is shown, with the real new page being served, overall and for mobile and non-mobile. A test that shows the same page to both groups is not enough, because it can miss a fault in the new page.
2. **Check that each page shows, charges and records its own price**, for both plans, and that a returning visitor stays in the same group. Proposed bar: all 120 test checkouts match and all 60 return visits keep their group. Compare the old test's revenue with billing records (proposed tolerance 0.5% per group, or explain the gap), and check plan mix at first purchase if it was recorded. Decide how to treat existing subscribers and people who saw the earlier test, the same way for both groups.
3. **Write down the decision rule.**
   - The one deciding measure: revenue per assigned visitor over 12 months (days 0 to 359), net of refunds.
   - The margin: how much loss you can tolerate, or how much gain you require. The owner must set this; the readout gives none.
   - The range of assumptions about how long monthly buyers keep paying, set separately for each page.
   - The two review dates, a stricter confidence level for each (proposed: 97.5% intervals) so that looking twice does not repeat the early-stopping mistake, and a final stop date.
   - Limits for refunds and support contacts, the refund window, and the alert level for an uneven split.
   - How many days after a first visit a purchase still counts, the same for both pages.
   - Segments, including mobile, are exploratory only.
4. **Test the revenue calculation and size the test.** A made-up case where buyers only switch from monthly to annual, at equal yearly value, must show no difference. Then use revenue variability from your billing history to set the number of visitors (proposed: 80% chance of reaching a clear answer). Run at least 28 days. That covers conversion, but may not be enough for revenue: with assumed variability, 28 days only supports a tolerated loss of roughly 6% to 7%, before allowing for the two reviews or uncertainty about renewals.

**Run and decide**

5. **Enroll, then wait.** Watch the split and the guardrails daily. After enrollment closes, show new visitors the current page. With 28 days of enrollment and same-visit purchases, review at about day 63 and, if unresolved, about day 93.
6. **At each review:**
   - If the split check fails, discard the results and fix it.
   - If a refund or support limit is breached, drop (at any time).
   - **Ship** only if the new page clears your margin under every assumption, the refund window has closed (or a reserve set in advance covers it), and a named person owns rollback with a written rule for what existing buyers keep.
   - **Drop** if it falls below the margin under every assumption.
   - Otherwise wait for the second review. If still unclear, keep the current page and record "not established", not "harmful".

The cost of this route is time: about two to three months from a clean start, with any real gain delayed.

Five lower-priority items are left to the record: follow-ups on the old test's buyers, plan switching, separating layout from price, novelty effects and a mobile-specific test.

## What would change this

- **Toward using the existing data instead of rerunning:** logs show the split gap is a counting or filtering artifact that can be corrected the same way in both groups, and a valid correction for early stopping is applied. The 12-month value question would still need follow-up.
- **Toward a faster decision:** the business states that short-term cash, not 12-month value, is the goal. That changes the deciding measure, not the split problem.
- **Toward not shipping without a rerun:** the business will not pay for a valid test or cannot wait. Keep the current page, and call it a business choice, not a test result.
- **Toward ship or drop:** only a valid rerun meeting the conditions in step 6.

## How far to trust this

This review read only your summary. No raw data, logs, code or billing records were inspected, and no check was run; the figures are hand calculations from rounded numbers. The split problem and the early stop are solid. The cause of either group's numbers, the effect on long-term value and any harm from refunds or support load are unknown. The rerun design is untested and depends on inputs not supplied: prices, renewal history, revenue variability, refund window and your margin. All three reviewers recommended a rerun, but they may share the same blind spots, and the last additions to the design were not cross-checked between them.

The supporting record follows.

---

# Review record

## 1. Verdict and scope

- **Verdict:** Rerun. Current page is the default meanwhile. Design Selected / Implementation Unverified.
- **Mode:** A (isolated workers), relayed: the orchestrator wrote packets and the main session ran one agent per persona, continued across phases.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not used (a ship decision, not design exploration), so 1C was skipped. 12 worker turns, no retries or failed contributions.
- **Model-family mix:** not recorded in the run files; treat as possibly shared.
- **Artifact:** task.md as supplied. Strategy anchoring, focused breadth, release stage.
- **Evidence scope:** Requirements-Reviewed. task.md lines 7-14 re-read at adjudication. Arithmetic is on reported figures. No check executed; every remedy is Proposed.
- **Phases:** 1A, 1B, adjudication and lock, 2 (locked: F-03 / F-03a), 3 (triggered by the open P0 flaws F-01 and F-02), synthesis.

## 2. Prioritized action plan

Aliases: l- Larrynator, c- Curlytron, m- Moebot. All fixes are Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Arm counts inconsistent with 50/50 | G1 | Inferred from observed counts | High mismatch; cause unknown; all three |
| F-02 / P0 / 1A | Stopping on significance inflates false positives | G4 | Stop observed; inflation inferred | High; m- suggested P1 |
| F-03 / P0 / 1A | First-purchase revenue cannot measure value | G3 | Inferred; Source-Checked | High; m- suggested P1 |
| F-03a / P0 rerun / 1B | Short fixed-age revenue favours annual-heavy arm | G3 fixture V1 | Inferred; Source-Checked | High if mix differs |
| F-14 / P0 rerun / 2 | Conversion sizing does not size value metric | G5 | Inferred; Source-Checked | l- suggested P1 |
| F-15 / P0 rerun / 3 | Two reads are two looks | G4 error split | Inferred | m- suggested P1; others not asked |
| F-04 / P1 / 1A | Revenue per buyer fell about 8.2% | G2 reconcile; first-purchase mix | Inferred | Low to Medium |
| F-05 / P1 / 1A | Non-significance without interval is not safety | G4 margin and intervals | Inferred | High |
| F-06 / P1 / 1A | No predeclared metric, margin or rule stated | G4 | Assumed from omission | Medium |
| F-07 / P1 / 1A | Many metrics and segments, no reported correction | G4: segments exploratory | Counts observed; risk inferred | High |
| F-08 / P1 / 1A | Refunds, mix, renewals, support unmeasured | G6; m-FOLLOW | Gap observed; harm assumed | High gap; harm unknown |
| F-09 / P1 / 1A | One person may see two prices | G2 | Assumed | Low |
| F-12 / P1 / 1A | Shipping not fully reversible; no owner stated | G6 | Inferred | Medium; holds ship only |
| F-13 / P1 / 1B | Earlier exposure carries into rerun | G2 | Assumed | Low |
| F-16 / P1 / 3 | Late purchases leave buyers short of renewals | G4 window w | Assumed | Others not asked |
| F-18 / P1 / 3 | Open refund windows overstate annual-heavy arm | G4 window or reserve | Assumed | Others not asked |
| F-10 / P2 / 1A | Layout and price bundled | Later hardening | Observed | High |
| F-11 / P2 / 1A | Nine days: weekday, novelty, slow buyers | 28+ days; later comparison | Inferred | Medium |
| F-17 / P2 / 3 | Plan switches not modelled in tail | Report switches by arm | Assumed | Others not asked |

## 3. Decision gates and first strike

**First strike:** the by-arm count at assignment and exposure with the real treatment served (G1). It is the cheapest check that decides whether any rerun outcome can count, and the gap between the two counts by arm locates a loss.

All gates are Proposed and unexecuted. Thresholds marked (P) are Assumed / Provisional. G1-G3, G5 and the start of G4 hold the rerun launch or its readability. All six hold ship.

### Definitions

- **V** (per arm) = net revenue over days 0-359 per assigned visitor: [Σ annual buyers (A − refunds) + Σ monthly buyers (P × Σ S(k), k = 0..11, − refunds)] / N assigned. A, P = that arm's annual and monthly prices; S(k) = share of monthly buyers paying charge k (days 0, 30, ..., 330), S(0) = 1. S is observed early and modelled afterwards from predeclared per-arm retention scenarios s. Treatment retention is not defaulted to control's. N counts each assigned visitor once, under first assignment. Assumes a 12-month annual term; value after day 359 is excluded, which the owner must accept.
- **δ** = V_treatment / V_control − 1. **θ** = −m (loss tolerance) or +m (required gain), where m is the owner's margin. **[L_s, U_s]** = the interval on δ under scenario s.
- **Per-visitor form:** annual buyer: price paid − refunds. Monthly buyer: net observed charges k = 0..K + P_arm × alive(K) × Σ r_j, j = K+1..11, where r_j = predeclared probability of paying charge j given charge K was paid, and K is the same for everyone at a read (1 at T1, 2 at T2). Non-buyer: 0. One visitor-level interval then carries sampling error in observed retention; scenarios carry uncertainty in r_j.
- **Shortcut:** if the two arms' r_j ranges are independent, ship needs only the worst corner (treatment low, control high) and drop only the opposite one. Linked scenarios must all be evaluated.

### Read rule

E = enrollment days (≥ 28). w = days from first assignment in which a purchase counts, same in both arms. g = payment grace (≤ 5 days); S(k) counts charges by buyer age 30k+g. R = refund window. T1 = E+w+35, T2 = E+w+65 (days 63 and 93 when E = 28, w = 0).

```
PLANNED -> ENROLL  all predeclarations fixed AND treatment-path split check passes
PLANNED -> KEEP    owner declines to fund or fix (business default)
ENROLL  -> VOID    split alert: discard for inference, fix, back to PLANNED
ENROLL  -> FOLLOW  day E; new visitors get the current page
FOLLOW  -> READ1 (T1) -> SHIP | DROP | READ2 (T2) -> SHIP | DROP | KEEP ("not established")

At each read, in order:
  split check fails              -> VOID
  guardrail breached             -> DROP   (also immediately during ENROLL or FOLLOW)
  R not elapsed for every buyer  -> no SHIP at this read (unless a predeclared reserve applies to both arms)
  L_s > θ for every s            -> SHIP
  U_s < θ for every s            -> DROP
  otherwise                      -> next state
```

R longer than 35+w days pushes shipping to T2 or later. If R outlasts T2, set T2 = E+w+R before launch. SHIP also requires G6.

### Gates

| Gate | Decision and claim | Method | Accept | Evidence now / value / on failure |
| --- | --- | --- | --- | --- |
| G1 split (F-01) | May rerun outcomes count? Arms are recorded alike | Count test, stage {assignment, exposure} × population {all, mobile, non-mobile}: cells S1-S6, real treatment, daily and at close | Every cell p ≥ 0.001 (P); 61,200/59,300 alarms; 60,250/60,250 passes | Old counts fail; stops biased rerun; fix, restart at zero |
| G2 price and logging (F-04, F-09, F-13) | Launch rerun: each arm shows, charges, logs its price | Cells P1-P4 = arm × plan, 30 checkouts each; R1 control and R2 treatment return visits, 30 each; old revenue vs billing; stamped orders vs ledger | 120/120 price matches; 60/60 keep arm; every test charge maps to one arm; ledger gap ≤ 0.5% per arm (P) or explained; subscriber and prior-exposure rules named, same in both arms | Unexamined; protects revenue reading; no launch |
| G3 value metric (F-03, F-03a) | Ship or not: V is free of billing-timing bias | Fixtures V1-V3 below | All three exact | Retention history needed; prevents a wrong ship; hold |
| G4 predeclaration (F-02, F-05, F-06, F-07, F-15, F-16, F-18) | Results can justify a decision | Dated document before launch | V sole primary; m and sign; scenarios; T1/T2 with error split (97.5% per read, (P)); final stop and default; w, g, R or reserve; split alert; guardrail limits; segments exploratory; no outcome-based stop | None supplied; prevents post-hoc choice; cannot ship |
| G5 power (F-14) | Test can resolve m | Variance of 360-day value from billing history, using the two-read intervals | ≥ 80% power (P) with E ≥ 28 | Variance not supplied; avoids another inconclusive run; lengthen or change m before launch, never after |
| G6 guardrails and exit (F-08, F-12) | Ship is safe to operate | Requirement decision; by-arm refunds and support contacts per assigned visitor | Owner-set ceilings; named rollback owner; written rule on what existing buyers keep | Open; limits downside; breach means drop, missing owner or ceiling means hold |

**G3 fixtures** (1,000 visitors and 100 buyers per arm, monthly 10, annual 120, one run each):

| Cell | Change | Expected δ |
| --- | --- | --- |
| V1 | Annual share 20% control, 80% treatment, full retention | 0% (a 35-day cash metric would show +150%) |
| V2 | Annual share 20% both; treatment monthly buyers stop after charge 6 | −40% |
| V3 | Annual share 20% both; treatment annual price 132, full retention | +2% |

The split check and the V code should each be seen to respond correctly on these controls before being relied on (V1 is the zero control).

**Later hardening:** separate layout from price only if a partial ship is considered (F-10); compare weekly conversion after shipping for novelty decay (F-11); test mobile only as a new predeclared experiment (F-07); report plan switches by arm (F-17); follow the stopped test's buyers descriptively for refunds, support and first renewal, if arm labels were kept (m-FOLLOW, F-08).

## 4. Evidence, mechanisms and adjudications

**Decisive arithmetic.** χ² = 2 × 950² / 60,250 ≈ 29.96 (1 df), z ≈ 5.47, p ≈ 4×10⁻⁸. Sensitivity (assumes treatment is short 1,900 non-buyers): about 1,969 / 61,200 = 3.22%, lift +3.8%, z ≈ 1.15 to 1.2; revenue per visitor would be $3.92, −4.8%. The reported p reproduces as the uncorrected two-proportion value (z ≈ 2.17). Revenue per buyer: 4.12/0.0310 ≈ $132.9 and 4.05/0.0332 ≈ $122.0.

**Sizing.** Conversion needs about 101,000 per arm (80% power, two-sided 0.05), about 15 days at about 13,400 visitors a day; 28 days gives about 187,000 per arm. All assume new unique visitors at a constant rate. For value: a lower-bound illustration on first-purchase revenue gives a 95% half-width of at least about $0.15 (3.6% of $4.12) at 187,000 per arm (c-12). Assuming buyer-revenue CV 0.5-1.0, a single 95% read needs m ≈ 5.7-7.3% for 80% power at zero true effect (m-POWER), excluding retention uncertainty. F-15's stricter intervals require a wider m or more visitors. The 12-month variance is unknown.

**1B adjudications**

| Ref | Challenge | Ruling |
| --- | --- | --- |
| A-01 | Fixed age 35/65 days does not remove billing-timing bias (l-9) | Accepted; F-03a registered |
| A-02 | Distortion depends on unreported plan mix | Accepted |
| A-03 | Drop condition must not use a vanished lift or an unstated finance limit | Accepted |
| A-04 | A same-page (A/A) test cannot clear a treatment-path fault | Accepted; attached to F-01 |
| A-05 | Annual renewal cannot be observed in time | Revised: assume or model it (narrowed by B-01) |
| A-06 | O'Brien-Fleming boundary (about 3.4-3.5) is illustrative, not a correction | Accepted as caveat; F-02 stands |
| A-07 | Bonferroni applies only if conversion was chosen after looking | Accepted as caveat; F-07 stands |
| A-08 | An unrunnable test is not evidence of harm | Accepted; drop trigger withdrawn |
| A-09 | Sizing is about 101,000, not 104,000 | Accepted; conclusion unchanged |
| A-10 | F-12 need not hold the rerun (recorded at synthesis) | Accepted; holds ship only (G6) |

**Lock:** one issue, F-03 / F-03a: value metric, horizon, rule and wait. F-01 and F-02 had converged and were not locked.

**Phase 2 adjudications**

| Ref | Point | Ruling |
| --- | --- | --- |
| B-01 | A-05 too broad | Accepted: a days 0-359 horizon needs no annual-renewal assumption |
| B-02 | Day-28 break-even early ship | Rejected: no renewal at the new price can exist yet; Curlytron withdrew it |
| B-03 | Fixed 35/65-day age as the metric | Rejected; those ages remain only retention observation points |
| B-04 | 360-day net revenue per assigned visitor | Accepted as design, unexecuted; measurement definition, so no principle check |
| B-05 | First read day 63 (Curlytron, Moebot) or day 93 (Larrynator) | Day 63, then 93, then business default. Larrynator's later first read was superseded by their own phase 3 design |
| B-06 | Conversion sizing does not size the value metric | Accepted; F-14 registered |

**Post-lock rulings**

- C-01, two reads need an error split: Accepted; F-15.
- C-02, late purchases move read dates: Accepted as design input; F-16.
- C-03, plan switches: reporting item; F-17.
- C-04, refund windows: Accepted; no ship while open, or predeclared reserve; F-18.
- C-05, two-corner scenarios: Revised; valid only with independent arm ranges.
- One immutable arm stamp (assigned server-side, logged before render, copied with price shown to each order and subscription). Principle check: **First Principles:** counts, V, refunds, price honouring and carry-over all require knowing which arm and price a buyer got, so one recorded fact prevents mismatched reconstruction. It does not link anonymous devices. **SRP:** assignment owns the arm; billing owns charges. **DRY:** consumers read one field instead of re-deriving it. Whether an equivalent mechanism exists is unknown. **Ruling:** accepted as a rerun requirement.

**Positions that changed.** Curlytron proposed, then withdrew, the early break-even ship and the fixed-age metric. Moebot withdrew "cannot run a valid split" as a drop trigger and the A/A test as a sufficient gate. Orchestrator priorities for F-02 and F-03 are P0 where Moebot suggested P1.

## 5. Finding dispositions and coverage

"Pending" means no ruling on the claim was recorded. "Action planned" means recommended, not done.

| ID | parent | round | adjudication | disposition | aliases |
| --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Accepted | Action planned (G1) | l-1, c-1, m-SRM, c-11, m-AA |
| F-02 | - | 1A | Accepted | Action planned (G4) | l-2, c-4, m-STOP |
| F-03 | - | 1A | Accepted | Action planned (G3) | l-3, c-2, m-REV |
| F-03a | F-03 | 1B | Accepted | Action planned (G3) | l-9 |
| F-04 | - | 1A | Pending | Action planned (G2) | l-3, c-3, m-REV |
| F-05 | - | 1A | Pending | Action planned (G4) | c-6, l-3, m-REV |
| F-06 | - | 1A | Pending | Action planned (G4) | c-8, m-PRIMARY, l-4 |
| F-07 | - | 1A | Accepted (caveat A-07) | Action planned (G4) | l-4, l-5, c-5, m-SEG |
| F-08 | - | 1A | Pending | Action planned (G6) | l-6, m-GUARD, m-FOLLOW |
| F-09 | - | 1A | Pending | Action planned (G2) | l-8, c-10, m-EXPOSE |
| F-10 | - | 1A | Pending | Deferred | l-7, c-9, m-BUNDLE |
| F-11 | - | 1A | Pending | Deferred (28-day floor applies) | c-7, l-2, m-STOP |
| F-12 | - | 1A | Accepted (A-10) | Action planned (G6) | m-ROLLBACK |
| F-13 | - | 1B | Pending | Action planned (G2) | m-CARRY |
| F-14 | F-03 | 2 | Accepted | Action planned (G5) | l-10, c-12, m-POWER |
| F-15 | F-02 | 3 | Accepted | Action planned (G4) | l-11, m-LOOKS |
| F-16 | - | 3 | Accepted | Action planned (G4) | l-12 |
| F-17 | - | 3 | Pending | Deferred (reporting) | c-13 |
| F-18 | - | 3 | Accepted | Action planned (G4) | m-REFUND |

**Coverage (focused review).** Examined: task.md only. Not examined: raw assignment or exposure logs, billing records, page code, per-segment or per-plan data, the other 11 metrics, refund or support data. No searches, browsing or execution. This is not an exhaustive review.

## 6. Unresolved disagreements and remaining blind spots

- **Open owner decisions:** m and whether it is a loss tolerance or required gain; prices; retention history; revenue variance; refund window; guardrail ceilings; rollback owner; acceptance of the 360-day cutoff. Without retention history, later charges are pure assumption: report the break-even retention, let a named owner judge it and do not ship early.
- **Unknown:** cause and bias direction of the split; plan mix by arm; whether any metric was predeclared inside the growth team; long-run value.
- **Not cross-reviewed:** the phase 3 additions (F-15 to F-18, the arm stamp, the read rule, G1-G6 as worded). The gate consolidation is the orchestrator's.
- **Limits:** agreement on "rerun" is not verification, and possible shared model family limits independence. No live disagreement on the recommendation is recorded.
