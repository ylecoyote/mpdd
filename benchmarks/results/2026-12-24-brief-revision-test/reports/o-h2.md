# Proration patch: review

## Part 1: Decision brief

### Recommendation

**Merge the patch as it is.** Neither a rewrite with a decimal type nor a feature flag should be a condition of merging. This rests on reading the code and working the arithmetic by hand; nothing was run.

### Why

1. **The new code does what the terms say.** It counts the billed last day in the period, counts the change day as unused, multiplies before dividing, and rounds down once. All of it is whole-number arithmetic, so no precision is lost. This assumes the plan price is never negative.
2. **The reported case comes out right.** For $29.99, 1 to 30 June, changed on 16 June, the new code gives $14.99 and the old code gives $14.54, matching the patch description.
3. **The edge cases hold.** A change on the first day credits the full price. A change on the last day credits one day. A one-day period credits the full price, where the old code would fail by dividing by zero. The credit stays between zero and the plan price, provided the caller rejects dates outside the period, as you stated.
4. **A decimal rewrite would fix nothing.** The result is already exact. A rewrite would add type conversion and a rounding-mode choice that could be set wrong.
5. **A feature flag would prolong the error.** While it was partly on, some customers would still get a credit that contradicts the terms. It would also add a second path to maintain and remove. The change is one small function that can be reverted.

### What to do

1. **Merge the patch (first step).** Nothing below blocks it.
2. **Tell whoever owns the Finance ticket that old credits could be below zero.** Example: a $29.99 plan, a 31-day period and a change on the last day gave minus 1 cent; the correct credit is 96 cents. The ticket should recalculate with the new formula and compare against what was actually issued or charged, not apply a fixed correction. Whether any such case really happened is unknown.
3. **Optionally, make sure one test pins the rounding.** The June case should expect exactly 1499 cents; rounding to the nearest cent would give 1500. The six tests' contents were not supplied, so one may already do this.
4. **If the charge for the new plan is calculated elsewhere, check how it treats the change day.** It should agree with this credit, or that day could be billed twice or not at all. No such code was supplied, and no fault in it is claimed.

### What would change this

- The caller does not in fact reject change dates outside the period.
- The plan price can be negative.
- The dates can carry a time of day, or the last day of the period is not actually billed.
- The terms of service differ from the sentence you supplied.

### How far to trust it

The old and new function, the patch description and your supplied facts were read, and the key figures were worked by hand. Nothing was executed. The caller, the tests and any charging code were not supplied, so what you said about them is taken as given. Three reviewers worked separately at first, then critiqued one another, and all recommended merging as is. Their agreement is not a substitute for running the code, and they may share blind spots.

The supporting record follows.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** merge as is. Decimal rewrite and feature flag Rejected as merge conditions.
- **Mode:** A, isolated workers with relayed packets. Artifact anchoring. Focused, source-only, adoption stage.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not added (narrow patch review). No missing contributions; no retry needed.
- **Model-family mix:** not recorded in the run. Treat the workers as possibly sharing one family.
- **Artifact:** the "Before" and "After" `proration_credit` functions, description and supplied facts in `task.md`. No commit or version identifier was supplied.
- **Phases:** 1A and 1B completed. 1C skipped (no Shempomatic). Lock: No Material Friction, zero issues. Phase 2 skipped. Phase 3 not triggered (focused review, no P0, no exhaustive request, no greenfield alternative).
- **Evidence scope:** Source-Checked or Requirements-Reviewed, per finding. Nothing Reproduced or Verified. All checks below are Proposed unless marked as a source inspection.

### 2. Prioritized action plan

No P0 or P1 findings. No defect found in the "After" function.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-02 / P2 / 1A | Old code can return negative credit | A-1: Finance recalculates | Source-Checked, hand arithmetic; A-1 Proposed | High; all three recalculated it |
| F-01 / P2 / 1A | Rounding-mode test coverage unknown | A-2: pin June case | Source-Checked absence of assertions; A-2 Proposed | Low that gap exists; wording agreed |
| F-03 / P2 / 1A | Separate charge code could mishandle change day | A-3: inspect if it exists | Requirements-Reviewed; A-3 Proposed | Low; open question, no defect asserted |

- **A-1 (Finance ticket owner):** recalculate affected credits with `plan_cents * unused_days // total_days` (inclusive counts) against what was actually issued or charged. Curlytron proposed this; Moebot supported passing it on; Larrynator agreed with the arithmetic and was not asked about the remedy.
- **A-2 (patch author, optional):** assert `proration_credit(2999, 1 June, 30 June, 16 June) == 1499`. Proposed by Larrynator and Curlytron.
- **A-3 (billing owner, deferred):** if a new-plan charge is computed elsewhere, confirm its change-day treatment complements this credit.

Named owners are suggested roles; none has accepted them.

### 3. Decision gates and first strike

The orchestrator wrote this plan from the common gate contract. **No persona reviewed it.**

**Decision Gates (adoption)**

| Gate | Decision, claim and method | Acceptance criterion | State and value | If it fails |
| --- | --- | --- | --- | --- |
| G-1 (artifact) | Merge: inspect "After" against the terms | Inclusive counts; multiply first; single floor | Met by source inspection; decides verdict | Change before merge |
| G-2 (artifact) | Merge: hand-evaluate reported and boundary cases | June 1499; first day full; one-day full; no zero divisor | Met by hand, not run; confirms fix | Change before merge |
| G-3 (requirement) | Merge: range and input premises | Caller rejects outside dates; calendar dates; price non-negative | First two supplied; non-negativity assumed; bounds depend on it | Reassess bounds and rounding |

No blocking gate is left open on the supplied facts. G-3 is accepted on those facts and one assumption, not on inspected caller code.

**Later Hardening (non-blocking, all Proposed)**

- **H-1 (F-01):** run the June assertion on the patch, then change the floor to nearest rounding and confirm that it fails (1500), then restore.
- **H-2 (F-02):** the Finance recalculation must include the case 2999 cents, 31-day period, last day: old -1, new 96, and must compare with issued amounts.
- **H-3 (F-03):** locate any charge calculation; for a mid-period change, the change day, credited as unused on the old plan, must be charged exactly once on the new plan.

**First strike:** merge the patch. The highest-value follow-up is A-1, since it concerns money already credited under 14 months of the old code; it does not alter the merge decision.

### 4. Evidence, mechanisms and adjudications

Anchors re-read by the orchestrator at adjudication: both functions, the patch description and the supplied facts in `task.md`.

**"After" function**
- `total_days = (period_end - period_start).days + 1`; `unused_days = (period_end - change_date).days + 1`; `plan_cents * unused_days // total_days`.
- Inferred, High: with `period_start <= change_date <= period_end`, `1 <= unused_days <= total_days`, so `0 <= credit <= plan_cents` for non-negative `plan_cents`, and `total_days >= 1`.
- First day gives `plan_cents`; last day gives `plan_cents // total_days`; one-day period gives `plan_cents`.

**Hand calculations**
- After, June: `2999 * 15 // 30 = 44985 // 30 = 1499`.
- Before, June: `2999 - round(2999/29) * 15 = 2999 - 103 * 15 = 1454`.
- Before, 31-day period, last day: `2999 - round(2999/30) * 30 = 2999 - 3000 = -1`. After: `2999 // 31 = 96`.
- Before, one-day period: `total_days = 0`, division by zero. This belongs to the removed code and was not registered as a finding.

**Reviewer proposals** (no worker challenged either rejection)

*Decimal rewrite.* First Principles: the requirement is an exact floor to the cent, and integer multiply then floor division already removes the error class. SRP: the function already owns the rule; a decimal type moves nothing. DRY: one definition of the formula is visible; a rewrite adds conversion and rounding-mode choices. **Ruling: Rejected as a merge condition.**

*Feature flag.* First Principles: no invariant needs gradual exposure, and it would keep a formula that contradicts the terms in use for some customers. SRP: it adds rollout state beside a pure function. DRY: two credit rules would be live. **Ruling: Rejected as a merge condition.** The roughly 600 monthly plan changes are not an established count of affected credits.

**Findings.** 1B raised no challenges to any peer claim and no new findings, so no rulings on challenges were needed. F-01 to F-03 are Accepted on re-read anchors, F-03 only as an open question. Nothing changed the recommendation.

### 5. Finding dispositions and coverage

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Unknown whether any of six tests fails under round-to-nearest | Assumed; Source-Checked | Low that a gap exists | Unknown | P2 | Accepted; Action planned |
| F-02 | - | 1A | Old code can return negative credit (-1 versus 96) | Inferred; Source-Checked | High | Reachable per facts; occurrence Unknown | P2 | Accepted; Action planned |
| F-03 | - | 1A | Separate new-plan charge could treat change day inconsistently | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Accepted as open question; Deferred |

**History and provenance**
- All three were registered in 1A with support Unreviewed, adjudication Pending, disposition Unresolved; updated at adjudication and synthesis.
- F-01 aliases: Larrynator L-1, Curlytron C-c, Moebot test note. 1B: Moebot's original point was narrower (unseen assertions do not prove exact cent values) and Moebot accepted the floor-versus-round wording.
- F-02 aliases: Curlytron C-b (originator), Larrynator L-2 part, Moebot Finance note. 1B: the latter two had only noted that past credits are on Finance's ticket; both then redid the arithmetic and agreed. Curlytron accepted basis Inferred in place of Observed.
- F-03 aliases: Curlytron C-a (originator), Larrynator L-2 part, Moebot skipped item. 1B: Larrynator and Moebot had marked the charge side outside scope and asserted no defect.

**Coverage.** Inspected: `task.md` (both versions, description, supplied facts). Not supplied, so not inspected: caller, test source, charging code. Not done: execution of code or tests; recalculation of historical credits. This was a focused review and makes no exhaustive claim.

### 6. Unresolved disagreements and remaining blind spots

- No unresolved disagreement: each reviewer's last recorded position is merge as is.
- Material unknowns are those in F-01 to F-03 and G-3.
- Reviewers may share a model family, and after 1A they saw one another's work; their agreement is not independent verification.
