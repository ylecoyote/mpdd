# Pricing page experiment: MPDD review

## 1. Executive verdict and scope

**Rerun. Do not ship the new page to all visitors now, and do not drop it.** All three personas reached this independently in 1A and held it after critique.

- **Not ship:** the arms are badly unbalanced (61,200 vs 59,300 at an intended 50/50), the test stopped on day 9 of 28 when it looked significant, and the money measure cannot compare annual with monthly buyers.
- **Not drop:** the -1.7% revenue figure is reported as not significant and has no interval. It shows neither harm nor safety.
- **Not extend:** more days add data through the same unexplained imbalance, and the stopping rule has already been used.
- **The cost of rerunning:** at least 28 days of enrolment plus a follow-up window of more than 30 days, then refund lag. That is roughly two months or more, two billed prices to support, and a delay to any real gain.

**To the two leads:** the growth lead's case rests on a result that cannot yet be trusted. The finance lead is right to block shipping, but the data do not show the page loses money.

### What would change the recommendation

| Change to | Condition |
| --- | --- |
| Ship | Clean rerun; net-revenue lower bound clears the agreed margin; guardrails within limits |
| Drop | Clean rerun shows net revenue below the margin, or a guardrail clearly breached |
| Keep current page | Clean rerun is inconclusive (suggested default; owner must agree beforehand) |
| Forced choice, no rerun | Business refuses two billed prices for the follow-up window (see below) |

If the business will not run two billed prices long enough to see renewals, say so now. The choice is then to drop, or to ship after a clean conversion and revenue read with a named owner explicitly accepting the renewal risk. Do not quietly shorten the window. Impatience is a reason not to ship yet; it is not evidence of harm. Flat conversion alone is not a reason to drop, because a higher price can earn more per visitor.

**No result of re-analysing the existing 9 days would justify shipping.** Even if logs showed the imbalance is a pure counting fault, the early stop and the missing renewals would remain.

### Scope

- **Mode:** MPDD Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. No Shempomatic. Phases run: 1A, 1B, adjudication, 3, synthesis. 1C not applicable. Iteration 2 skipped (No Material Friction). No retries, no missing contributions.
- **Independence limits:** model families were not disclosed to the orchestrator; assume they are shared, so agreement is not independent corroboration. Read limits were instructions to the workers; the orchestrator did not verify enforcement.
- **Artifact:** task.md as supplied. Strategy anchoring. Focused review at adoption stage.
- **Evidence achieved:** the figures in the summary were re-read and the arithmetic recomputed. No raw data, assignment code or billing records were seen. Every remedy and gate below is **Proposed** and unexecuted.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Split is 61,200 vs 59,300; chance implausible | Stamp assignment before render; monitor split (G1) | Observed; Source-Checked | High; all raised it |
| F-01a / P0 / 1A | Differential loss could explain part of the lift | Find cause by device, browser, day | Inferred; cause, direction unknown | Low mechanism |
| F-02 / P0 / 1A | Stopped early on significance | Fixed horizon, no outcome peeking (G4) | Observed stop; inflation inferred | High; all raised it |
| F-03 / P1 / 1A | Many comparisons; mobile and headline weakened | One primary metric; segments exploratory (G4) | Observed counts; Source-Checked | High |
| F-04 / P1 / 1A | Annual vs monthly not comparable; no renewals seen | Value metric with stated retention assumption (G4) | Observed/Inferred; direction unknown | High gap, low direction |
| F-05 / P1 / 1A | Revenue per buyer fell about 8% | Reconcile billing by plan (G3) | Arithmetic observed; cause unknown | Low cause |
| F-06 / P1 / 1A | No interval, so no harm or safety shown | Size on revenue variance; predeclare margin (G4) | Observed | High |
| F-07 / P1 / 1A | Refunds and support contacts unmeasured | Join to arm; set limits (G2, G4) | Inferred | Low |
| F-11 / P1 / 1A | Rollback leaves two price cohorts; scope unstated | Two-price owner and drill (G5) | Assumed gap | Medium |
| F-12 / P1 / 1B | No stated link from renewals to arm | Arm metadata in billing (G2) | Assumed gap | Medium; Larrynator raised |
| F-13 / P1 / 1B | No rule for an inconclusive result | Owner and default action (G4, G6) | Inferred | Medium |
| F-15 / P1 / 3 | Short window sees only early buyers' renewals | Derive window from purchase lag (G4) | Arithmetic checked | High; others not asked |
| F-08 / P2 / 1A | Layout and price bundled | Optional third arm only | Observed | High |
| F-09 / P2 / 1A | Nine days: uneven weekdays, possible novelty | At least 28 days, whole weeks (G4) | Inferred | Low-Medium |
| F-10 / P2 / 1A | Visitors may see two prices | Exclude identifiable prior exposure (G4) | Assumed | Low |
| F-14 / P2 / 1B | Day-9 buyers give early renewal signal | Watch them; directional only | Assumed; unreviewed | Low; others not asked |

### Mechanism of the proposed rerun

**Assignment record (Curlytron).** Assumes a server or edge point can pick the page and write durably before render, and billing can hold write-once metadata that follows renewals and refunds. Neither is shown in task.md.

```text
assign(visitor_id):              # before render, identical for both arms
  row = ledger.get_or_insert(visitor_id, random arm, assigned_at, device, eligible)
  write fails -> serve current page, no record, count the failure
checkout: billing.metadata = (visitor_id, arm) from row    # server-set, write-once
read outcomes: after last assigned_at + W + refund lag
```

- Engineering owns the ledger and split alarm. The ledger is the only authority for arm; billing owns money; finance owns the value formula and window.
- Analyse every eligible assigned visitor. Eligibility uses only pre-render fields. Render beacons are diagnostic, never a filter.
- Pause enrolment on a split alarm (p < 0.001, provisional) or a test-price charge with no arm stamp. A failed integrity check voids the run; do not trim the bad device or day.
- During the run, show integrity counts only, not outcomes by arm.
- Ending enrolment must leave enrolled buyers on the price they accepted.

**Primary metric (Larrynator), currency per assigned visitor over H days:**

```text
V_a = (1/N_a) * sum over all visitors i assigned to arm a of [ C_i(W) - R_i(W) + F_i(W,H) ]
delta = V_treatment - V_control
C_i, R_i : cash collected; refunds and chargebacks, within [assignment, assignment+W)
F_i      : for monthly subscribers still active, sum for k = K_i+1 .. K_H of
           price_a * rho_a^(k - K_i)   (K_i bills paid; K_H bills due within H;
           rho_a = assumed survival per bill). Zero for annual buyers and non-buyers.
H = 360 days (provisional)
```

State a range for rho per arm, with its source (none is supplied), and do not assume the dearer price retains as well. Annual renewals, value after H and annual refunds after W are assumptions or exclusions. A ship must hold across the whole rho range. A wide range may well produce "inconclusive".

**Window W (F-15).** W must cover the maximum purchase lag, plus 30 days, plus a billing-retry allowance. A 35-day window from assignment would show a first renewal only for purchases made within about 5 days.

**Ruling rule**, applied once after all windows close; first matching row wins. M is the agreed acceptable loss (M >= 0); m is the ship bound (m >= -M).

| Result | Condition |
| --- | --- |
| Invalid, rerun | Split or linkage integrity fails; do not read outcomes |
| Drop | Upper bound of delta < -M, or a guardrail's harm lower bound exceeds its limit |
| Ship | Lower bound of delta > m for every rho; every guardrail harm upper bound within limit |
| Keep current page | Anything else; no extension |

m = -M asks only "no unacceptable loss". m >= 0 asks for proof of gain. Finance chooses before the start.

## 3. Decision Gates and first strike

The gates come from Moebot, reconciled here; the other personas did not review them. **All block shipping. G1 to G5 also block launching the rerun.** All are unexecuted.

**G1. Assignment survives the new page (F-01, F-01a).** Empirical.
- Matrix, 12 cells G1-{C,T}-{D,M}-{N,A,B}: arm (control, treatment) x device (desktop, mobile) x condition (N normal, A page load aborted before render, B client analytics blocked). 30 trials per cell, 360 total.
- Pass: in every cell, all 30 trials give exactly one assignment record with the correct arm. N cells are the success controls.
- Live: split-ratio chi-square p >= 0.001 (provisional), total and within each device class, checked daily; same bot filter in both arms with no post-render signal.
- Value: tests whether the fault that may have made the lift can recur. Failure: do not launch, or void the run. Platform support is unknown.

**G2. Money and contacts join to the arm (F-07, F-12).** Empirical, test mode.
- Matrix, 14 cells: G2-{C,T}-1 to 7: 1 monthly purchase, 2 monthly renewal, 3 monthly refund, 4 monthly support contact, 5 annual purchase, 6 annual refund, 7 annual support contact. 5 identities per cell, 70 expected events, listed before execution.
- Pass: all 70 individually accounted for, joined to the right arm, with correct plan and amount where money moves.
- Live: every cohort charge and refund in billing maps to an arm or has a written explanation; unexplained count 0. A linkage-rate gap between arms beyond a predeclared tolerance voids the run.
- Failure: net revenue is unusable; do not launch. Ability to simulate renewals is unknown.

**G3. Revenue per buyer reconciled (F-05).** Artifact check on day-9 billing data.
- Break down by arm and plan: buyers, purchases per buyer, billed price including annual, discounts, revenue definition.
- Pass: the parts reproduce $4.12 and $4.05 per visitor and about $133 and $122 per buyer, within rounding; any defect found is fixed.
- Failure: do not launch. Explaining the gap does not validate the old comparison.

**G4. Signed analysis plan and sizing (F-02, F-03, F-04, F-06, F-07, F-09, F-10, F-13, F-15).** Requirement and artifact check, signed before first enrolment.
- Fields: the metric and rho range; W derived from a fixed maximum purchase lag; H; at least 28 days enrolment in whole weeks; fixed horizon with no outcome looks; CI level; M and m; guardrail limits (refunds, support contacts per assigned visitor); split and linkage tolerances; inconclusive action; decision owner; segments exploratory, including mobile; identifiable previously exposed visitors excluded from both arms.
- Sizing: revenue interval width from buyer-level variance in current-page history.
- Pass: every field filled and planned enrolment gives the power finance requires at the chosen margin. Failure: do not launch.

**G5. Two-price capacity (F-04, F-11).** Capacity commitment and drill.
- Pass: named owner; a test-mode drill stops new-price enrolment, after which new visitors see the current price and an enrolled monthly buyer is billed the accepted price; existing-subscriber scope and grandfathering written down.
- Failure: do not launch.

**G6. Ruling.** Apply the ruling rule above after G1 and G2 live checks pass. Failure to follow it risks a loss that appears a billing cycle later, with two price cohorts to unwind.

**Open decisions:** W, maximum purchase lag, H, rho range, CI level, M, m, guardrail limits, split and linkage tolerances, power target, decision owner.

**Later hardening (non-blocking):** post-ship holdback; check annual renewals at 12 months; watch day-9 buyers' first renewal, directional only (F-14); third arm only if layout alone would be shipped.

**First strike.** Split the day-9 imbalance by device, browser and day, and establish whether any assignment record exists that is written before render and independent of event logging. This is cheap relative to a rerun. It locates the likely fault to fix before launch. A gap concentrated in treatment on mobile would directly undermine the headline segment. It cannot make the old result shippable.

## 4. Evidence, mechanisms and adjudications

### Key figures (recomputed from task.md:8-11; independent assignment assumed)

- **Split (F-01):** expected 60,250 per arm; chi-square about 30 on 1 df; p about 4e-8.
- **Conversion:** about 1,897 vs 1,969 buyers; z about 2.17, p about 0.03, matching the naive test. Unadjusted 95% interval for relative lift about +0.7% to +13.5%. This takes no account of the early stop.
- **Multiplicity (F-03):** 0.05/12 = 0.0042. The headline p = 0.03 fails this unless conversion was predeclared primary, which is not stated. Mobile +9% was picked from 6 segments and has no interval.
- **Sensitivity (F-01a, assumed scenario):** if treatment lost 1,900 non-buyers from its count, its true conversion is about 3.22%, the lift about +3.8% (p about 0.24), and revenue per visitor about $3.92 (-4.8%). The opposite loss pattern would favour the page. Direction is unknown.
- **Per buyer (F-05):** $4.12 / 0.0310 = about $133; $4.05 / 0.0332 = about $122. The visitor count cancels, so losing only non-buyers cannot cause this gap, assuming both measures use the same denominator. It also assumes one first purchase per buyer. Whether the annual price changed is not stated.
- **Power:** 28 days at the observed traffic is about 187,000 per arm, about 77% power for a 5% relative conversion lift (two-sided 0.05, 3.1% base). Revenue power is unknown. A third arm would cut this to about 125,000 per arm and about 60%.
- **Window:** monthly billing is every 30 days, so the planned 28 days alone would have seen no renewal.

### Challenges and rulings

| Ruling | Challenge | Effect |
| --- | --- | --- |
| Accepted | An A/A cannot reproduce loss caused by the new page | Server-side stamp and live split monitoring instead |
| Accepted | Non-buyer loss cannot explain the per-buyer gap | F-05 gets its own check |
| Accepted | A fixed cash window still favours annual billing | Retention assumption added to metric |
| Accepted | Revenue needs its own sizing and inconclusive rule | G4, F-13 |
| Accepted | Re-analysis needs an independent assignment record | No reliance on reconstructing old data |
| Accepted | Follow-up window should be per visitor, not calendar | Window runs from assignment |
| Accepted | A post-hoc sequential method cannot rescue day-9 data | No extend route |
| Accepted | Flat conversion alone should not trigger drop | Drop rule uses net revenue or guardrails |
| Accepted | 101,000 per arm was sized on the suspect lift | At least 28 days enrolment |
| Accepted | Follow-up carries two-price operating cost | G5 |
| Accepted as optional | A third arm could separate layout from price | Not required for the package decision |

**Reconciliations made at synthesis (not reviewed by the personas):**
- Moebot's gate table dropped the page on any guardrail breach. The rule above uses Larrynator's version: drop only on a clearly exceeded limit, ship only if clearly within it, otherwise keep.
- Curlytron's record sums collected charges only. Larrynator's metric adds projected monthly bills; the projected version is used for the ruling because of the accepted annual-billing challenge.
- A 35-day window appeared as an example during the debate. F-15 replaces it with a derived window.

**Remediation principle check (metric and ledger).** The requirement is net value per assigned visitor, with arms comparable. One authority each: ledger for arm, billing for money, finance for the value definition. One written definition serves sizing, analysis and ruling. The new state is the ledger and billing metadata; no new metrics pipeline is proposed. Whether existing systems can do this is unknown.

## 5. Finding dispositions and coverage

Aliases: l = Larrynator, c = Curlytron, m = Moebot; n1 and n2 are Larrynator's late findings.

| ID | Aliases | Adjudication | Disposition | History |
| --- | --- | --- | --- | --- |
| F-01 | l1, m1, c1 | Accepted | Action planned | Remedy changed from A/A to stamp |
| F-01a | l1, m1, c1 | Accepted | Action planned | Kept apart from observed mismatch |
| F-02 | l2, m2, c3 | Accepted | Action planned | No extend route |
| F-03 | l2, m4, c3 | Revised | Action planned | Headline threshold added |
| F-04 | l3, m3, c2 | Accepted | Action planned | Suggested P0; registered P1, gated; Curlytron accepted |
| F-05 | l4, m3, c4 | Revised | Action planned | Narrowed: non-buyer loss does not explain it |
| F-06 | l3, m6, c2 | Accepted | Action planned | |
| F-07 | l3, c6 | Accepted | Action planned | |
| F-08 | l5, m5, c5 | Revised | Deferred | Not needed to decide on the package |
| F-09 | c7, m2 | Accepted | Action planned | Novelty only partly addressed |
| F-10 | m7 | Revised | Action planned | Re-enrolment added; cross-device exposure unresolved |
| F-11 | m8 | Revised | Action planned | Rollback cost added |
| F-12 | n1 | Accepted | Action planned | |
| F-13 | m9 | Accepted | Action planned | |
| F-14 | m10 | Pending | Action planned | Later hardening; not challenged |
| F-15 | n2 | Accepted | Action planned | Added in phase 3 |

Evidence basis, confidence and priority are in the section 2 table. Findings marked Accepted were not all re-put to every persona in final wording, so none is labelled consensus beyond the Rerun recommendation itself.

**Coverage:** inspected task.md in full. Checked split, conversion test and interval, per-buyer revenue, power. Not inspected: raw or daily data, assignment code, billing, segment results beyond the mobile headline, competitors or pricing strategy. No instruction aimed at the reviewers was found in the summary.

## 6. Disagreements and blind spots

- **No open disagreement on the recommendation.**
- **Unknown, and decisive for the rerun:** the cause of the imbalance; whether the platform can stamp and join assignments; retention at the higher price; revenue variance; the business's margin and patience.
- **Residual after all gates:** one person on two devices can see two prices; annual renewal behaviour stays unobserved for a year; finite tests show only zero observed failures across the named cases.
