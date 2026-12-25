# Proration patch review

## Decision Brief

### Recommendation

**Merge the patch as it is.** No defect was found in the new function. It was read and checked by hand, not run. Neither the decimal rewrite nor the feature flag needs to happen first.

### What decides it

| Point | What it means | How it is known |
| --- | --- | --- |
| The new formula follows the terms of service | It counts the billed last day and the change day, multiplies before dividing, and rounds down once, to the cent | Read in the source and reasoned from it |
| The reported case comes out right | $29.99, 1 to 30 June, changed on 16 June: new code $14.99, old code $14.54 | Calculated by hand |
| The edges hold | First day gives the full price; last day gives one day's share, rounded down; a one-day period gives the full price (the old code would divide by zero) | Reasoned, not run. Assumes the price is not negative, and relies on the stated rule that the caller rejects dates outside the period |
| A decimal type would fix nothing | The inputs are whole numbers and the division is exact integer division. A rewrite adds conversions and rounding choices that could go wrong | Read in the source |
| A feature flag would do harm for little gain | It would keep a formula that contradicts the terms live for some customers, and add a second path to remove later. The change is one small function that can be reverted | Reasoned. The revert has not been tried |

About 600 customers change plan each month. That is not the number of credits the old code got wrong, which is unknown.

### What to do

No open check blocks the merge.

1. Merge the new version of the function as written. To undo it, revert the change.

**Can follow later**

2. Make sure a test fails if rounding down is ever replaced by rounding to nearest. The June case does this, because the exact value is 1499.5 cents. If none of the six tests covers it, add this (not run; use any year):
   ```python
   assert proration_credit(2999, date(2026, 6, 1), date(2026, 6, 30), date(2026, 6, 16)) == 1499
   ```
3. Tell the owner of Finance's ticket that the old code could produce a **negative** credit. For a $29.99 plan in a 31-day period, changed on the last day, it gives -1 cent; the correct credit is 96 cents. This is calculated by hand. Whether it happened to any customer is unknown.
4. Ask that owner to recalculate past credits with the new formula and compare them with what was actually issued or charged, rather than assume a fixed difference.
5. If other code calculates the charge for the new plan, check that it treats the change day consistently with this credit. Otherwise that day could be billed twice or not at all. No such code was supplied, and no fault in it is known.

### What would change this

Reconsider if any of these turns out to be untrue: the price is never negative; the caller rejects change dates outside the period; the three dates are plain calendar dates; the code being merged is the code reviewed.

### What this rests on

The old and new functions, the patch description and the supplied facts were read, and the figures were worked by hand. Nothing was run. The test code and the calling code were not supplied, so "all six tests pass" is taken as stated and does not show that they check exact cent values.

The review record below holds the evidence and the disposition of each finding.

## Review Record

### 1. Verdict and scope

- **Verdict:** merge as is.
- **Mode:** A (isolated workers, relayed). Phases run: 1A, 1B, adjudication, synthesis.
- **Roster:** Larrynator, Curlytron, Moebot; none missing. Shempomatic not added (narrow patch review).
- **Model-family mix:** not recorded in the run record, so no family diversity is claimed.
- **Artifact:** the "After" `proration_credit` in `task.md`, compared with "Before". No commit or hash supplied.
- **Breadth and stage:** focused; adoption (merge).
- **Evidence scope:** Source-Checked for the function; hand arithmetic; no code executed; no change applied.
- **Not inspected:** caller source, test source, charge-side code, past credit data.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P2 / 1A | Unknown whether tests distinguish floor from nearest | Pin June case, optional | Source-Checked; fix Proposed | Low that gap exists; accepted in 1B |
| F-02 / P2 / 1A | Old code can give negative credit | Finance recalculates against issued amounts | Source-Checked; hand arithmetic | High (arithmetic); remedy from Curlytron |
| F-03 / P2 / 1A | Charge side may treat change day differently | Inspect charge code, if any | Requirements-Reviewed; open question | Low; no defect asserted |

The merge verdict is consensus: all three recommended it in 1A and kept it in 1B. Agreement is not executed verification. The F-02 remedy wording and the F-03 final wording were not put to every persona again.

### 3. Decision gates and First Strike

The orchestrator wrote these gates from the common gate contract. **No persona reviewed them.**

| Gate | Decision and mechanism | Method and acceptance | State and consequence of failure |
| --- | --- | --- | --- |
| G-1 | Merge: credit must follow the terms | Read "After": inclusive counts, one final floor; June gives 1499; boundaries stay within 0..plan_cents | Met by source reading and hand arithmetic; a failure would mean change first |

G-1 rests on two supplied, uninspected premises: the caller's range check and calendar-date inputs. Non-negative `plan_cents` is Assumed.

**Later Hardening (non-blocking):**
- **H-1 (F-01):** a test asserting 1499 for the June case. Acceptance: it passes on "After" and fails when the floor is replaced by round-to-nearest. Proposed, not run.
- **H-2 (F-02):** recalculate past credits with the new formula against amounts actually issued or charged. Control case: 2999, 31-day period, last day: old -1, new 96. Proposed.
- **H-3 (F-03):** inspect any charge calculation. Acceptance: the change day is billed exactly once across credit and charge. Proposed.

F-03 holds no gate on this merge: the terms fix what the credit must include, whatever other code does. A mismatch there would need its own fix. It remains untested.

**First Strike:** run the June assertion against "After", then against a round-to-nearest mutation, when execution is permitted. It is cheap and settles whether the exact-cent behavior is protected, together with a look at the six existing tests. It is not a merge condition.

### 4. Evidence, mechanisms and adjudications

The orchestrator re-read the "Before" and "After" functions, the patch description and the supplied facts at adjudication. Caller and test behavior could not be re-read.

- **Terms match:** `total_days = (end - start).days + 1`; `unused_days = (end - change).days + 1`; `plan_cents * unused_days // total_days`. With start <= change <= end, 1 <= unused <= total.
- **June:** After: 2999 × 15 // 30 = 44985 // 30 = 1499. Before: 2999 - round(2999/29) × 15 = 2999 - 103 × 15 = 1454.
- **F-02:** Before: 2999 - round(2999/30) × 30 = 2999 - 3000 = -1. After: 2999 // 31 = 96. This is a defect of "Before" that the patch removes.

No worker raised a challenge to a peer's claim. Registry fidelity corrections from 1B:

- **F-01:** Moebot's note was narrower (unseen assertions do not prove exact cents). The floor-versus-nearest wording and the June remedy are Larrynator's and Curlytron's; Moebot accepted the wording.
- **F-02:** originated by Curlytron only. Larrynator and Moebot had noted only that past credits are on Finance's ticket; both re-did the arithmetic in 1B and agree. Basis changed from Observed to Inferred; Curlytron accepted.
- **F-03:** originated by Curlytron only. Larrynator and Moebot had marked the charge side outside scope and asserted no defect.

**Reviewer proposals (principle check, then ruling):**

- **Decimal rewrite.** First Principles: the requirement is an exact floor to the cent, which integer multiply then floor division already meets. SRP: the function already owns the rule; a decimal type moves nothing. DRY: one definition of the formula is visible; a rewrite adds conversion and rounding-mode choices. **Rejected** as a merge condition.
- **Feature flag.** First Principles: no invariant needs gradual exposure, and the flag would keep a formula that contradicts the terms in use. SRP: it adds rollout state beside a pure function. DRY: two credit rules would be live. **Rejected** as a merge condition.

**Materiality lock:** No Material Friction; zero locked issues. Phase 1C skipped (Shempomatic inactive), Phase 2 skipped (no locked issue), Phase 3 not triggered (focused review, no P0, no exhaustive request).

### 5. Finding dispositions and coverage

| ID | Basis | Support | Adjudication | Disposition | Aliases |
| --- | --- | --- | --- | --- | --- |
| F-01 | Assumed | Source-Checked (six tests listed, no assertions shown) | Accepted | Action planned, non-blocking | L-1, C-c, Moebot test note |
| F-02 | Inferred | Source-Checked | Accepted | Action planned: hand to Finance ticket | C-b, part of L-2, Moebot Finance note |
| F-03 | Assumed | Requirements-Reviewed | Accepted as an open question | Deferred: outside patch, no code supplied | C-a, part of L-2, Moebot skipped item |

Reachability: F-01 Unknown; F-02 reachable per supplied facts, occurrence Unknown; F-03 Unknown.

Coverage: inspected `task.md` only as the target. Excluded or unavailable: caller, tests, charge side, historical data. Checks executed: none. Hand arithmetic and source reading only.

### 6. Unresolved disagreements and remaining blind spots

No disagreement remains. Blind spots are the unsupplied caller, tests and charge code (F-01, F-03), the Assumed non-negative price, and unknown historical impact (F-02). Model families were not recorded, so shared blind spots among the workers cannot be ruled out.
