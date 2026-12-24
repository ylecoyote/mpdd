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
