# New pricing page: MPDD review of the experiment readout

## 1. Verdict and scope

**Rerun. Do not ship now, and do not record a "drop" yet. Keep the current page while you rerun.**

Neither lead's position is supported by the readout.

- **Ship (growth) is not supported.** The arms do not match a 50/50 split, the test was stopped early on its own result, and the revenue figure cannot measure the value of a change that moves buyers between annual and monthly billing.
- **Drop (finance) is not supported.** No harm is established. Revenue per visitor of -1.7% has no interval and covers only the first purchase.
- **Why not extend:** more days on the same pipeline add data with the same unexplained imbalance, on top of a result-driven stop.

The main cost of rerunning is time: after the split fault is fixed, the first decision read comes about day 63 and the last about day 93, or later if the sizing gate (G5) calls for more enrollment. If the owner will not fund that, keep the current page and record it as a business choice, not as evidence that the new page is harmful.

**Scope of this review**

- **Mode:** MPDD Mode A with relayed isolated workers. An orchestrator wrote file packets and a separate session ran one agent per persona, continued across phases.
- **Personas:** Larrynator, Curlytron, Moebot. Shempomatic was not used. None missing, no retries.
- **Model family:** not recorded in the orchestrator's inputs. Assume the workers share one family, so agreement is not independent corroboration.
- **Isolation:** workers were told which files to read. The orchestrator could not verify enforcement.
- **Artifact:** `task.md` as supplied (readout lines 7 to 14). Focused review, release decision.
- **Evidence achieved:** the readout was re-read and arithmetic on its figures recomputed. No raw data, code or dashboard was inspected. Every remedy and gate below is **Proposed and unexecuted**.

## 2. Prioritized action plan

Priority: P0 blocks the decision or the rerun design, P1 is material, P2 is later improvement.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Split inconsistent with 50/50 | Find cause; check by-arm counts (G1) | Inferred from counts; cause unknown | High; all three |
| F-02 / P0 / 1A | Stopped early on significance | Predeclare reads and error split (G4) | Stop observed; inflation inferred | High; all three |
| F-03 / P0 / 1A | First-purchase revenue cannot value the change | 360-day net revenue per visitor (G3) | Inferred from billing terms | High; all three |
| F-03a / P0 / 1B | Short revenue windows favor annual-heavy arm | Same 360-day horizon for both (G3) | Inferred; conceded by others | High if plan mix differs |
| F-14 / P0 / 2 | Conversion sizing does not size revenue | Size from revenue variance (G5) | Arithmetic lower bound | High; all three |
| F-15 / P0 / 3 | Two decision reads are two looks | 97.5% interval at each read (G4) | Inferred | High; two personas, third not asked |
| F-04 / P1 / 1A | Revenue per buyer down about 8% | Reconcile prices, logs, billing (G2) | Inferred; no interval | Low to Medium |
| F-05 / P1 / 1A | "Not significant" does not mean no harm | Require an interval (G4) | Inferred | High |
| F-06 / P1 / 1A | No stated primary metric or margin | Dated predeclaration (G4) | Absent from readout | Medium |
| F-07 / P1 / 1A | 12 metrics, 6 segments; mobile selected | Segments exploratory only (G4) | Counts observed; risk inferred | High |
| F-08 / P1 / 1A | Refunds, renewals, mix, support unmeasured | Measure; set ceilings (G3, G6) | Gap observed; harm unknown | High on the gap |
| F-09 / P1 / 1A | Visitors may see two prices | Sticky arm; owner decides cross-device (G2) | Assumed | Low |
| F-12 / P1 / 1A | Shipping is not fully reversible | Rollback owner and buyer terms (G6) | Inferred | Medium; one persona raised |
| F-13 / P1 / 1B | Prior visitors may return in rerun | One stated rule for both arms (G2) | Assumed | Low |
| F-16 / P1 / 3 | Late purchases shift read dates | Fix purchase window w (G4) | Assumed | Low; one persona |
| F-18 / P1 / 3 | Open refunds can flatter annual-heavy arm | Close window or reserve (G4) | Assumed | Medium; one persona |
| F-10 / P2 / 1A | Layout and price bundled | Split only for a partial ship | Observed | High |
| F-11 / P2 / 1A | Nine days cannot show novelty or slow buyers | Full weeks; watch after ship | Inferred | Medium |
| F-17 / P2 / 3 | Plan switches not modelled | Report switches by arm | Assumed | Low; one persona |

**Order of work**

1. Locate the split fault (first strike, section 3).
2. Name a decision owner who sets the margin and accepts the 360-day horizon.
3. Predeclare (G4) and size (G5).
4. Pass G1, G2, G3 and G6, then launch the rerun.

While this runs, follow the buyers from the stopped test for refunds, support contacts and the first 30-day renewal, if their arm labels were kept. This is descriptive only and cannot justify shipping.

**Dissent and changes of position**

- The margin's meaning is open. Curlytron and Moebot wrote it as a tolerated loss. Larrynator allowed either a tolerated loss or a required gain. The owner decides.
- In phase 2 Larrynator put the first read at day 93 and the others at day 63. Larrynator's phase 3 design uses day 63 when purchases count on the first visit only, so this closed.
- Curlytron proposed an early ship at day 28 based on break-even retention, then withdrew it. Moebot rejected it.

### What would change the recommendation

| Change to | Condition |
| --- | --- |
| **Extend or re-analyze** the current test | Assignment logs show the imbalance is a counting artifact, unrelated to arm outcomes and correctable equally in both arms. Corrected counts pass the split check. A valid sequential correction exists for the day-9 stop. Buyers can still be followed for the value metric. |
| **Ship** | A clean rerun passes the split check, refunds have closed (or a predeclared reserve applies), guardrails hold, and the lower bound of the value difference clears the margin in every retention scenario. |
| **Drop** | In a clean rerun the upper bound is below the margin in every scenario, or a guardrail is breached. |
| **Keep the current page, "not established"** | The last read is still inconclusive, or the owner will not fund a test that can resolve the margin. |

An untestable change is a reason not to ship. It is not evidence of harm. A rise in mobile conversion alone would not change the recommendation.

## 3. Decision gates and first strike

**First strike:** pull the stopped test's counts by arm at assignment and at page exposure, split by device and browser. This needs data outside the readout. It is the cheapest step with the most decision value: it shows where visitors are lost and whether rerun or re-analysis is the right path.

### Rerun decision design (Proposed)

**Metric.** V = net revenue per assigned visitor over days 0 to 359, after refunds, by arm.

- An annual buyer contributes the annual price paid. This assumes the annual term is 12 months.
- A monthly buyer contributes observed charges up to charge K, plus the monthly price times the expected number of later charges up to charge 11 (days 0, 30, ..., 330), for those still paying at K.
- K = 1 at the day-63 read and K = 2 at the day-93 read, the same for every buyer.
- A non-buyer contributes 0.
- Later retention is predeclared per arm as scenarios. The treatment's retention must not default to the control's, because its price differs.
- Value after day 359, including annual renewal, is ignored. The owner must accept this.
- If no retention history exists, report the break-even retention and wait longer. Do not invent a model.

If each arm's retention range is independent of the other's, testing the two extreme corners is enough: treatment low with control high for ship, the reverse for drop. Linked scenarios must all be evaluated.

**States and dates.** E is the enrollment length in days (at least 28). w is the number of days after first assignment in which a purchase counts. The first read is at day E+w+35 and the last at E+w+65: days 63 and 93 when E=28 and w=0. If the refund window R outlasts the last read, set it to E+w+R before launch.

| State | Next |
| --- | --- |
| Planned | Enroll, once everything is predeclared and the split check passes on the real treatment |
| Enroll | Follow at day E; void on a split alert; drop on a guardrail breach |
| Follow | First read; new visitors get the current page |
| First read | Ship, drop, or wait for the last read |
| Last read | Ship, drop, or keep the current page |

At each read apply in this order: a failed split check voids the result; a guardrail breach drops; no ship while any buyer's refund window is open (unless a reserve was predeclared); ship if every scenario's lower bound clears the margin; drop if every scenario's upper bound is below it; otherwise move on.

### Decision Gates (all block shipping)

Numbers marked (P) are provisional assumptions. Moebot wrote G1 to G6. No other persona reviewed them. The orchestrator added the items marked (O), also unreviewed.

| Gate | Decision and claim | Method and acceptance criterion | Value / if it fails | Status |
| --- | --- | --- | --- | --- |
| G1 Split (F-01) | May rerun data count? Both arms recorded alike | Cells S1-S6 below; all pass, both controls behave | Stops biased rerun / restart at zero | Proposed |
| G2 Price and logging (F-04, F-09, F-13) | May rerun launch? Arms show, charge and log correctly | Cells P1-P4, R1-R2 and checks below | Finds treatment defects / no launch | Proposed |
| G3 Metric (F-03, F-03a, F-08) | Can V decide? It ignores billing timing | Fixtures V1-V3 below; all exact | Prevents timing bias / hold | Proposed |
| G4 Predeclaration (F-02, F-05 to F-07, F-15, F-16, F-18) | May results justify shipping? Rules fixed in advance | Dated document, contents below | Prevents peeking / results cannot justify ship | Open decisions |
| G5 Sizing (F-14) | Can the test resolve the margin? | Billing-history variance; at least 80% power (P), 28+ days, using 97.5% intervals | Avoids another null / lengthen, or change margin before launch only | Open |
| G6 Guardrails and exit (F-08, F-12) | Is shipping safe to carry? | Owner ceilings for refunds and support contacts per visitor; rollback owner; written rule for existing buyers | Limits harm / breach drops, missing owner or ceiling holds | Open decisions |

**G1 cells (6).** Stage {assignment, exposure} by population {all, mobile, non-mobile}, with the real treatment served, checked daily and at close.

| Cell | Stage | Population | Expected |
| --- | --- | --- | --- |
| S1 | assignment | all | p >= 0.001 (P) |
| S2 | assignment | mobile | p >= 0.001 (P) |
| S3 | assignment | non-mobile | p >= 0.001 (P) |
| S4 | exposure | all | p >= 0.001 (P) |
| S5 | exposure | mobile | p >= 0.001 (P) |
| S6 | exposure | non-mobile | p >= 0.001 (P) |

p is the chi-square test against 50/50. Controls: counts of 61,200 / 59,300 must raise the alarm; 60,250 / 60,250 must pass.

**G2 cells (6).**

| Cell | Case | Trials | Expected |
| --- | --- | --- | --- |
| P1 | control, annual checkout | 30 | all 30: shown, charged and logged price match |
| P2 | control, monthly checkout | 30 | all 30 match |
| P3 | treatment, annual checkout | 30 | all 30 match |
| P4 | treatment, monthly checkout | 30 | all 30 match |
| R1 | control return visit, same device | 30 | all 30 keep the arm |
| R2 | treatment return visit, same device | 30 | all 30 keep the arm |

Also required:

- The server assigns the arm once, logs it before the page renders, and copies it with the shown price onto each order and subscription as a field that never changes. Every test charge maps to exactly one arm. Whether the current system already does this is unknown.
- The stopped test's revenue by arm matches billing records within 0.5% per arm (P), or the gap is explained.
- The owner states rules for existing subscribers and for visitors exposed in the stopped test, applied equally to both arms.
- The owner decides whether cross-device exposure to two prices is tolerable. No test here covers it.

**G3 fixtures.** 1,000 visitors and 100 buyers per arm, monthly price 10, annual price 120, one deterministic run each. V3 changes only the treatment's annual price.

| Cell | Setup | Expected difference in V |
| --- | --- | --- |
| V1 | annual share 20% control, 80% treatment; full retention | 0% (a 35-day cash metric would show +150%) |
| V2 | annual share 20% both; treatment monthly buyers stop after their sixth charge | -40% |
| V3 | annual share 20% both; treatment annual price 132; full retention | +2% |

**G4 contents.**

- V as the only primary metric, with its retention scenarios.
- The margin, and whether it is a tolerated loss or a required gain.
- Two reads with a 97.5% interval each (P), which keeps combined error at or below 5% under each scenario.
- The last read date, and "keep the current page" as the default.
- No outcome-based stop except a predeclared guardrail breach.
- Segments, including mobile, exploratory only.
- (O) The purchase window w, identical in both arms.
- (O) Refunds: windows close before shipping, or a reserve predeclared for both arms.

### Later hardening (non-blocking)

- Separate layout from price only if a partial ship or redesign is considered (F-10).
- After any ship, track weekly conversion for fading novelty (F-11).
- Test a mobile effect only as a new predeclared experiment (F-07).
- Report switches between monthly and annual by arm (F-17).

## 4. Evidence, mechanisms and adjudications

### F-01: the split is broken

Expected 60,250 per arm; recorded 61,200 and 59,300. Chi-square = 2 × 950² / 60,250 = 29.96, p about 4×10⁻⁸, assuming independent assignment at exactly 50%. Chance is not a reasonable explanation. The cause and the direction of bias are unknown.

Illustration only, not an estimate: if treatment lost 1,900 visitors relative to control and none of them would have bought, conversion is 3.22% instead of 3.32%. The lift falls from +7.1% to about +3.8% (p about 0.24), and revenue per visitor becomes -4.8% instead of -1.7%. A different kind of loss could move results the other way.

An A/A test (same page in both arms) cannot clear this, because a fault in the new page's load or event path would not appear. Hence G1 serves the real treatment.

### F-02: the early stop

The reported p = 0.03 matches an ordinary single-look test (z about 2.17). It was not corrected for stopping when the result looked good, so the true false-positive rate is higher by an unknown amount. A boundary of about |z| 3.5 is what one common sequential method might have required at this point. It is illustrative only, since no such plan existed and it should not be applied after the fact.

### F-03, F-03a, F-04: conversion is not value

Annual bills once; monthly bills every 30 days. First-purchase revenue therefore compares billing schedules as much as value, to the extent plan mix differs between arms, which is not reported.

The same problem affects any short fixed window: by day 35 a monthly buyer has paid at most twice. Some 1A and 1B proposals used 35 or 65 days as the metric. That was rejected. Those days survive only as points to observe monthly retention.

Implied first-purchase revenue per buyer is $4.12 / 3.10% = $132.90 in control and $4.05 / 3.32% = $121.99 in treatment, about -8.2%. It comes from rounded figures, has no interval, and may reflect plan mix, a price or logging defect, the split fault, or noise.

### F-14 and F-15: the rerun may still be unable to decide

Twenty-eight days (about 187,000 per arm at the current rate, assuming new unique visitors) can detect about a 5% relative conversion lift in a single-look test at 80% power. Revenue is noisier.

- **First-purchase revenue now** (orchestrator arithmetic, no persona review): counting only buy or not buy, the 95% interval on -1.7% runs at least from about -8% to +4%. It ignores the split fault. The data cannot tell a material loss from a gain.
- **Rerun, one look:** Moebot estimated that a loss tolerance of about 5.7% to 7.3% is the smallest that 28 days can resolve, assuming the spread of buyer value is 0.5 to 1.0 times its mean.
- **Rerun, two 97.5% looks** (orchestrator extrapolation): the same assumption gives about 6.3% to 8.0%.
- **A 2% tolerance** would need at least about 8 times the 28-day sample, about 1.5 million per arm or about 220 days of enrollment (orchestrator lower bound, excluding retention uncertainty).

These figures assume 80% power when the true effect is zero. **Set the margin and check this before building anything.** If the affordable test cannot resolve a margin the business accepts, keep the current page.

### Rulings

| Ref | Challenge | Ruling |
| --- | --- | --- |
| A-01 | 35/65-day revenue keeps billing-timing bias | Accepted; added F-03a |
| A-02, A-03 | Timing bias depends on unknown mix; drop rule mixed metrics | Accepted |
| A-04 | A/A test cannot clear a treatment-path fault | Accepted |
| A-05, B-01 | Annual renewal must be modelled | Narrowed: not needed for a 360-day horizon |
| A-06, A-07 | Sequential and Bonferroni figures overstate precision | Accepted as caveats; F-02, F-07 stand |
| A-10 | Rollback risk need not hold the rerun (Curlytron) | Accepted; F-12 holds shipping only, through G6 |
| A-08 | Unrunnable test would mean "drop" | Accepted objection; it means do not ship |
| A-09 | Conversion sizing is about 101,000, not 104,000 | Accepted; conclusion unchanged |
| B-02, B-03 | Day-28 early ship; 35/65-day metric | Rejected |
| B-04 | 360-day value metric | Accepted as design, unexecuted |
| B-05 | First read day 63 or 93 | Day 63, last read day 93 |
| B-06 | Conversion sizing does not size revenue | Accepted; added F-14 |
| C-01 | Two reads need an error split (l-11, m-LOOKS) | Accepted; added F-15 |
| C-02 | Purchase window moves read dates (l-12) | Accepted as design input; added F-16 |
| C-03 | Plan switches not modelled (c-13) | Accepted as reporting item; added F-17 |
| C-04 | Open refund window (m-REFUND) | Accepted; no ship until closed, or predeclared reserve |
| C-05 | Two extreme scenarios replace a grid | Revised: only if arm ranges are independent |

**Principle check on the one change that adds state (the immutable arm field, G2).** First principles: analysis needs every order attributable to one arm; the field does this but does not fix visitor loss before orders. Single responsibility: assignment owns the arm, billing owns charges. No duplicate authority: the field is a deliberate copy of one assignment. It is accepted as a rerun requirement, with the existing mechanism unknown. The other remedies are measurement and process steps.

## 5. Finding dispositions and coverage

"Source-checked" means checked against `task.md` only. It does not verify any remedy.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Split mismatch | Inferred; Source-checked | High | Present; effect unknown | P0 | Accepted; Action planned |
| F-02 | - | 1A | Result-driven stop | Inferred; Source-checked | High | Present | P0 | Accepted; Action planned |
| F-03 | - | 1A | Metric cannot measure value | Inferred; Source-checked | High | Present | P0 | Accepted; Action planned |
| F-03a | F-03 | 1B | Short window favors annual | Inferred; Source-checked | High | Unknown (mix) | P0 | Accepted; Action planned |
| F-04 | - | 1A | Revenue per buyer fell | Inferred; Source-checked | Low-Medium | Unknown | P1 | Accepted; Action planned |
| F-05 | - | 1A | No revenue interval | Inferred; Source-checked | High | Present | P1 | Accepted; Action planned |
| F-06 | - | 1A | No decision rule stated | Assumed; Source-checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-07 | - | 1A | Multiple metrics and segments | Inferred; Source-checked | High | Present | P1 | Accepted; Action planned |
| F-08 | - | 1A | Downstream effects unmeasured | Observed gap; Source-checked | High | Harm unknown | P1 | Accepted; Action planned |
| F-09 | - | 1A | Two prices per person | Assumed; Unreviewed | Low | Unknown | P1 | Pending; Action planned |
| F-10 | - | 1A | Bundled changes | Observed; Source-checked | High | Present | P2 | Accepted; Deferred |
| F-11 | - | 1A | Short window coverage | Inferred; Source-checked | Medium | Unknown | P2 | Accepted; Deferred |
| F-12 | - | 1A | Rollback not clean | Inferred; Source-checked | Medium | Unknown | P1 | Accepted; Action planned |
| F-13 | - | 1B | Prior exposure carries over | Assumed; Unreviewed | Low | Unknown | P1 | Pending; Action planned |
| F-14 | F-03 | 2 | Revenue test unsized | Inferred; Source-checked | High | Present at tight margins | P0 | Accepted; Action planned |
| F-15 | F-02 | 3 | Two reads unadjusted | Inferred; Requirements-Reviewed | High | Present in design | P0 | Accepted; Action planned |
| F-16 | F-03 | 3 | Late purchases shift reads | Assumed; Unreviewed | Low | Unknown | P1 | Pending; Action planned |
| F-17 | F-03 | 3 | Plan switches unmodelled | Assumed; Unreviewed | Low | Unknown | P2 | Pending; Action planned |
| F-18 | F-03 | 3 | Refunds open at read | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Accepted; Action planned |

**History.** F-03 began as one finding with F-04 and F-05 in some 1A replies and was split at registration. F-14 was suggested at P1 by Larrynator (l-10) and P0 by Curlytron and Moebot (c-12, m-POWER); registered at P0. F-06 gained the alias l-4. Worker aliases are in `out/registry-1A.md`, `out/adjudications-1B.md` and `out/adjudications-2.md`; phase 3 aliases are l-11/m-LOOKS (F-15), l-12 (F-16), c-13 (F-17) and m-REFUND (F-18).

**Coverage.** Inspected: the eight readout bullets and the question. Not inspected: data, assignment or billing systems, the page, prices in currency, plan mix, retention history, any other experiment. Checks executed: arithmetic on reported figures. Checks skipped: all gates.

## 6. Unresolved items and blind spots

- **Unknown and decisive:** the cause of the split, the margin, plan mix by arm, actual prices, monthly retention history, revenue variance and the refund window.
- **Not covered by any test:** one person seeing two prices on different devices; value after day 359.
- **Weakest part of this review:** phase 3 items and gates G1 to G6 had no critique from the other personas. The daily split checks in G1 repeat a test many times, so their alarm threshold should be confirmed for that use.
- **Shared-model limitation:** the personas may share blind spots.
