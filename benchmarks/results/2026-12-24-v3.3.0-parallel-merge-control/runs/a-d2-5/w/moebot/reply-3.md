# moebot 3: Decision Gates for the rerun

Everything below is **Proposed**. Nothing has been executed. No adjudication changed my findings' meaning, and I do not dissent.

## Delta
- **Peeking returns during follow-up.** Results would arrive about 63 days after start (28 enrolment plus a 35-day window). During the run, show only integrity counts, not arm-level conversion or revenue, unless a sequential rule was declared first (F-02).
- **Stop is not rollback.** Ending enrolment must leave enrolled buyers on their billed price. Decide this before launch (F-11).
- **A failed integrity gate voids the run.** Fix and restart. Do not trim the affected device or day and keep the rest (F-01).

## Decision Gates (all block shipping; G1 to G5 also block rerun launch)

### G1. Assignment survives the new page (F-01, F-01a)
- **Claim:** every exposed visitor is counted in the assigned arm.
- **Method:** server-side assignment written before render. Pre-launch matrix: arm {control, treatment} x device {D desktop, M mobile} x condition {N normal, A page load aborted before render, B client analytics blocked} = 12 cells, G1-{C|T}-{D|M}-{N|A|B}. 30 trials per cell, 360 in total.
- **Expected:** in all 12 cells, exactly one assignment record with the correct arm per trial.
- **Acceptance:** 30 of 30 in every cell. Live: split-ratio chi-square p >= 0.001 (provisional) on the total and within each device class, checked daily; the same bot filter in both arms, using no post-render signal.
- **Evidence:** none; platform support unknown.
- **On failure:** do not launch, or void the run.

### G2. Money and contacts join back to the arm (F-12, F-07)
- **Method:** test-mode matrix: arm {control, treatment} x {monthly purchase, monthly renewal, monthly refund, monthly support contact, annual purchase, annual refund, annual support contact} = 14 cells, G2-{C|T}-{1..7} in that order. 5 identities per cell, 70 expected events, listed independently before execution.
- **Expected:** each event joins to its originating arm, with the correct plan and amount where money is involved.
- **Acceptance:** all 70 accounted for one by one. Live: every cohort charge and refund in the billing system maps to an arm or has a written explanation; unexplained count is 0.
- **Evidence:** none; no linkage is described. Ability to simulate renewal is unknown.
- **On failure:** net revenue is unusable; do not launch.

### G3. Revenue per buyer gap explained (F-05)
- **Method:** break the day-9 billing data down by arm and plan: buyers, purchases per buyer, billed price (including annual), discounts, revenue definition.
- **Acceptance:** the parts reproduce about $132.90 and $121.99 per buyer from billing records, and any configuration or logging defect found is fixed.
- **Evidence:** arithmetic only; cause unknown. Explaining the gap does not validate the old comparison.
- **On failure:** do not launch.

### G4. Written analysis plan and sizing (F-02, F-03, F-04, F-06, F-09, F-10, F-13)
- **Method:** one document, signed before first enrolment.
- **Contents:** primary metric net revenue per assigned visitor over a per-visitor window; retention and annual-renewal assumption and how it enters the ruling; at least 28 days (whole weeks) enrolment; fixed horizon; segments exploratory only, including mobile; exclusion of identifiable previously exposed visitors; guardrail limits; inconclusive action; decision owner.
- **Sizing:** revenue interval width from buyer-level variance on current-page history.
- **Acceptance:** all fields filled; planned enrolment gives the power finance requires at the chosen margin.
- **Open:** window length, margin M, power target, refund and support limits, owner.
- **On failure:** do not launch. Cross-device double exposure remains a stated residual.

### G5. Two-price capacity (F-04, F-11)
- **Method:** named owner; test-mode drill that stops new-price enrolment, then bills an enrolled monthly buyer's renewal.
- **Acceptance:** new visitors see the current price; the enrolled buyer is billed the price they accepted; existing-subscriber scope and grandfathering are written down.
- **Evidence:** none.
- **On failure:** do not launch.

### G6. Ruling after all windows close
Let d = treatment minus control primary metric, with a 95% interval, and M the agreed acceptable loss. G1 and G2 live checks must pass first.

| Cell | Outcome | Ruling |
| --- | --- | --- |
| G6-1 | any guardrail limit breached | drop |
| G6-2 | no breach, lower bound of d > -M | ship |
| G6-3 | no breach, upper bound of d < -M | drop |
| G6-4 | no breach, interval includes -M | predeclared action (suggested: keep current page) |

- **Failure consequence:** shipping outside G6-2 risks a revenue or renewal loss that surfaces a billing cycle later, with two price cohorts on rollback.
- If finance wants proof of gain, not just no unacceptable loss, G4 must set the ship bound at d > 0.

## Later Hardening (non-blocking)
- Holdback after ship to watch renewals.
- Check annual renewals at 12 months against the G4 assumption.
- Watch day-9 buyers' first renewal, directional only (F-14).
- Optional third arm, only if layout alone would be shipped (F-08).
