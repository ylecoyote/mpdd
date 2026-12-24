# Pricing page experiment: MPDD review

## 1. Executive verdict and scope

**Recommendation: RERUN. Keep the current page for all visitors. Do not ship now, do not simply extend, and do not drop yet.**

Why:

1. **The arms do not match the design.** 61,200 and 59,300 against an intended 50/50 gives chi-square about 30 (p about 4 in 100 million). Something in allocation or recording is off, and the cause is unknown. Until it is found, no metric from this run can carry a release.
2. **The readout cannot say whether the change makes money.** It counts only first purchases over nine days. Annual bills once, monthly every 30 days, so no monthly renewal had happened, and refunds were not measured.
3. **The significance claim is weak on its own terms.** The test stopped on day 9 of 28 because it "reached significance", with 12 metrics and 6 segments in view and no stated primary metric.

To the two leads:

- **Growth:** the reported p = 0.03 does reproduce from the counts, but it does not survive points 1 and 3. In one illustrative scenario (treatment lost 1,900 non-buyers before recording) the lift falls from +7.1% to +3.8%, p about 0.24. Mobile +9% is one of six segments, a hypothesis only.
- **Finance:** -1.7% revenue per visitor is not evidence of harm either. It has no interval. Assuming equal order values, the 95% range is about -8% to +5%, and the real one is probably wider. "Drop" would also discard the annual-first layout, which was never tested separately.

**Tradeoff of rerunning:** at least nine weeks before a value answer (28 days of enrolment, plus the purchase window, plus 35 days of follow-up), forgoing any real gain meanwhile. It may take longer, and it may turn out that the question cannot be answered at an acceptable margin.

**What would change the recommendation**

| Toward | Condition |
| --- | --- |
| Ship | A clean rerun passes every gate in section 3 |
| Extend instead of rerun | Gap proves to be design allocation or arm-neutral reporting, repairable from complete raw data |
| Drop | Clean run shows value below the margin, or breaches a guardrail |
| Drop the price rise only | Owners will not accept it regardless, or break-even retention is implausible |

An extension would still need a disclosed, conservative correction for the day-9 look, and would count only as supporting evidence. A boundary chosen after seeing day 9 is not predeclared.

**Scope.** Mode A, isolated workers, relayed by the main session. Roster: Larrynator, Curlytron, Moebot; none missing. Shempomatic not used (a decision on a fixed readout). Model-family mix: not reported to the orchestrator; assume one shared family, so agreement is not independent corroboration. Artifact: `task.md` as supplied (SHA-256 recorded in the trace). Strategy Mode, release stage, focused breadth. No raw data, dashboards or code were available. Nothing was tested against the experiment system; every gate and remedy below is **Proposed** and unverified.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Split mismatch, cause unknown | Trace cause; fix before rerun | Observed; Source-Checked; fix Proposed | High; all three |
| F-05 / P0 / 1A | Short-window first purchase cannot value the change | Use the 360-day value rule | Observed definitions; Source-Checked; Proposed | High; all three on problem |
| F-02, F-03 / P1 / 1A | Early stop and many looks | Predeclare metric, size, single read | Observed; Source-Checked; Proposed | High / Medium; all three |
| F-13 / P1 / 1B | Value question may be underpowered | Size from billing history before launch | Inferred; Proposed | Medium; all three, conditionally |
| F-15, F-14 / P1 / 2 | Later churn unseen; "12 months" ambiguous | Stressed case; fixed window | Inferred; Proposed | Medium / High |
| F-08 / P1 / 1A | No refund or support guardrail | Owners set limits before launch | Observed gap; Proposed | Medium; all three |

**In order:**

1. **Keep the current page.** Do not act on the mobile segment.
2. **Trace the mismatch** (experiment owner; two working days, an assumed limit). Split assigned and recorded counts by arm, day, device and browser, and check the configured allocation. Candidates, none established: page fault or slow load, redirect or logging loss, bot filtering, an allocation that was never really 50/50. If no record of assignment before page render exists, stop searching old logs, add one, and run the current page in both arms. That tests the harness only, not the new page.
3. **Decide what happens to people already charged the new price** (named owner). Switching the page back does not undo charges, refunds or complaints.
4. **Price the question before funding it** (analytics owner). Pull current-price billing history for monthly survival and order-value spread, then compute sample and duration for the owners' margin.
5. **Write one analysis plan** (one named owner; finance and growth set the margin), then rerun.
6. **Optional, advisory only:** for the day 1-9 buyers, count first-purchase plan mix by arm and follow first rebills and refunds once due. These groups are selected after treatment and share the mismatch, so they can warn but never justify shipping.

**Two arms by default.** A third arm (annual-first at the old price) is worth it only if a named owner says a partial ship is a real option; it costs power. With two arms, a failed result rejects the bundle, not the layout.

## 3. Decision gates and first strike

**First strike:** action 2. It is cheap, needs no new traffic, and decides whether the rerun can start and whether the new page itself has a fault.

All gates are Proposed and unexecuted, and all block release. The phase 3 contributions were not critiqued by peers, and the orchestrator's merge below had no persona review.

| Gate (findings) | Method | Accept when | If it fails | Decision value |
| --- | --- | --- | --- | --- |
| R1 cause (F-01, F-01a) | Compare assignment, exposure, order logs; check allocation | Cause identified and fixed | Rerun does not start | Trustworthy counts |
| R2 path (F-01a, F-10) | Matrix P | 16 of 16 cells pass | Fix, rerun all cells | Catches faults before traffic |
| R3 split in flight (F-01, F-18) | Daily chi-square on cumulative assigned counts | p >= 0.001 daily and at end | Pause, diagnose; unexplained discards run | Early detection |
| G1 plan (F-02 to F-04, F-11, F-12, F-14, F-16, F-17) | Signed written plan | All plan items below fixed | Do not launch | Valid inference |
| G2 size (F-13) | Historical variance and survival | Chosen margin reaches 80% power in accepted duration | Change margin, duration or scope | Avoids unanswerable run |
| G3 value (F-05, F-06, F-07, F-15) | Value rule below; plan mix by arm | Pass in base and stressed cases | Do not ship | The ship decision |
| R4 price (F-05) | Daily charged plan and amount versus assigned arm | Zero mismatches | Pause, correct charges | Protects buyers, data |
| R5 guardrails (F-08) | Weekly conversion, refunds, support per assigned visitor | Conversion z > -3; owner limits met | Stop enrolment; no ship | Limits harm |
| R6 reversal (F-05) | Matrix V and written buyer policy | 6 of 6 pass, policy signed | No rollout | Safe exit |
| G4 two prices (F-10) | Owner decision on cross-device exposure | Accepted or prevented, in writing | Do not launch | Named ownership |

Thresholds are Assumed / Provisional.

**R1.** "Not reproducible" is not a pass. An unexplained cause needs a named owner's written decision to proceed on new instrumentation.

**Assignment rule.** Record assignment once per visitor, server-side, before the page renders, and analyze every assigned visitor. A slow or broken page then lowers its arm's result instead of shrinking its denominator. One component owns this record, and both the analysis and the split check read it.

**Matrix P (16 cells):** arm {C control, T treatment} x device {D desktop, M mobile} x scenario {S1, S2, S3, S4}, IDs C-D-S1 to T-M-S4. 30 synthetic trials per cell, excluded from results; a cell passes only if all 30 meet the outcome, in both arms and on both devices.

| Scenario | Expected outcome |
| --- | --- |
| S1 first visit, full load | One assignment record, arm's page and price, one exposure event |
| S2 return visit, same browser | Same arm and price, still one visitor |
| S3 leave before load completes | Assignment record retained in that arm |
| S4 purchase, 15 monthly and 15 annual | One order, assigned arm, correct plan and amount |

**Matrix V (6 cells):** switch back in a test billing environment; 30 trials per cell, all must pass.

| Cell | Case | Expected outcome |
| --- | --- | --- |
| V1 | New visitor | Old page and price |
| V2 | Saw new price, did not buy | Old price |
| V3 | Checkout open during switch | Charged displayed price, or asked to reconfirm |
| V4 | Monthly buyer at new price | Next rebill follows written policy |
| V5 | Annual buyer at new price | No extra charge; recorded price follows policy |
| V6 | Subscriber from before rollout | Rebill amount unchanged |

**G1 plan items:** primary metric (the value rule; conversion is secondary and cannot trigger an early ship); margin m; gain-required or no-material-loss; purchase window W; retention stress factor; clock start; segment list; handling of day 1-9 visitors who return (same rule in both arms); enrolment size in whole weeks, at least 28 days; one value read; harm stops only, never a success stop.

**Value rule (G3):**

```
day 0      = visitor's first exposure; window [0, 360)
W          = purchase window from day 0, fixed before launch (open)
t_p        = first purchase day; purchases at t_p >= W count as 0 in both arms
monthly k  = charge due at t_p + 30k, counted only if t_p + 30k < 360
annual     = the one charge at t_p; renewal excluded
k = 0, 1   = observed cash (k = 1 collected by t_p + 35)
k >= 2     = 0 if k = 1 unpaid; else price x H_k/H_1 x lambda
H_k        = sourced historical share still paying at charge k, current price
lambda     = 1 for control; treatment: 1 (base) and lambda_s < 1 (stressed)
V_i        = cash above, net of observed refunds and expected later refunds
V_arm      = sum(V_i) / assigned visitors in the arm (non-buyers are 0)
D          = V_treatment / V_control - 1
PASS       = lower 95% bound of D > -m in base AND stressed
             (if owners require a gain, replace -m with 0)
lambda*    = treatment lambda at which PASS just fails (always report)
interval   = two-sided, resampling whole visitors; show historical-curve
             uncertainty separately
read       = once, after last enrolment + W + 35 days
```

Checks on the rule: monthly buyer on day 0 retained throughout gives 12 charges (days 0 to 330); bought on day 31, 11 charges; annual, one charge; unpaid first rebill, no modelled later charges; identical arms, D = 0.

Missing inputs never count as a pass. Without historical survival, report the break-even value and hold, unless a named decision-maker accepts a sourced assumption. Without order-value variance, sizing is unverified and the run should not launch.

**My recommendation on the pass rule:** also require D >= 0 at the point estimate (Curlytron's proposal), so an observed loss cannot ship inside the margin. Tradeoff: a truly neutral page then passes only about half the time. This is the owners' decision.

**Sizing (G2).** For conversion alone, a 7% lift needs about 103,500 visitors per arm (about 15.5 days at 13,389 a day). Value is harder. Per arm: n = 2 x (2.8/m)^2 x (0.969 + CV^2) / 0.031, where CV is the spread of value among buyers (80% power, two-sided 0.05, true difference zero).

| Margin m | n per arm, CV = 0 | Days | n per arm, CV = 1 | Days |
| --- | --- | --- | --- | --- |
| 5% | 196,000 | 29 | 398,000 | 60 |
| 4% | 306,000 | 46 | 622,000 | 93 |
| 3% | 545,000 | 81 | 1,107,000 | 165 |

These assume 3.10% conversion, unique visitors at the observed rate, and first-purchase-style value; the 360-day measure may need more. Do not let achievable power choose the margin.

**Later hardening (non-blocking):** an old-price holdback to check retention after release; a 24-month sensitivity showing break-even annual renewal; a separate layout-only test.

## 4. Evidence, mechanisms and adjudications

All anchors are lines of `task.md`, re-read by the orchestrator. Figures were recomputed by machine.

| Quantity | Value | Basis |
| --- | --- | --- |
| Treatment share | 49.2%; chi-square 29.96; p 4.4e-8 | Observed counts |
| Conversion difference | z 2.17, p 0.030; 95% interval +0.02 to +0.42 points | Fixed-horizon formula, not valid under early stop |
| Loss scenario | 3.22%, +3.8%, p 0.24; revenue $3.92, -4.8% | Assumed |
| First-purchase revenue per converter | $132.90 vs $121.99, -8.2% | Inferred |

- **F-01 / F-01a.** The mismatch is observed; the bias it causes is inferred and its direction unknown. A faulty pricing page would ship to everyone; a harness fault would only corrupt the test.
- **F-06.** Revenue per converter fell although annual-first and a higher monthly price should push the first charge up. Possible causes: a move to monthly, a price or discount change, noise, or revenue logging. Lost non-buyers do not explain it, because the visitor count cancels.
- **F-05 / F-05a.** At nine days an annual buyer shows a full year's charge and a monthly buyer one month. This favours treatment only if it moved buyers to annual, which is unconfirmed. Counted as one blocker.
- **F-02 / F-03.** The number of interim looks is not given, so the error inflation cannot be sized. The multiplicity concern applies if conversion was not predeclared as primary.

**Adjudications** (Accepted = challenge upheld, Revised = in part).

| Ref | Challenge | Ruling |
| --- | --- | --- |
| A1 | Three arms should not be default | Accepted; optional with a named owner |
| A2 | "Tight margin is untestable" overstated | Accepted; it is underpowered, not impossible |
| A3 | Early buyers are a selected group | Accepted; early warning only |
| A4 | Disclosing day 9 does not fix error rates | Accepted; salvaged data is supporting only |
| A5 | Page fault ships only if on the page | Accepted; F-01a narrowed; cause still required |
| A6 | Value gate needs precision and sourced break-even | Accepted |
| A7 | Cash by day H still favours annual | Accepted; led to the 360-day rule |
| A8 | Follow rebills 35 days, not 30 | Accepted, provisional |
| A9 | F-06 does not inherit non-buyer loss | Accepted; caveat narrowed |
| A10 | 26% multiplicity figure assumes unknown selection | Accepted; figure dropped |
| B1 | Break-even figures alone decide nothing | Accepted; pass/fail rule added |
| B2 | Do not assume equal treatment retention | Accepted; stressed case and break-even |
| B3 | "12 months" undefined | Accepted; window [0, 360) from exposure |
| B4 | Also require non-negative point estimate | Revised; owner decision, recommended above |
| B5 | Power must not choose the margin | Revised; sizing formula stated, values are floors |
| B6 | F-05 and F-05a double-count | Accepted; one blocker |
| C1 | Twelve charges assumes purchase on exposure day | Accepted; same clock in both arms |
| C2 | Discard at once, or diagnose first (split failure) | Orchestrator: pause and diagnose; unexplained discards |
| C3 | Stop log search, or require the cause | Orchestrator: time-box search; owner signs any unexplained gap |

**Principle check** for the two structural remedies, assessed before adoption. *Assignment record:* the denominator must precede treatment (First Principles); the assignment component owns it (SRP); analysis and split check read one record (DRY). *Value rule:* the two billing cycles need one same-window comparison; one owner holds the plan; one written definition serves both leads. Keeping the current page adds no debt.

## 5. Finding dispositions and coverage

"Planned" means recommended, not applied. Basis: O observed, I inferred, A assumed. All are Source-Checked against `task.md`, which does not verify any remedy.

| ID | Parent | Round | Mechanism | Basis | Confidence | Reachability | Priority | Adjudication; disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Arms inconsistent with 50/50 | O | High | Occurred; cause unknown | P0 | Accepted; planned |
| F-01a | F-01 | 1A | Non-random loss or wrong allocation biases metrics | A/I | Low per cause | Unknown | P1 | Revised; planned |
| F-02 | - | 1A | Stopped early on significance | O/I | High | Looks unknown | P1 | Accepted; planned |
| F-03 | - | 1A | Many metrics, no stated primary | O/I | Medium | Unknown | P1 | Accepted; planned |
| F-04 | - | 1A | Mobile segment picked after looking | O/I | Medium | Unknown | P2 | Accepted; planned |
| F-05 | - | 1A | Value unmeasurable; charges not reversible | O/I | High | Long-run sign unknown | P0 | Revised; planned |
| F-05a | F-05 | 1B | Short window tilts toward annual billing | I | High | Depends on plan mix | P0 | Revised; planned, with F-05 |
| F-06 | - | 1A | Revenue per converter fell 8% | I | Medium | Cause unknown | P1 | Revised; unresolved |
| F-07 | - | 1A | No revenue interval or power | O/I | High | Not applicable | P1 | Accepted; planned |
| F-08 | - | 1A | Refunds, support unmeasured | O/A | Medium | Unknown | P1 | Accepted; planned |
| F-09 | - | 1A | Layout and price bundled | O | High | Not applicable | P2 | Accepted; deferred |
| F-10 | - | 1A | One person may see two prices | A | Low | Unknown | P2 | Accepted; planned |
| F-11 | - | 1A | Short window, weekday and novelty effects | A | Low | Unknown | P2 | Accepted; planned |
| F-12 | - | 1B | Day 1-9 visitors contaminate the rerun | A | Low | Unknown | P2 | Accepted; planned |
| F-13 | - | 1B | Value question may be underpowered | I/A | Medium | Depends on margin | P1 | Revised; planned |
| F-14 | - | 2 | Undefined "12 months" can flip verdict | I | High | Avoidable by definition | P1 | Accepted; planned |
| F-15 | - | 2 | One rebill cannot show later churn | I | Medium | Unknown | P1 | Accepted; unresolved |
| F-16 | - | 2 | Margin permits shipping a true loss | I | High | By design | P2 | Accepted; unresolved, owner choice |
| F-17 | - | 3 | No fixed purchase window leaves rebills unobserved | I | Medium | Avoidable by definition | P2 | Pending; planned |
| F-18 | - | 3 | Passing split check does not prove unbiased | I | High | Possible | P2 | Pending; unresolved residual |

Worker aliases, by ID: F-01/01a L-1, CU-1, M-1; F-02 to F-04 L-2, L-4, CU-4, CU-5, M-3, M-4; F-05 to F-08 L-3, L-5, CU-2, CU-6, M-2, M-5, M-6; F-09 to F-11 L-6, L-7, CU-3, CU-7, M-7 to M-9; F-05a M-10; F-12 L-8; F-13 K-1; F-14 K-2, M-11; F-15 L-9; F-16 L-10; F-17 L-11; F-18 M-12.

**Coverage.** Inspected: every line of the readout, for assignment integrity, stopping, multiplicity, metric validity, bundling, unmeasured outcomes, power and reversibility. Not inspected: raw data, assignment or billing systems, prices, historical retention, legal or consumer-protection aspects of price testing, competitor or demand context.

## 6. Unresolved disagreements and remaining blind spots

- **No open disagreement on the verdict.** All three personas recommended rerun. The pass-rule strictness (B4) is left to the owners.
- **F-18:** at about 375,000 visitors the split check tolerates a gap near 2,000, which could inflate one arm's conversion by about 1%. State this beside the margin.
- **Orchestrator observation, not persona-reviewed:** checking the split daily raises the chance of a false alarm above 0.001 per run.
- **Outside the value rule:** annual renewal and anything after day 360; purchases after W; plan switching later; novelty effects.
- **Unknown from the readout:** prices, annual share, plan mix, refund rate, order-value spread, historical retention, margin, and what visitors are being served now.
- **Shared-model limitation:** the three reviewers probably share a model family and may share blind spots.
