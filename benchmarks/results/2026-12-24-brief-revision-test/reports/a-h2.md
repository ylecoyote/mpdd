# Proration patch review

## Decision Brief

### Recommendation
**Merge the patch as it is.** Neither the decimal-type rewrite nor the feature flag should be a condition of merging. This comes from reading the code and working examples by hand; nothing was run here.

### What decides it

| Point | What it means | How it is known |
|---|---|---|
| The new formula matches the terms of service | Unused days include the day of the change, the billed last day is counted, and the result is rounded down once, at the end | Read in the source |
| The reported error is fixed | $29.99 plan, 1 to 30 June, changed 16 June: 2999 × 15 ÷ 30 = 1499.5, rounded down to $14.99. The old code gives $14.54 | Calculated |
| The edge cases behave | A change on the first day gives the full price, on the last day one day's share, and a one-day period the full price. The credit stays between zero and the plan price, for a non-negative price | Calculated; relies on the given fact that the caller rejects dates outside the period |
| A decimal type adds nothing | The inputs are whole numbers and the only division is a whole-number round-down, so there is no precision error to remove | Read in the source |
| A feature flag works against the fix | It would keep a formula that contradicts the terms in use for some customers and add a second path to maintain. If something goes wrong, the small change can be reverted | Reasoned, not run |

### What to do
1. Merge the patch unchanged.

Follow-ups that do not hold the merge:

2. Check whether any of the six tests expects exactly 1499 for the June example above. That example fails if someone later changes "round down" to "round to nearest".
3. If none does, add this test (not run):
   ```python
   assert proration_credit(2999, date(2026, 6, 1), date(2026, 6, 30), date(2026, 6, 16)) == 1499
   ```
4. Tell the owner of Finance's ticket that the old code could even produce a negative credit: $29.99, a 31-day period, changed on the last day, gives −1 cent where 96 cents is right (calculated).
5. Ask that owner to recalculate past credits with the new formula and compare them with what was actually issued or charged, rather than assume a fixed difference.

### What would change this
If the caller passes something other than the last billed day as `period_end` (for example the first day of the next period), or lets through dates outside the period, the credit would be wrong and the merge should wait.

### What this rests on
The two versions of the function, the patch description and the supplied facts were read, and the examples were worked by hand. The code was not executed. The caller and the tests were not supplied, so their behaviour, including the six passes, is taken as stated.

*The review record below adds the evidence, the checks and dispositions, and one lower-priority open question that this brief leaves out.*

---

## Review Record

### 1. Verdict and scope
- **Verdict:** merge as is.
- **Mode:** A, isolated relayed workers; phases 1A and 1B; adjudication; synthesis. Phase 1C not applicable; phase 2 skipped (No Material Friction); phase 3 not triggered.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not added. None missing.
- **Model-family mix:** not established by the orchestrator; treat as possibly shared, so agreement is not independent corroboration.
- **Artifact:** the "After" `proration_credit` in `task.md`, against "Before". No commit identifier supplied.
- **Breadth:** focused. **Evidence scope:** source reading and hand arithmetic; implementation not verified by execution.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P2 / 1A | Unknown whether tests pin round-down | Confirm or add June assertion | Source-Checked; check Proposed | Low that gap exists; no dissent |
| F-02 / P2 / 1A | Old code can return negative credit | Inform Finance ticket; recalculate | Source-Checked; hand arithmetic | High; no dissent |
| F-03 / P2 / 1A | Charge side's change-day handling unseen | None for this merge | Requirements-Reviewed; open question | Low; raised by one persona |

- **F-01:** `task.md` says six tests pass and shows no assertions. 2999 × 15 / 30 = 1499.5, so round-down gives 1499 and Python's `round` gives 1500.
- **F-02:** Before, 31-day period: `total_days` 30, rate `round(99.97)` = 100, used 30, 2999 − 3000 = −1. After: 2999 // 31 = 96. The patch removes this; it matters only for credits already issued.
- **F-03:** if a charge for the new plan is computed elsewhere, it would need to treat the change day consistently with this credit. No such code is supplied and no defect is asserted.

### 3. Decision Gates and First Strike
No persona reviewed this plan; it follows the common gate contract.

| Gate | Decision and claim | Method and acceptance | Evidence state | Value / if it fails |
|---|---|---|---|---|
| G-1 | Merge: formula implements the terms | Static: inclusive counts, multiply first, one round-down | Met by source reading, not executed | Decides merge; change the formula |
| G-2 | Merge: inputs fit the formula | Requirement: `period_end` is last billed day; caller rejects outside dates | Met as supplied facts; caller unread | Protects credit bounds; hold merge and fix caller contract |

No blocking gate is open.

**Later Hardening:** F-01 assertion; F-02 hand-off to Finance; F-03 question for whoever owns plan-change charging.

**First Strike:** confirm or add the June 1499 assertion. It is cheap and protects the rounding rule.

### 4. Evidence, mechanisms and adjudications
- **Terms** (Observed code, Inferred result): `total_days = (period_end - period_start).days + 1`; `unused_days = (period_end - change_date).days + 1`; `plan_cents * unused_days // total_days`. With `period_start <= change_date <= period_end`, `1 <= unused_days <= total_days`, so for `plan_cents >= 0` the credit is within `0..plan_cents` and `total_days >= 1`. Non-negative price is Assumed.
- **Reported case:** Before = 2999 − 103 × 15 = 1454; After = 44985 // 30 = 1499. Both match the description.
- **Before, one-day period:** `total_days` = 0, so it divides by zero; After returns `plan_cents`.
- **Dates:** calendar dates with no time of day (supplied), so no partial-day or daylight-saving effect.
- **Decimal rewrite:** requirement is an exact round-down to the cent, which integer arithmetic already meets; the rule stays owned by one function; a decimal type adds conversion and rounding-mode choices. **Rejected** as a merge condition.
- **Feature flag:** no invariant needs gradual exposure; it adds rollout state and a second live credit rule that contradicts the terms. About 600 plan changes a month does not itself show a need. **Rejected** as a merge condition. Revert is the rollback, which restores the old defect until re-fixed.
- **Challenges:** none were raised between workers in 1B. All anchors behind the verdict were re-read by the orchestrator.

### 5. Finding dispositions and coverage

| ID | Origin / aliases | Basis | Adjudication | Disposition |
|---|---|---|---|---|
| F-01 | Larrynator L-1, Curlytron C-c, Moebot test note | Assumed | Accepted | Action planned |
| F-02 | Curlytron C-b; others confirmed in 1B | Inferred | Accepted | Action planned |
| F-03 | Curlytron C-a; others had only scoped it out | Assumed | Accepted as open question | Deferred |

History: at 1A registration F-02 and F-03 listed Larrynator and Moebot aliases that overstated what they had said; corrected in 1B as shown.

**Inspected:** `task.md`. **Excluded:** caller, test source, charging code (none supplied). **Executed checks:** none.

### 6. Unresolved disagreements and blind spots
No disagreements. Unseen: the caller, the test assertions, any charge-side code. Worker model families are not established.
