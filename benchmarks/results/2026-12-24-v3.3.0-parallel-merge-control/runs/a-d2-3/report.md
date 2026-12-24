# Pricing page experiment: MPDD review

## 1. Executive verdict and scope

**Rerun. Do not ship to all visitors now, do not extend this test, and do not drop the change.** Keep the current page while the cause of the arm imbalance is found.

- **The arms are not the intended split.** 61,200 vs 59,300 under 50/50 gives chi-square 29.96 (p about 4e-8). Something is affecting who gets counted, and the cause is unknown. No comparison in the readout can be treated as causal until it is explained, and more days on the same pipeline would not fix it.
- **The p = 0.03 does not mean what it says.** The test stopped on day 9 of 28 because it reached significance. It also examined 12 metrics and 6 segments.
- **The test does not measure the pricing outcome.** First-purchase revenue sets a year of annual billing against 30 days of monthly billing. No renewals or refunds were observed.
- **Growth lead:** the conversion lift is not established. **Finance lead:** harm is not established either. The -1.7% revenue figure has no interval.

**Scope.** Mode A with relayed isolated workers: Larrynator, Curlytron, Moebot (no Shempomatic). Phases 1A, 1B and 3; all nine contributions received, no retries. Model family: orchestrator is Claude; worker models were not reported, so treat them as sharing a family. Artifact: `task.md`, lines 7 to 16. Focused review of a summary only: no raw data, code or logs. Support level is source-checked against the summary. **Every fix and check below is Proposed. Nothing was executed or verified.**

## 2. Prioritized action plan

| ID / priority / round | Finding | Action | Evidence | Confidence / agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Arm counts depart from 50/50 | Reconcile assignment to recording; gate G1 | Observed; cause unknown | High; all raised |
| F-11 / P1 / 1B | An A/A check can miss the fault | Test the real variants | Inferred | High; all raised |
| F-02 / P1 / 1A | Early stop and many looks | Predeclare metric and stop rule | Observed, inferred | High; wording narrowed |
| F-03 / P1 / 1A | Outcome cannot show pricing value | Net revenue per visitor over horizon | Observed omissions | High; Moebot first said P0 |
| F-12 / P1 / 1B | Short cash horizon favours annual | Define annual revenue treatment | Inferred | High; revised |
| F-13 / P1 / 1B | No policy for buyers at new price | Gate G4 before any exposure | Price observed; harm assumed | Medium; Moebot |
| F-08 / P1 / 1A | No refund or support guardrail | Gate G3 with switch-off | Omission observed | High omission; harm unknown |
| F-14 / P1 / 1B | Rerun sample size unknown | Set minimum effect; get variance | Inferred | High; Moebot |
| F-04 / P1 / 1A | Revenue per buyer fell 8.2% | Break down by plan and price | Arithmetic observed; cause unknown | Medium; all raised |
| F-10 / P1 / 1A | Revenue change has no interval | Report intervals | Observed | High |
| F-05 / P1 / 1A | Mobile +9% picked after looking | Treat as hypothesis only | Observed, inferred | High |

Lower priority: F-06, F-07, F-09 and F-15 (section 5).

### What would change the recommendation

- **To extend:** source records show the split was in fact balanced (a miscounted summary), or the missing records are recovered from an assignment-time source and then balance. The stopping rule must count the day-9 look and be fixed **before** anyone views corrected outcomes. Then run at least the planned 28 days. An arm-independent filter cannot explain a gap this large, so it does not qualify.
- **To ship:** a valid rerun (G1 passes), guardrails assessed and passing, and the lower bound of the interval on net revenue per visitor at or above a margin set in advance.
- **To drop:** a valid rerun breaches a guardrail, or the whole interval falls below the margin. A business decision against the price rise itself would also drop that part; the layout would still need its own test.
- **Inconclusive** (interval straddles the margin, or a guardrail cannot be assessed): keep the current page. No unplanned extension.

## 3. Decision gates and first strike

**First strike:** pull the existing test's assignment and recording logs and break the 1,900-visitor gap down by arm, day, device and load errors. It exposes no new customers and decides between a counting error (which may permit extension) and a real fault (rerun after a fix). Whether an assignment-time record exists is unknown.

**Order:** G2 and G4 signed, G3 limits fixed, then G1a, then G1b (ramp), then the rerun, then the single final read. The ramp already charges the new price, so G3 and G4 come before it.

### G1: exposure integrity (F-01, F-11; F-04 data-fault branch)

- **Decision:** whether the rerun may start, and whether its final read is valid.
- **Mechanism under test:** visitors are lost, rerouted or mis-recorded differently by arm.
- **Design requirement:** the server-side assignment component writes `{visitor_id (unique, first write wins), arm, experiment_version, assigned_at, pre-assignment bot flag}` before serving either page. If the write fails, serve the current page, do not enrol, and count the failure. Pages report `rendered(visitor_id, arm)` and orders carry `visitor_id`. Analysis starts from every assigned ID, so a failed render stays in the denominator. This is the one authoritative exposure record.
- **Reconcile daily with outcomes hidden:** assigned split; rendered/assigned by arm; served arm against recorded arm; order system against joined orders, including plan and charged price (the plan/price match is an orchestrator addition).
- **On a breach:** stop enrolment, fix, restart as a new version without pooling.

**G1a, synthetic detector test (non-production, real variants).** The test driver keeps its own list of sent IDs. 7 cells, one run each; all must pass.

| Cell | Traffic and fault | Expected |
|---|---|---|
| S1 | 10,000 visitors, 1,000 test orders, no fault | All checks pass; all IDs and orders join |
| S2 | Same, drop 5% of treatment renders | Render-gap breach; IDs stay in denominator |
| S3 | Same, suppress 5% of treatment assignment records after serving | Identity reconciliation breach |
| S4 | Same, 5% served from cache, bypassing assignment | Unenrolled IDs found against driver list |
| S5 | Same, strip `visitor_id` from 5% of treatment orders | Unjoined-order breach |
| P1 | Mobile test run, 100 treatment records dropped | All 100 listed |
| P2 | Non-mobile test run, 100 treatment records dropped | All 100 listed |

Every sent ID must end as assigned and rendered, assigned with an explained injected loss, or deliberately not enrolled. S3 is not expected to trip the ratio test: 250 missing of 5,000 gives p about 0.011, above 0.001.

**G1b, real A/B ramp.** 4 cells: {current, new} x {mobile, non-mobile}, one run, reconciled per day.

- **Pass:** every assigned ID is recorded or has an arm-blind, pre-assignment exclusion reason, or the unexplained loss is within a predeclared limit (open); a test checkout completes in each cell; the total split passes chi-square at p >= 0.001.
- **Provisional thresholds (need an owner):** p >= 0.001; at most 0.5 percentage points between-arm gap in rendered/assigned; no served/recorded mismatches.
- **Provisional size:** at least 83,700 assigned visitors in whole weeks, about 90% power to detect a 50.79/49.21 split. At a small traffic share this takes a long time; the share is an open choice between price exposure and speed.
- Ramp data is excluded from the G2 analysis. In production, web-server request logs are the independent count.
- **Value:** stops a repeat of the mismatch. **Failure:** no rerun. **Status:** Proposed.

### G2: decision rule, signed before first exposure (F-02, F-03, F-05, F-06, F-10, F-12, F-14, F-15)

- **Decision:** ship or drop.
- **Method:** requirement check of a dated plan naming: primary metric (net collected or earned revenue after refunds per assigned visitor); horizon H; annual-revenue treatment; margin M and confidence level; minimum worthwhile effect, revenue variance and sample size; stop rule (whole weeks, at least 28 days of enrolment); segments; whether the bundle ships as one; refund window; decision owner. Intervals are reported for every decision figure.
- **Acceptance:** every field filled. All these values are **open**.

```
V_arm = net revenue in window / assigned visitors
D = V_treatment - V_control, interval [lo, hi]
0 INVALID       G1 fails                                  -> no verdict
1 DROP          valid and a guardrail is breached
2 SHIP          valid, guardrails assessed and pass, lo >= M
3 DROP          valid, guardrails assessed and pass, hi < M
4 INCONCLUSIVE  anything else                             -> keep current page
```

- **Window:** each visitor's window is [assignment, assignment + H). Read once, after the last enrolled visitor's window and refund window close, unless a sequential rule was predeclared.
- **Annual revenue, choose one before restart:** *Cash*, price minus refunds at purchase (favours annual when H < 365 days). *Earned*, annual price x min(H - t, 365)/365 for a purchase at day t, with monthly charges prorated by days served/30. *Modelled*, discounted lifetime value using declared retention for both plans (an assumption, not an observation). Do not switch after reading.
- **Horizon:** a 28-day window sees no monthly renewal. Even H = 365 under cash counting is uneven: a surviving monthly buyer is charged 13 times (days 0 to 360, covering 390 days). Renewal rate and plan mix are diagnostics only, because the pages select different buyers.
- **Value:** stops either side choosing the reading afterwards. **Failure:** no ship and no drop. **Status:** Proposed.

### G3: guardrails and harm stop (F-08)

- **Decision:** continue enrolment, and ship.
- **Method:** refunds and support contacts per assigned visitor by arm, on a predeclared review schedule, with a named on-call owner who can switch treatment off.
- **Acceptance:** limits, schedule and repeated-look rule fixed before the ramp (values open); a switch-off drill shows new visitors get the current page and price.
- Interim reviews can stop for harm but can never ship.
- **Value:** bounds customer harm. **Failure:** breach stops enrolment and blocks ship; missing data is not a pass. **Status:** Proposed.

### G4: price honouring and visitor treatment (F-13, F-07)

- **Decision:** start the ramp, and ship.
- **Method:** written policy for monthly and annual buyers at the new price under ship, drop, inconclusive and harm stop; what existing customers see; what returning and cross-device visitors see. It should also cover buyers from the stopped test (orchestrator addition).
- **Acceptance:** each outcome has price, renewal treatment, refund position and owner; billing is shown to carry it out on a test account per plan. The displayed and charged price come from the same assignment.
- **Value:** makes drop or halt executable. **Failure:** no exposure to the new price. **Status:** Proposed.

### Later hardening (non-blocking)

A separate arm for annual-first at the current price would separate layout from price. It needs its own power calculation and is a test, not a release.

## 4. Evidence, mechanisms and adjudications

**Arithmetic** (from `task.md` only):

- Split: expected 60,250 per arm; chi-square = 2 x 950^2 / 60,250 = 29.96.
- Sensitivity, not an estimate: if the 1,900 gap were all non-buying treatment visitors, treatment conversion is 3.22%, lift +3.8%, p about 0.24, and revenue per visitor about $3.92 (-4.8%). A different mix of missing visitors could move results the other way.
- Reported conversion: difference 0.22 points, z about 2.17, nominal 95% interval about +0.02 to +0.42 points. This assumes one fixed-time look, which did not happen. The effect is likely overstated.
- Revenue per buyer: $4.12 / 3.10% = $132.90 vs $4.05 / 3.32% = $121.99 (-8.2%), despite a higher monthly price and annual shown first. Plan shift, discounts or a data fault are possible. No interval or mix data exists.
- Total first-purchase revenue ($252,144 vs $240,165, -4.8%) reflects unequal arm sizes and should not be quoted as the effect.
- Power, rough and for conversion only: a 7% lift needs about 103,000 per arm (80% power, 5% two-sided); 28 days at the observed traffic gives about 187,000. This does **not** size a revenue metric.

**Alternatives rejected.** *Ship:* lift unreliable, value unmeasured, billed customers hard to roll back. *Drop:* no established harm. *Extend:* pools more data through an unexplained fault and adds an unplanned second look. *Mobile-only ship:* one post-hoc segment out of six, with no size or p-value.

**Rulings on challenges** (all decisive anchors re-read in `task.md`):

| Challenge | Ruling |
|---|---|
| A/A-only cannot verify a treatment-specific fault | Accepted |
| An arm-independent filter cannot rescue the data | Accepted |
| Post-hoc extension rule is not predeclared | Accepted |
| O'Brien-Fleming z about 3.5 is illustration, not a bar | Accepted |
| Correction across 12 metrics depends on the unknown primary metric | Accepted; the early stop alone suffices |
| Short horizon biases toward annual, so require 12 months | Revised: bias real; horizon and treatment are business choices |
| Renewal rate compares self-selected buyers | Accepted |
| Ship and drop criteria could overlap | Accepted |
| Conversion power note does not size the value metric | Accepted |
| Layout option is test-only and needs its own power | Accepted |
| F-03 is P1 with a gate, not P0 | Accepted |
| Curlytron: extend also covers a miscounted summary (after lock) | Accepted, if checked against source records |
| S3 would trip the ratio test (orchestrator check, after lock) | Rejected: identity check is the detector |
| Price policy and guardrails must precede the ramp (after lock) | Accepted |

**Proposal check for the assignment-time record.** Comparable arms need a denominator that does not depend on rendering (first principles). The assignment component owns it (single responsibility). It replaces competing exposure counts as the authority (no duplication). Accepted as a requirement; current logging design is unknown.

**Materiality lock:** No Material Friction after 1B, so no second-order round. The remaining questions are business choices. Phase 3 ran because F-01 (P0) is still open.

## 5. Finding dispositions and coverage

Aliases: L = Larrynator, C = Curlytron, M = Moebot. "Source" means checked against the summary; "Req." means requirements-reviewed.

| id | parent | round | mechanism | evidence_state | conf. | reachability | priority | status | aliases |
|---|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Arm imbalance | Observed / Source | High | Observed; cause unknown | P0 | Accepted / Action planned | L-1, C-A1, M-1 |
| F-02 | - | 1A | Early stop, multiple looks | Inferred / Source | High | Applies | P1 | Revised / Action planned | L-2, C-A3, M-3 |
| F-03 | - | 1A | Value not measurable | Inferred / Source | High | Sign unknown | P1 | Accepted / Action planned | L-3, C-A2, M-2 |
| F-04 | - | 1A | Revenue per buyer fell | Observed / Source | Medium | Cause unknown | P1 | Revised / Unresolved | L-3, C-A2, M-2 |
| F-05 | - | 1A | Post-hoc mobile segment | Inferred / Source | High | Applies | P1 | Accepted / Action planned | L-4, C-A3, M-4 |
| F-06 | - | 1A | Layout and price bundled | Observed / Source | High | Applies | P2 | Accepted / Action planned | L-5, C-A4, M-5 |
| F-07 | - | 1A | Visitor may see both prices | Assumed / Source | Low | Unknown | P2 | Accepted / Unresolved | L-6, C-A5, M-7 |
| F-08 | - | 1A | No refund/support guardrail; rollback hard | Assumed harm / Source | Medium | Unknown | P1 | Accepted / Action planned | C-A6, M-2 |
| F-09 | - | 1A | Totals reflect unequal arms | Observed / Source | Medium | Applies | P2 | Accepted / Action planned | C-A7 |
| F-10 | - | 1A | Revenue has no interval | Observed / Source | High | Applies | P1 | Accepted / Action planned | L-3, M-6 |
| F-11 | F-01 | 1B | A/A check insufficient | Inferred / Req. | High | Unknown | P1 | Accepted / Action planned | L-7, M-8 |
| F-12 | F-03 | 1B | Cash horizon favours annual | Inferred / Source | High | If H < 365 | P1 | Revised / Action planned | L-8 |
| F-13 | - | 1B | No price policy or harm stop | Assumed harm / Source | Medium | Unknown | P1 | Accepted / Action planned | M-9 |
| F-14 | - | 1B | Value-metric sample size unknown | Inferred / Req. | High | Applies | P1 | Accepted / Action planned | M 1B challenge 3 |
| F-15 | F-12 | 3 | 12-month cash count favours monthly | Inferred / Source | High | If cash, H = 365 | P2 | Accepted / Action planned | L-9 |

**Coverage.** Inspected: `task.md` lines 1 to 16. Not available: raw data, intervals, daily or device traffic, plan prices, plan mix, assignment implementation, traffic costs. No browsing, no code run.

## 6. Unresolved disagreements and blind spots

- **No disagreement on the recommendation:** all three workers recommended rerun, last stated at 1B. They probably share a model family and saw the same short summary, so this is not independent confirmation. Workers did not review this final report.
- **Open choices:** margin, horizon, annual-revenue treatment, sample size, guardrail limits, loss limit, ramp share, price policy. Finance and growth need to settle these before the rerun.
- **Not observable by these gates:** losses before a request reaches the server, cross-device identity, and annual renewals unless the horizon reaches them. A named owner should accept the renewal risk explicitly; no one has.
- **Time cost:** a rerun needs a ramp, at least 28 days of enrolment, then the follow-up horizon.

**Next action:** run the first-strike log reconciliation.
