# Phase 2 packet: Curlytron (second-order analysis of the locked issue)

Same contract, rules and constraints as before (skill/agents/curlytron.md, skill/references/, task.md). You have your own 1A and 1B and all 1A contributions already; below are the adjudications, the lock and all three 1B critiques. If you no longer hold your earlier context, say so before answering.

## Your task

1. On ML-1 only, give one or two focused bullets. Critique Larrynator's position, look for second-order interactions introduced by the proposed fixes, and state the concrete rule you would adopt (measure, horizon, margin, size) or the explicit evidence gap.
2. Challenge any adjudication you think is wrong, briefly. Say whether F-05a and F-13 hold.
3. Register any new material finding compactly.

Write your reply to w/curlytron/reply-2.md.

## Adjudications after 1B (orchestrator; anchors re-read in task.md)

Each ruling is on the challenge: Accepted = upheld, Revised = upheld in part, Rejected = not upheld.

| # | Challenge (by, target) | Ruling and reason | Effect |
|---|---|---|---|
| A1 | Larrynator: no default three-arm design; keep F-09 at P2 | Accepted. Principle check: a third arm is needed only if a partial ship is a real option (First Principles); price authority sits with a named owner (SRP); no duplicated rule (DRY). It costs power. | Two arms by default; three arms if a named owner says partial ship is on the table. F-09 claim stands. A drop must not be read as rejecting the layout (Curlytron, conceded by all). |
| A2 | Larrynator: "margin tighter than half-width is not testable" is too strong | Accepted. Curlytron's K-1 corrects it: about 5.1 to 5.2% margin for 80% power at zero true effect at 28 days, two arms, equal order values (a lower bound). | Sizing wording corrected. |
| A3 | Larrynator: following day 1-9 buyers is descriptive only | Accepted. Buyers are selected after treatment. | Early warning only; cannot satisfy the value gate. |
| A4 | Larrynator and Curlytron: a boundary chosen after seeing day 9, or mere disclosure, does not restore error control | Accepted. | A salvaged or extended run is supporting evidence with a conservative disclosed correction; a clean rerun is the release evidence. Narrows Moebot's extend condition. |
| A5 | Curlytron: a page fault ships only if the fault is in the pricing page, not the test harness | Accepted. | F-01a Revised. F-01 gate requires the cause to be found, not only a passing split (Moebot). |
| A6 | Curlytron: value gate needs precision fixed with the floor; break-even rates need a stated source | Accepted. | Added to value gates. |
| A7 | Moebot: net cash by day H favours annual-first for any H under 12 months | Accepted as a limit of observed cash. Whether a 12-month modelled measure should decide release is the locked issue. | F-05 gate Revised. |
| A8 | Moebot: follow-up should be 35 days | Accepted, Assumed / Provisional. | - |
| A9 | Moebot: F-06 does not inherit the mismatch bias from lost non-buyers, because the visitor denominator cancels | Accepted. Differential loss of buyers or revenue records would still move it. | F-06 caveat narrowed. |
| A10 | Moebot: the 26% multiplicity figure assumes a selection rule not given | Accepted. | F-04 claim stands; the number is illustration only. |

Registry corrections: F-01 keeps "allocation was never really 50/50" as an open cause (Larrynator). F-05 gains "switching the page back does not undo charges, refunds or complaints of people already charged" (Moebot, Inferred). The "shorter than one billing cycle" clause in F-05 and the "ships to everyone" clause in F-01a came from Moebot only.

New entries: F-05a (parent F-05; 1B; M-10): short-window cash is structurally tilted toward the arm that pushes annual billing; basis Inferred, High, P0. F-12 (1B; L-8): day 1-9 visitors may return in the rerun into the other price and carry anchoring or complaints; Assumed, Low, P2. F-13 (1B; K-1): the value question may be underpowered at the planned size; Inferred / Assumed, Medium, P1.

Priorities are otherwise unchanged.

## Materiality Lock

One issue, ML-1 (F-05, F-05a, F-07, F-13): **what measure, horizon, margin and sample should decide release of the value side, and can the rerun actually answer it?** Observed cash is measurable but tilted toward annual; a 12-month figure removes the tilt only by assuming renewal and retention rates; and either may be underpowered. M-10 and K-1 arrived in 1B and no peer has examined them.

Not locked: rerun rather than extend, ship or drop (converged); F-01 (the next step is a log check, not more debate).

---
## Full 1B contribution: larrynator

# Larrynator: Iteration 1B (cross-critique of Curlytron)

Arithmetic here was done by hand and is approximate. No check was executed against data.

## Challenges

1. **Target F-09 (CU-3, three arms, suggested P1).** The release question is whether to ship this page, and a third arm cuts each arm to about 125,000, giving a conversion minimum detectable lift of about 6% at 80% power before any two-comparison correction, plus a wider value interval (Inferred, hand). Keep P2 and two arms unless a named owner says a partial ship is a real option. **Proposed ruling: keep F-09 as registered; reject the P1 upgrade and default three-arm design.**
2. **Target F-07 and the value gate (CU sizing note).** "A non-inferiority margin tighter than [the half-width] is not testable in 28 days" is too strong: such a margin can still be cleared if the true effect is positive, but power at zero true effect falls below 50%. **Proposed ruling: revise to "underpowered at zero effect"; the 3.6% floor itself holds as a conversion-count lower bound.**
3. **Target F-05 (CU-6, follow the day 1-9 buyers).** Worth doing, and the day 31-39 timing is right. Renewal rates among buyers compare groups selected after treatment, so besides the F-01 bias they cannot stand in for net revenue per assigned visitor. It also depends on those buyers still being billed at their test price, which is not stated. **Proposed ruling: accept as descriptive early warning only, not as evidence that satisfies the value gate.**
4. **Target F-02 (CU "extend / re-analyze" condition; my own 1A has the same weakness).** A sequential boundary chosen after the day-9 result has been seen is not predeclared, even if fixed before further data are read. **Proposed ruling: any salvaged or extended run is supporting evidence with a conservative, disclosed correction; a clean rerun remains the release evidence.**

**Conceded:** CU-1 (F-01, F-01a), CU-2's derivation and its sign puzzle (F-06), CU-4 and CU-5 (F-02 to F-04), and comparing assignment logs with exposure logs as the first cheap check.

## Registry meaning check

My findings are substantially intact. Differences:

- **F-01a:** my L-1 also listed an allocation that was never really 50/50. "Removes or adds visitors non-randomly" drops that alternative, which is what would make "extend" defensible. Please keep it as an open cause under F-01.
- **F-06:** my caveat that the -8% inherits the F-01 bias is missing from the evidence note. Please append it.
- **F-05:** the "28 days is shorter than one billing cycle" clause is not from my 1A. I agree with it (28 < 30). The raise to P0 is also sound for release.
- **Sizing:** use the machine figures (103,500 and 201,000 per arm) over my hand-rounded ones.

## New finding (compact)

- **L-8 (suggest P2; basis Assumed; confidence Low):** visitors exposed in the 9-day test may return during the rerun and be assigned to the other price, carrying anchoring or complaints into the new comparison. The analysis plan should say whether they are excluded (identically in both arms) or kept in their original arm, and report the choice.

## Current recommendation

**RERUN:** keep the current page, fix the split first, then run a predeclared test with net revenue per assigned visitor as the release measure.

---
## Full 1B contribution: curlytron

# Curlytron 1B: informed cross-critique

Arithmetic below is by hand and approximate. No checks were executed against data.

## 1. Challenges to Moebot

1. **Extend condition (target F-02):** disclosing the day-9 look does not control the error rate; "run to 28 days, analyze once" needs a predeclared adjustment for the look already taken. Require that adjustment, not disclosure alone.
2. **"Shipping sends that fault to all visitors" (target F-01a):** this holds only if the fault is in the pricing page itself. A redirect, bucketing or logging fault in the experiment harness would bias the test without shipping, so the clause should be conditional.
3. **G3, value floor (targets F-05, F-07):** G3 sets a floor but no power or precision requirement, so it can fail simply because the run is too small to show anything. Fix the margin and sample size together before launch (see K-1).
4. **G4 (target F-05):** "named decision-maker accepts the assumption" can pass whatever the break-even value turns out to be. Require the break-even retention and renewal rates to be set beside a stated source (historical rates if they exist, otherwise labelled unsupported) before acceptance.
5. **M-7, bundle acceptable if only this exact page is at issue (target F-09):** I concede this for a ship decision on the bundle, but not for a drop, which could discard a good layout. P2 is acceptable if the report says no component is attributed.

**Conceded:** M-1's split finding and loss scenario; M-3's direction (O'Brien-Fleming is fair only as the labelled illustration, not as a threshold for this run); M-4; M-5 with its noise caveat; M-6; M-2's point that 28 days is shorter than a full rebill cycle plus follow-up.

## 2. Registry check on my findings

Meaning is kept for CU-1 to CU-7. Notes:

- **F-01a:** "a page fault would ship to everyone" is not from my 1A, and I would narrow it as in challenge 2.
- **F-05:** the "28 days is shorter than one billing cycle" clause is not from my 1A. I agree with it.
- **F-08 / F-09:** two remedies of mine are not visible in the mechanism text and should survive into the action plan: keep following the already-exposed day 1-9 buyers for first renewal, refunds and support (descriptive only, given F-01), and the three-arm option (current / annual-first at old price / annual-first at +8%).
- **F-09:** I suggested P1 and it was assigned P2. I do not contest it.

## 3. New material finding

- **K-1 (suggest P1; Inferred/Assumed; confidence Medium):** the revenue question may be unanswerable at the planned size. With two arms of about 187,000 each at 3.10% conversion, the relative standard error on RPV is at least about 1.86% (equal order values, so a lower bound). The 95% half-width is then at least about 3.6%, and showing non-inferiority with 80% power when the true difference is zero needs a margin of at least about 5.2% (2.8 x SE). A tighter margin needs more traffic or time, and three arms make it worse. This also corrects my 1A wording: "3.6%" was a half-width, not the smallest margin testable with adequate power.
- **Gate:** before launch, state the margin, estimate order-value variance from existing data, and confirm the sample reaches the chosen power. If it cannot, leadership must choose a longer run or a wider margin explicitly.

## 4. Current recommendation

**RERUN:** keep the current page, trace the split mismatch first, then run a fresh test with a predeclared value metric, margin, size and stopping rule.

---
## Full 1B contribution: moebot

# Moebot 1B: cross-critique

Strategy Mode. Arithmetic here is by hand. No checks were executed against data.

## 1. Challenges to Larrynator

- **F-05 (material; suggested ruling: Revise the gate, keep P0).** Larrynator's "net collected revenue per assigned visitor by day H" still favours the annual-first arm at any H under 12 months, because it books a full annual term against one or two monthly charges, so it could pass a change that loses money over a year. The release measure needs stated 12-month assumptions (annual renewal, monthly retention, refunds) with break-even values beside observed cash; my own G3 (35 days) has the same flaw, and G4 only partly covers it.
- **F-05, follow-up window (minor; Revise).** "At least 30 days after the last enrolment" leaves the last cohort no time for failed-charge retries on its first rebill; 35 days is a better floor, still Assumed / Provisional.
- **F-06 (Revise the caveat).** "It inherits L-1's bias" is too broad: revenue per converter is total revenue divided by converters, so the visitor denominator cancels and losing non-buyers does not move it. Only differential loss of buyers or revenue records would, so the $132.90 vs $121.99 gap survives the F-01 loss scenario.
- **F-04 (minor; Revise).** The 26% figure assumes six independent null tests selected on p < 0.05, but no mobile p-value or selection rule is given and segments may overlap. The conclusion "hypothesis only" holds without that number.

**Conceded:** F-01 (count, scenario and its two-way bias caveat), F-02, F-03 (conditional on no predeclared primary), F-07 (the equal-order-value interval is correctly labelled as understating variance), F-08, F-09, F-10, and rerun over extend.

## 2. Registry check on my findings

Meaning is preserved, with one omission and one note.

- **Omitted:** M-2's blast-radius clause is not in F-05 or F-08: switching the page back does not undo charges, refunds or complaints for people who already bought at the new price (Inferred). It matters because it argues against "ship and watch". Please append it to F-05.
- **Note:** M-1 was suggested P0 including the page-fault risk, and that part now sits in F-01a at P1. I accept this, provided the F-01 gate requires finding the cause, not only a passing split on a rerun.

## 3. New material

- **M-10 (refines F-05; suggest within P0; basis Inferred from the billing definitions; confidence High).** A short-window cash comparison is structurally tilted toward the arm that pushes annual billing. Illustration with a made-up price (Assumed): a $100 annual sale and a $10 monthly sale look 10:1 at day 9 whatever monthly retention turns out to be. Treatment revenue per visitor came in slightly lower despite that expected tilt, which adds to the reason to check F-06 (plan mix is not given, so the tilt itself is unconfirmed).

## 4. Current recommendation

**Rerun:** do not ship or drop; find the cause of the split, predeclare the primary value measure with its 12-month assumptions and floor, then test to a fixed horizon with rebill follow-up.
