# Moebot, Iteration 3 (validation plan checks)

Context is complete. I dispute no ruling on my findings' wording. All gates are **Proposed, unexecuted**. All thresholds marked (P) are Assumed / Provisional.

## New bullets

- **m-LOOKS (suggest P1, relates to F-02; Inferred):** the day-63 and day-93 reads are two looks. Without a predeclared error split the design repeats the peeking defect. Use a 97.5% interval at each read (P).
- **m-REFUND (suggest P1, relates to F-03a, F-08; Assumed):** if the annual refund window outlasts the read, V overstates the arm with more annual buyers. Either the window closes before the read, or a predeclared refund reserve is applied to both arms.
- **Falsify the instruments first:** feed the split check the stopped test's counts (it must alarm) and feed the V code a pure plan-mix shift (it must return zero).

## Decision Gates (all block ship)

**G1. Split integrity (F-01).** Decision: may rerun outcomes count? Claim: both arms are recorded alike. Method: by-arm count test on a cross-product of stage {assignment, exposure} x population {all, mobile, non-mobile}, 6 cells S1-S6, real treatment served, checked daily and at close. Controls: 61,200 / 59,300 must alarm; 60,250 / 60,250 must pass. Accept: every cell p >= 0.001 (P); both controls behave. Value: stops a biased rerun early. Failure: stop, fix, restart enrollment at zero.

**G2. Price and logging integrity (F-04, F-09, F-13).** Decision: launch rerun. Claim: each arm shows, charges and logs its configured price. Method: cells P1-P4 = arm {control, treatment} x plan {annual, monthly}, 30 test checkouts each; plus return visits R1 (control) and R2 (treatment), 30 each. Also reconcile the old test's by-arm revenue to billing records. Accept: 120/120 checkouts match displayed, charged and logged price; 60/60 returns keep the arm; ledger difference <= 0.5% per arm (P) or explained. Named decisions on existing subscribers and prior-exposed visitors (same rule in both arms). Cross-device exposure stays a stated residual. Failure: no launch.

**G3. Value metric (F-03, F-03a).** Decision: ship or not. Method: deterministic fixtures, 1,000 visitors and 100 buyers per arm, monthly 10, annual 120, one run each:

| Cell | Change | Expected delta |
|---|---|---|
| V1 | annual share 20% control, 80% treatment, full retention | 0% |
| V2 | 20% both; treatment monthly buyers stop after charge 6 | -40% |
| V3 | 20% both; treatment annual price 132, full retention | +2% |

(For V1, a 35-day cash metric would report +150%.) Accept: all three exact; live read uses the adjudicated 360-day rule, with refunds handled per m-REFUND. Evidence still needed: retention history. Failure: metric cannot decide; hold.

**G4. Predeclaration (F-02, F-05, F-06, F-07).** Method: dated document before launch. Accept: names V as sole primary; owner's m and its sign meaning; retention scenarios; two reads and their error split; final stop date and default; segments exploratory only. No outcome-based stop. Failure: results cannot justify shipping.

**G5. Power (F-14).** Method: variance of 360-day value from billing history, sized against m. Accept: planned visitors per arm give >= 80% power (P) with at least 28 days of enrollment. Value: avoids another "not significant". Failure: lengthen enrollment or owner changes m before launch, never after.

**G6. Guardrails and exit (F-08, F-12).** Method: requirement decision plus by-arm counts of refunds and support contacts per assigned visitor. Accept: owner-set ceilings (open); named rollback owner; written rule on what existing buyers keep. Failure: breach means drop; missing owner or ceiling means hold.

## Later Hardening

- F-10: separate layout from price only if a partial ship is considered.
- F-11: after shipping, compare weekly conversion to detect novelty decay.
- F-07: test mobile separately only as a new predeclared experiment.
