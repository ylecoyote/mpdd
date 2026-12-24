# Pricing page test: decision review

# Part 1: Decision brief

## Recommendation

**Rerun the test. Do not ship the new page to all visitors on this readout, and do not drop it yet.** Start the rerun only after the visitor-count fault is explained and fixed and the decision rule is written down. Extending the current test is not enough.

This is a judgement that the readout cannot support a decision either way. It does not show whether the new page is better or worse.

## Why

1. **The two groups are not the intended 50/50 split.** 61,200 visitors were recorded on the current page and 59,300 on the new one. A gap that large is very unlikely to be chance (about 4 in 100 million, assuming independent 50/50 assignment). Something differs between the groups in who was assigned, shown the page or recorded. The cause and the direction of any bias are unknown. As an illustration only: if the new page had lost 1,900 visitors who would not have bought, the conversion lift would fall from +7.1% to about +3.8% and would no longer be statistically significant. The opposite kind of loss would raise it.
2. **The test was stopped early because it looked significant.** It ran 9 of 28 planned days. Stopping that way makes a false win more likely and tends to overstate its size, so p = 0.03 cannot be taken at face value. The team also looked at 12 metrics and 6 segments. The mobile +9% is one pick from several, with no range around it. Treat it as an idea to test, not as evidence.
3. **The revenue figure cannot settle the argument.** It counts only the first purchase, so it sets a full annual bill against one 30-day bill. No monthly renewal, the main place an 8% price rise could hurt, can appear in 9 days, and the planned 28 days would not have shown one either.
4. **The finance case is not proven.** Revenue per visitor fell from $4.12 to $4.05 (-1.7%), with no range given. "Not significant" shows neither harm nor safety.
5. **One number needs explaining.** First-purchase revenue per buyer works out to about $133 on the current page and $122 on the new one (-8%), although the monthly price is higher and the annual plan is shown first. It could be buyers choosing cheaper plans, a billing or measurement difference, or noise. This is calculated from the summary and assumes one first purchase per buyer. Losing non-buying visitors cannot by itself explain it.

## What to do

All of these are proposals. None has been carried out. Steps 1 to 5 must be done before the rerun starts.

1. **Do this first: find out why the groups are uneven.** Compare visitors assigned with visitors recorded, for each page, by device, browser and day. Meanwhile, do not roll the new page out.
2. **Explain the revenue-per-buyer gap.** Break the 9 days of billing down by page and plan: buyers, purchases per buyer, price billed, discounts and how revenue is defined. Fix any fault found.
3. **Finance and growth agree a written plan and name one decision owner.**
   - Main measure: money per assigned visitor, after refunds, over a stated horizon (360 days is a placeholder). It combines cash actually collected with a projection of later monthly bills, using a stated range for how many subscribers stay.
   - Each buyer is observed for the same period from assignment. That period must cover the usual delay before buying, plus 30 days, plus time for failed payments to be retried. A flat 35 days would show a renewal only for people who bought within about 5 days.
   - How much revenue loss is acceptable, or how much gain is required.
   - Limits for refunds and support contacts.
   - What happens if the result is unclear. The suggestion is to keep the current page.
   - Mobile and other segments are exploratory only.
   - Check that the planned traffic is enough for the revenue measure, using past buyer-level data.
4. **Record each visitor's group on the server before the page loads, and carry it into billing** so that renewals and refunds stay tied to it. Prove this with test purchases, renewals, refunds and support contacts on both pages, including failed page loads and blocked analytics. Testing two copies of the current page against each other is not enough, because it cannot reveal a fault caused by the new page. Whether your systems can do this is unknown.
5. **Confirm you can run two prices at once.** Name an owner. Show that new visitors can be returned to the old price while enrolled buyers keep the price they accepted. Write down whether existing subscribers are affected.
6. **Run for at least 28 days in whole weeks, then wait until every buyer's observation period ends, and read the result once.** At the current traffic, 28 days gives about 187,000 visitors per group, roughly a 77% chance of detecting a 5% relative lift in conversion. The chance of settling the revenue question is unknown. The decision will come more than eight weeks after launch. During the run, watch only whether counting and billing are working, not which page is winning.

**Then apply the rule agreed in step 3:**

- Ship if the whole plausible range for the revenue difference clears the agreed bar across all the retention assumptions, and refunds and support contacts are within limits.
- Drop if the whole range is worse than the acceptable loss under every retention assumption, or a limit is clearly breached.
- Otherwise keep the current page.
- If the counting checks fail, discard the run. Do not read the result or trim out the bad days or devices.

A higher conversion rate alone is not a reason to ship, and flat conversion alone is not a reason to drop.

## What would change this

- **The old data could be used to describe what happened** if server records written independently of the page showed that the gap is only a recording error and every assigned visitor could be rebuilt. No such record is described. Even then, the early stop would remain, so the old data could not justify shipping.
- **Ship or drop** would follow from a sound rerun under the rule above.
- **If the business will not run two prices for the observation period,** say so now. The choice then is to ship after a sound conversion and revenue reading, with a named owner explicitly accepting the unmeasured renewal risk, or to drop. Do not settle it by quietly shortening the period.
- Waiting has a cost: if the new page really is better, the gain is delayed. Shipping now could instead reveal renewal or refund harm a billing cycle or more later, when some buyers already hold the new prices.

## How far to trust it

The confidence that this readout cannot support shipping is high. This review used only the supplied summary. Figures were recalculated by hand, not run as code, and no logs, billing data, assignment code or daily results were seen. The causes of the uneven groups and the revenue-per-buyer gap are unknown. Three separately briefed reviewers all recommended a rerun, which is not independent proof. Four lower-priority items are left to the record: separating the layout effect from the price effect, watching the 9-day buyers' first renewal for early warning signs, keeping a small group on the old page after any rollout, and checking annual renewals at 12 months.

*Supporting detail is in the review record below.*

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** Rerun. Neither ship, extend nor drop on this readout.
- **Mode:** A (isolated workers, relayed). **Active:** Larrynator, Curlytron, Moebot. **Not used:** Shempomatic (ship/no-ship review of one readout). No contribution missing, no retries.
- **Model-family mix:** not recorded; assume shared-family limitations are possible.
- **Artifact:** `task.md` as supplied (no version identifier). **Anchoring:** Strategy. **Breadth:** focused. **Stage:** adoption.
- **Phases:** 1A, 1B, adjudication, 3. 1C not applicable. No Material Friction, so no lock and no Iteration 2. Iteration 3 ran because F-01 and F-02 are unresolved P0 measurement flaws.
- **Evidence scope:** Source-Checked against `task.md` lines 7-16 for the decisive observed claims. Mechanisms and consequences remain Inferred or Assumed. All remedies and checks are Proposed; nothing executed.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Arms 61,200 vs 59,300 at intended 50/50 | Root-cause; server assignment before render | Observed; Source-Checked; G1 Proposed | High; no dissent recorded |
| F-01a / P0 / 1A | Differential loss or logging may create lift | Analyze all assigned visitors | Inferred; G1 Proposed | Low on mechanism; direction unknown |
| F-02 / P0 / 1A | Early stop on significance invalidates nominal p | Fresh fixed-horizon run | Observed stop, inferred inflation; G4 | High; no dissent recorded |
| F-03 / P1 / 1A | Multiplicity; mobile +9% selected | One primary metric; segments exploratory | Source-Checked counts; G4 | High; no dissent recorded |
| F-04 / P1 / 1A | First-purchase revenue cannot compare billing cycles | Per-visitor window plus retention-based projection | Observed gap; G2, G4, G5, G6 | Gap High, direction Low |
| F-05 / P1 / 1A | Revenue per buyer about 8% lower | Reconcile from billing by plan | Observed arithmetic; cause unknown; G3 | Low on cause |
| F-06 / P1 / 1A | Revenue interval absent | Size on revenue variance; predeclare rule | Observed; G4, G6 | High |
| F-07 / P1 / 1A | Refunds and support unmeasured | Track per arm with limits | Inferred; G2, G4, G6 | Low on effect |
| F-11 / P1 / 1A | Subscriber scope, rollback, grandfathering unstated | Write policy; drill rollback | Assumed gap; G5 | Medium |
| F-12 / P1 / 1B | No described renewal/refund linkage to arm | Stamp arm into billing metadata | Assumed gap; G2 | Medium |
| F-13 / P1 / 1B | No owner or inconclusive-result action | Name owner, margin, default | Inferred; G4 | Medium |
| F-15 / P1 / 3 | Window shorter than purchase lag plus 30 days | Derive window from maximum purchase lag | Inferred; arithmetic checked; G4 | High |
| F-08 / P2 / 1A | Layout and price bundled | Optional third arm | Observed; no gate needed | High |
| F-09 / P2 / 1A | Short window: weekday mix, novelty | At least 28 days, whole weeks | Inferred; G4 | Low-Medium |
| F-10 / P2 / 1A | One person may see two prices | Exclude identifiable prior exposure; report conflicts | Assumed; G4 | Low |
| F-14 / P2 / 1B | Day-9 buyers may show early churn | Directional follow-up only | Assumed; Later Hardening | Low |

## 3. Decision gates and first strike

**First strike:** tabulate assigned against recorded visitors by arm, device, browser and day, if assignment data exists apart from recorded events. A mobile-heavy gap would directly undermine the mobile segment; the absence of any independent assignment record would itself settle that re-analysis is not possible. Cheap relative to the rerun.

**Gate authorship:** G1-G6 come from Moebot's Iteration 3, merged by the orchestrator with Curlytron's assignment design and Larrynator's decision rule. The merged wording was not sent back to the personas. All gates block shipping; G1-G5 also block rerun launch. All are Proposed with no evidence yet.

### G1. Assignment survives the new page (F-01, F-01a)

- **Type:** empirical and reconciliation. **Decision:** rerun launch and validity.
- **Claim:** every exposed visitor is counted in the assigned arm.
- **Mechanism:** an edge or server component picks the arm and writes a durable row (visitor ID, arm, time, device, eligibility from pre-render fields only) before either page renders. If the write fails, serve the current page, create no record, and count the failure. Engineering owns the ledger and alarm.
- **Matrix (12 cells):** arm {C control, T treatment} x device {D desktop, M mobile} x condition {N normal, A page load aborted before render, B client analytics blocked}, labelled G1-{C|T}-{D|M}-{N|A|B}. 30 trials per cell, 360 total.
- **Expected, all 12 cells:** exactly one assignment record with the correct arm per trial. The N cells are the success controls.
- **Accept:** 30 of 30 in every cell. Live: split chi-square p >= 0.001 (Provisional) overall and within each device class, checked daily; identical bot filter in both arms using no post-render signal; recorded/assigned rate does not differ by arm beyond a tolerance τ (open). Render beacons are diagnostic, never an analysis filter.
- **Failure:** do not launch; if live, pause enrolment and void the run. Do not trim the affected device or day.
- **Unknown:** platform support.
- **Value:** tests the fault that makes every current comparison unusable.

### G2. Money and contacts join back to the arm (F-12, F-07, F-04)

- **Type:** reconciliation. **Decision:** rerun launch and validity.
- **Mechanism:** server-set, write-once billing metadata (visitor ID, arm) from the ledger; renewals and refunds inherit it. The ledger is the authority for arm; billing owns money.
- **Matrix (14 cells):** arm {C, T} x event {1 monthly purchase, 2 monthly renewal, 3 monthly refund, 4 monthly support contact, 5 annual purchase, 6 annual refund, 7 annual support contact}, labelled G2-{C|T}-{1..7}. 5 identities per cell, 70 expected events listed independently before execution. Use a billing test clock for renewals if one exists (unknown).
- **Expected:** each event joins to its originating arm, with correct plan and amount where money is involved.
- **Accept:** all 70 accounted for one by one. Live: every cohort charge and refund maps to an arm or has a written explanation, with 0 unexplained; renewal-linkage rate does not differ by arm beyond τ.
- **Failure:** net revenue is unusable; do not launch. Pause enrolment on any test-price charge without a stamp.
- **Value:** protects the primary measure.

### G3. Revenue-per-buyer gap explained (F-05)

- **Type:** artifact. **Method:** day-9 billing data by arm and plan: buyers, purchases per buyer, billed prices including annual, discounts, revenue definition.
- **Accept:** billing records reproduce about $132.90 (control) and $121.99 (treatment) per buyer, or the discrepancy is traced; any configuration or logging defect is fixed.
- **Failure:** do not launch. Explaining the gap does not validate the old comparison.
- **Value:** may expose a billing or instrumentation fault before it is repeated.

### G4. Written analysis plan and sizing (F-02, F-03, F-04, F-06, F-09, F-10, F-13, F-15)

- **Type:** requirement. **Authority:** the named decision owner, with finance for the value definition and growth.
- **Contents:** the value definition below; ρ range and source; maximum attributable purchase lag L and window W >= L + 30 days + billing-retry allowance; margin δ and ship bound m; interval level; split threshold and τ; refund and support limits per assigned visitor; at least 28 days of enrolment in whole weeks; fixed horizon with no arm-level outcome reads unless a sequential rule was declared first; segments exploratory only; exclusion of identifiable previously exposed visitors; inconclusive action.
- **Sizing:** revenue interval width estimated from buyer-level variance on current-page history.
- **Accept:** every field filled; planned enrolment gives the power finance requires at the chosen margin.
- **Failure:** do not launch. Cross-device double exposure remains a stated residual.
- **Open:** all numerical values above except the 28-day minimum.

Value definition (one written definition used for sizing, analysis and ruling):

```text
V_a = (1/N_a) * Σ_{i assigned to a} [ C_i(W) - R_i(W) + F_i(W,H) ]      Δ = V_T - V_C
  V_a      currency per assigned visitor over H days from assignment (non-buyers = 0)
  N_a      all server-side assigned, eligible visitors in arm a
  C_i, R_i cash collected; refunds and chargebacks, in [assignment, assignment + W)
  F_i      projected monthly bills after W and before H for subscribers still active:
           Σ_k p_a * ρ_a^(k - K_i), over the remaining bills k
           (p_a price; K_i bills already paid; ρ_a survival per bill)
  F_i = 0  for annual buyers and non-buyers
  H        360 days (Provisional)
```

ρ_a is a declared range per arm and must not presume the dearer price retains as well. Annual renewals, value after H, and annual refunds after W (assumed zero) are excluded.

### G5. Two-price capacity (F-04, F-11)

- **Type:** operational capacity. **Method:** named owner; test-mode drill that stops new-price enrolment, then bills an enrolled monthly buyer's renewal.
- **Accept:** new visitors see the current price; the enrolled buyer is billed the accepted price; existing-subscriber scope and grandfathering are written down; capacity is explicitly committed for the whole follow-up, including reconciliation.
- **Failure:** do not launch.
- **Status:** ownership proposed; operational feasibility unknown.

### G6. Ruling after all windows and the refund lag close (F-02, F-04, F-06, F-07, F-13)

One analysis. First matching row wins.

| Cell | Condition | Ruling |
| --- | --- | --- |
| G6-1 | G1 or G2 live checks fail | Invalid: read no outcomes; fix; rerun |
| G6-2 | Upper bound of Δ < -δ for all ρ, or any guardrail-harm lower bound > limit | Drop |
| G6-3 | Lower bound of Δ > m for all ρ, and every guardrail-harm upper bound <= limit | Ship |
| G6-4 | Anything else | Keep current page; no extension; owner records why |

δ >= 0 is the acceptable loss. m >= -δ is the ship bound: m = -δ is non-inferiority; m >= 0 requires proof of gain.

### Later hardening (non-blocking)

Holdback after ship to watch renewals; annual renewals checked at 12 months against the G4 assumption; day-9 buyers' first renewal (F-14); optional annual-first, current-price third arm, only if layout alone would be shipped (F-08).

## 4. Evidence, mechanisms and adjudications

**Decisive calculations (by hand; inputs Observed in `task.md`).**

- Split: total 120,500, expected 60,250 per arm, chi-square about 30 (1 df), p about 4e-8.
- Sensitivity (Assumed scenario): 1,969 / 61,200 = 3.22%, lift about +3.8%, p about 0.23-0.25.
- Nominal conversion test reproduces z about 2.17, p about 0.030; unadjusted relative-lift interval about +0.7% to +13.5%.
- Bonferroni over 12 metrics is 0.0042; 0.03 does not meet it unless conversion was predeclared primary (not stated).
- Revenue per buyer: 4.12 / 0.0310 = about 132.9; 4.05 / 0.0332 = about 122.0.
- Sizing: about 13,400 visitors per day; 28 days gives about 187,000 per arm, about 77% power for a 5% relative conversion lift (two-sided 0.05, 3.1% baseline). The 101,000-per-arm figure for detecting +7.1% was rejected as a plan basis.

**Adjudications** (the orchestrator re-read `task.md:7-16` and recomputed figures). No persona recorded dissent from A-1 to A-11.

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| A-1 (F-01) | An A/A cannot reproduce loss caused by the new page | Accepted: replaced by pre-render assignment and real-page monitoring |
| A-2 (F-05) | Losing only non-buyers cannot produce the -8% | Accepted: separate check (G3) |
| A-3 (F-04) | A fixed cash window still favours annual up-front billing | Accepted: retention and renewal assumption required |
| A-4 (F-06, F-13) | Revenue needs its own sizing and inconclusive action | Accepted |
| A-5 (F-01) | Rebuilding needs an assignment record independent of render | Accepted |
| A-6 (F-04) | Calendar cutoff gives unequal follow-up | Accepted: per-visitor window |
| A-7 (F-02) | A later sequential method cannot rescue day-9 data | Accepted: no extend route |
| A-8 (F-06) | Flat conversion alone is not a drop reason | Accepted |
| A-9 (F-08) | A third arm could separate the changes | Accepted as optional: about 125,000 per arm, about 60% power against 77% |
| A-10 (F-02) | 101,000 per arm is sized on the suspect lift | Accepted: at least 28 days |
| A-11 (F-04, F-11) | Follow-up needs two billed prices and an owner | Accepted: capacity gate |

**Principle assessment for the two material design proposals.**

- *Single value metric (A-3).* First Principles: the requirement is net value per assigned visitor. SRP: finance owns the definition. DRY: one written definition for sizing, analysis and ruling. Ruling: keep one metric, with explicit retention and renewal assumptions.
- *Assignment ledger stamped into billing.* First Principles: it prevents renewals and refunds losing their arm instead of repairing joins afterwards. SRP: ledger owns arm, billing owns money, finance owns W and the formula. DRY: the billing copy of arm is deliberate, write-once and non-authoritative; no new metrics pipeline. It adds pre-render state and an alarm to operate, justified by the current unexplained mismatch. Ruling: adopt as Proposed, subject to G1, G2 and G5.

**Changes during review.** Recommendation unchanged (all three: Rerun) from 1A. Revised along the way: A/A check replaced; cash window supplemented with projected bills; calendar follow-up replaced by a per-visitor window; the 35-day example replaced by the lag-based rule (F-15); power corrected from about 80% to about 77%.

**Positions on the two requests.** Ship now (growth) rests on a comparison affected by F-01 and F-02. Drop (finance) rests on a revenue difference with no interval, subject to the same faults.

## 5. Finding dispositions and coverage

Basis, support, confidence and priority are in section 2 and below. Reachability is Unknown for F-01a, F-04, F-05, F-07, F-09 to F-12, F-14 and F-15, and Not applicable for F-01, F-02, F-03, F-06, F-08 and F-13.

| ID | Parent | Basis / support | Adjudication | Disposition | History and aliases |
| --- | --- | --- | --- | --- | --- |
| F-01 | - | Observed / Source-Checked | Accepted | Action planned (G1) | l1, m1, c1; remedy changed by A-1, A-5 |
| F-01a | F-01 | Inferred / Source-Checked | Accepted as hypothesis | Action planned (G1) | Kept separate from observed mismatch |
| F-02 | - | Observed stop, inferred inflation / Source-Checked | Accepted | Action planned (G4, G6) | l2, m2, c3; A-7, A-10 |
| F-03 | - | Observed, inferred / Source-Checked | Revised | Action planned (G4) | l2, m4, c3; headline multiplicity added |
| F-04 | - | Observed, inferred / Source-Checked | Revised | Action planned (G2, G4-G6) | l3, m3, c2; suggested P0/P1, held P1 with gates; A-3, A-6, A-11 |
| F-05 | - | Observed arithmetic, inferred cause / Source-Checked | Revised | Action planned (G3) | l4, m3, c4; narrowed by A-2 |
| F-06 | - | Observed / Source-Checked | Accepted | Action planned (G4, G6) | m6, l3, c2; A-4, A-8 |
| F-07 | - | Inferred / Source-Checked | Accepted | Action planned (G2, G4, G6) | c6, l3 |
| F-08 | - | Observed / Source-Checked | Revised | Deferred (optional third arm) | l5, m5, c5; qualifier: package can be decided without attribution |
| F-09 | - | Inferred / Source-Checked | Accepted | Action planned (G4) | c7, m2 |
| F-10 | - | Assumed / Source-Checked | Revised | Action planned (G4) | m7; added possible re-enrolment of exposed visitors |
| F-11 | - | Assumed gap / Source-Checked | Revised | Action planned (G5) | m8; added late renewal harm and two price cohorts on rollback |
| F-12 | - | Assumed gap / Source-Checked | Accepted | Action planned (G2) | n1 (Larrynator, 1B) |
| F-13 | - | Inferred / Source-Checked | Accepted | Action planned (G4) | m9 |
| F-14 | - | Assumed / Unreviewed | Pending | Deferred (Later Hardening) | m10 |
| F-15 | - | Inferred / Source-Checked | Accepted | Action planned (G4) | n2 (Larrynator, 3); arithmetic checked |

"Source-Checked" here means the summary lines behind the finding were read; it does not confirm inferred mechanisms.

**Coverage.** Inspected: `task.md` in full. Calculated: split ratio, conversion test and interval, revenue per buyer, sensitivity, power. Not available or not examined: raw data, assignment and billing code, daily series, revenue variance, segments other than mobile, pricing strategy design. No checks executed. No instruction-redirect attempt was found in the artifact. This is a focused review, not an exhaustive one.

## 6. Unresolved disagreements and remaining blind spots

- **Rule wording.** Moebot's gate table dropped on any guardrail breach and used a single margin. The merged G6 uses Larrynator's three-way rule (drop only on a clear breach, ship only on clear compliance, otherwise keep). Moebot was not asked about the changed wording.
- **Business choices open:** W, L, H, ρ range, δ, m, τ, split threshold, interval level, guardrail limits, decision owner.
- **Facts not in the summary:** cause of the split, assignment and identity method, predeclared primary metric, number of interim looks, whether the annual price changed, treatment of existing subscribers, platform and billing capability, what visitors are being served now.
- **Model limits:** the projection in V_a depends on retention assumptions that one window with about one renewal can only weakly inform. Agreement among reviewers is not verification, and model-family diversity is unrecorded.
