# Moebot 3: decision gates

All checks are **Proposed**. Nothing was executed. Release stage: every gate blocks. Order: G4 and G3, then G1, then the rerun, then G2.

## New detail
- **The ramp already charges the new price.** Price honouring and harm limits (G3, G4) must be signed before G1's ramp, not just before the rerun. Ramp outcomes stay unread and are excluded from the G2 analysis.
- **Make the detector fail first.** A clean reconciliation counts only after it has listed deliberately dropped treatment records (G1 cells P1 and P2).
- **Stopping is one-directional.** G3 can halt for harm; no interim read can ship. G2 is read once, when the last enrolled visitor has reached horizon H.

## G1: exposure integrity (F-01, F-11; decision: start the rerun)
- **Method:** reconcile every assignment-time ID with recorded exposure, by arm and device. Each unrecorded ID needs a named exclusion rule that is applied before assignment or blind to arm. Whether such an assignment-time record exists is unverified.

| Cell | Traffic | Device | Expected |
|---|---|---|---|
| P1 | test, 100 treatment records dropped on purpose | mobile | all 100 listed |
| P2 | same | non-mobile | all 100 listed |
| R1 | real A/B ramp | mobile | zero unexplained missing IDs, or within the limit |
| R2 | real A/B ramp | non-mobile | same |

- **Acceptance:** 4 cells, one run each, all pass; and the total ramp split passes a 50/50 chi-square at p ≥ 0.001. Provisional (Assumed) ramp size: at least 83,700 assigned visitors and whole weeks, for about 90% power against a 50.79/49.21 split. The per-arm limit on unexplained loss is **open**.
- **Value:** separates a fixed pipeline from a repeat of the mismatch.
- **Failure:** no rerun. The day-9 data stay unusable unless the lost records are recovered.

## G2: decision rule (F-03, with F-12, F-14; decision: ship or drop)
- **Method:** requirement check of a signed, dated plan before first exposure. It names net collected revenue per assigned visitor, after refunds; horizon H; annual-revenue treatment (retention model with assumptions, or cash view with its annual bias stated); margin δ; sample size; stop rule; segments; decision owner.
- **Acceptance:** every field filled. H, δ, sample size and the model are **open**.
- **Rule:** interval for treatment minus control: lower bound > δ, ship; upper bound < δ, drop; otherwise inconclusive, keep the current page.
- **Value:** stops growth and finance choosing the reading afterwards.
- **Failure:** no ship and no drop.

## G3: guardrails and harm stop (F-08; decisions: continue, ship)
- **Method:** refunds and support contacts per assigned visitor, by arm, on a predeclared review schedule with a named on-call owner who can switch treatment off.
- **Acceptance:** limits, schedule and the rule allowing for repeated looks are **open** but fixed before the ramp. A switch-off drill on the test path shows new visitors get the current page and price.
- **Value:** bounds customer harm during exposure.
- **Failure:** a breach stops enrolment and blocks ship. Missing data counts as not passed.

## G4: price honouring (F-13; decisions: start ramp, ship)
- **Method:** written policy covering monthly and annual buyers at the new price under four outcomes: ship, drop, inconclusive, harm stop. It also covers what existing customers see.
- **Acceptance:** all outcomes have a price, renewal treatment, refund position and named owner; billing can carry it out, shown on a test account for each plan.
- **Value:** makes a drop or halt executable, since billed buyers cannot be cleanly rolled back.
- **Failure:** no exposure to the new price.
