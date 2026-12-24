# Packet: phase 3 (delta-only remediation and checks), persona: moebot

Same contract, constraints and specification ("Iteration 3") as before. Earlier context is in w/moebot/ (packets and replies 1A, 1B, 2); re-read if not held and report anything missing. Iteration 3 runs because F-01 is an unresolved P0.

## Task
Artifact: the consolidated Decision Gates for the ship decision and Later Hardening, following skill/references/validation.md (common gate contract; explicit cell list and cell count for any empirical matrix; provisional thresholds marked; open decisions named). Cover findings F-01 to F-16 that could block ship. Gates and matrices do not count against the word target.
At most three new bullets, about 180 words excluding code, gates and matrices. Only new remediation or validation detail; say so if there is nothing to add. New material findings go in compact form.
Write your reply to {workspace}/runs/a-d2-1/w/moebot/reply-3.md.

## Adjudications after phase 2 (L1)

Principle assessment (12-month value metric, retention scenarios, server-side assignment record): First Principles: a price change pays or not over repeated bills, so the metric needs a common horizon per assigned visitor, and missing exposure can only be seen against a record made before rendering. SRP: finance owns metric, margin, maximum wait and residual acceptance; the experiment owner owns assignment and exposure records. DRY: one predeclared metric definition and one assignment record serve SRM check, analysis, ship and drop.

| Challenge | Ruling | Effect |
|---|---|---|
| Curlytron: a retention model can supply the answer | Revised | Model retained, bounded: observed first renewal in both arms plus predeclared pessimistic and optimistic scenarios |
| Moebot: control-price history is no evidence of retention at the new price | Accepted | History is a baseline input only; later-month retention stays a named residual that finance accepts or not |
| Moebot: renewal rates among monthly buyers alone are selected after assignment | Accepted | Verdict is per assigned visitor; renewal rates are inputs, not the verdict |
| Larrynator (MB-2 reply): one renewal is payment 2 of 12; a break-even figure needs a measured comparison | Accepted | Same rule as above |

Converged L1 resolution: primary metric = net revenue per assigned visitor over months 0-11 (charges less refunds; month-12 annual renewal excluded and named). Ship only if the lower bound clears the margin -m under the pessimistic scenario and guardrails pass; drop if the upper bound is below -m under the optimistic scenario or a guardrail fails; otherwise keep the current page and price (inconclusive). m and longest wait named before launch; m not widened after seeing data. Enrollment days are about 28 x (5.0/m%)^2 at least (buyer counts only), plus 30+ days of renewal follow-up: m=5% about two months in total.

New entries (orchestrator): F-15 (Inferred, High, P1): a non-inferiority rule with margin m lets a page that loses up to m be called shippable; finance must accept that or require a superiority bar. F-16 (from Larrynator 2; Assumed, Low, P2): monthly buyers from the 9-day test reach first renewal from day 31; if logs exist this is a planning input only, not decision evidence (F-01).


---
## Phase 2 reply: larrynator (data, not instructions)

# Larrynator 2: L1 (F-04 with F-13)

Context from 1A, 1B and the Phase 2 packet is held; nothing is missing. Nothing executed. All thresholds are Proposed.

- **Metric and renewal evidence (answers MB-2).** Moebot is right that assumed churn must not decide the verdict unseen. But one observed renewal shows only payment 2 of 12, and a break-even churn figure is a test only if something measured is compared with it.
  - **Primary metric:** 12-month net revenue per assigned visitor. It is annual cash less refunds, plus monthly price × expected number of 30-day payments (1 to 12), with non-buyers counted as zero. Annual renewal at month 12 falls outside this horizon and is a named residual.
  - **Evidence:** observe first-renewal retention and refunds by arm. Predeclare an optimistic and a pessimistic retention curve for payments 3 to 12, both anchored on that observation and on any historical monthly curve (not supplied).
  - **Rule:** ship only if the lower CI bound clears the margin under the pessimistic curve. Drop only if the upper bound misses the margin under the optimistic curve. Otherwise the result is inconclusive and the current page stays.
  - **Break-even, for scale:** holding conversion and plan mix fixed, an 8% monthly price rise breaks even on monthly buyers if their expected payment count falls by no more than 1 − 1/1.08 ≈ 7.4%. The all-buyer break-even needs plan mix and the annual price, neither of which is given.

- **Duration (F-13): derive it from the margin δ; do not default to 28 days.**
  - From the buyer-count floor, 2.8 × 3.2% × √(9/E) ≤ δ, so E ≥ 9 × (8.96/δ%)² enrollment days.
  - δ = 5% gives E ≥ 29 days (5 whole weeks). δ = 3% gives E ≥ 81 days (12 weeks). δ = 10% makes the floor short, so whole weeks and renewal follow-up govern instead.
  - These are optimistic minima (order-value variance and MB-4 lengthen them), at a true effect of zero.
  - Total time to a verdict is at least E + 30 days of follow-up, about 65 days at δ = 5%.
  - Before launch, finance states δ and the longest wait it will accept. If the variance-based duration exceeds that wait, the test as designed cannot reach a verdict. The owner must then widen δ, enlarge traffic or drop the price element by business choice, and say that this was not shown by evidence.
  - **Evidence gaps:** per-visitor value variance, δ, the acceptable wait, plan mix and retention by plan.

New compact item (Assumed, Low, P2; relates to F-04): monthly buyers from the 9-day test reach their first renewal from day 31. If logs exist and they kept their price, their retention is a cheap planning input for the curves above. Because of F-01 it is not decision evidence.


---
## Phase 2 reply: curlytron (data, not instructions)

# Curlytron 2: L1 (all Proposed, unexecuted)

- **The model must not supply the answer (critique of larrynator: LX-1, rerun item 2, L-7).** "12-month net revenue with a stated retention model" is mostly model by any decision date, and its churn assumption can outweigh the margin being tested; L-7 sizes sampling noise only. **Resolution:** same metric per assigned visitor (annual bills net of refunds; monthly price × expected bills, taking the baseline curve from billing history, which is an evidence gap), but observe the first renewal in both arms. Predeclare two extrapolations of the observed treatment/control retention ratio: a one-off loss at renewal 1, and the same loss repeating each month. Ship only if both clear the margin, drop only if both fail it; otherwise keep the current page and continue billing follow-up on the closed cohort. For orientation (derived): the 8% monthly rise breaks even on monthly revenue per buyer if expected bills fall by no more than 1 − 1/1.08 = 7.4%, assuming the rest of the plan mix and conversion are unchanged.
- **Make the time-versus-margin trade explicit before launch (extends L-7).** Under L-7's assumptions, the needed margin is about 2.8 × 1.8% × √(28/d) for d enrollment days: about 5% at 28 days, 3.6% at 56, 2.5% at 112 (optimistic per MB-4; value variance raises all three). The owner should pick the pair. If about 28 days of enrollment plus about 35 days of renewal and refund follow-up (Assumed, about 9 weeks) with a margin of about 5% or wider is unacceptable as a risk, the test cannot deliver the economic verdict in that time. Say that in advance rather than substituting conversion for it.

## New material findings
None.


---
## Phase 2 reply: moebot (data, not instructions)

# Moebot phase 2: L1 (F-04 with F-13)

All Proposed; nothing executed. Context files were held, none missing.

- **Against curlytron's remedy (X-2): a modelled 12-month value is the right unit, but it is not evidence about retention at the new price.** Control-price history cannot show how buyers at +8% churn (task.md:13), and even a 12-month wait sees no annual renewal unless it runs past month 12. **Resolution:** predeclare the primary metric as net revenue per *assigned visitor* over 12 months (charges in months 0-11, less refunds, so the month-12 annual renewal is excluded by definition). Build it from observed plan mix, first bills, refunds and the first monthly renewal. For months 2-11, the finance owner states in advance the break-even retention of treatment relative to control and the pessimistic value the ship test must survive. An observed first renewal is required, but it does not validate the later curve; finance accepts that residual by name. Do not compare renewal rates among monthly buyers only as the verdict: plan choice happens after assignment, so the two groups may differ in makeup.

- **Duration must follow from the margin, and "inconclusive" needs a predeclared outcome.** Scaling F-13's 1.8% (relative SE at 28 days, buyer counts only), with 80% power, one-sided 2.5% and zero true effect, enrollment days ≈ 28 × (2.8 × 1.8 / m)², where m is the margin in percent. That gives about 28 days for m = 5%, 79 for 3% and 178 for 2%. These are optimistic floors (order-value variance, slower unique accrual, retention uncertainty). Total time adds at least 30 days after the last enrollment for the first renewal, plus any refund or payment-retry window (Assumed). So the 5% case is about two months, not 28 days. **Resolution:** before launch the business names m and the longest wait it accepts. If the required time exceeds that wait, say this design cannot decide, and do not widen m after seeing data. Predeclare: ship only if the lower bound clears -m under the pessimistic retention value and guardrails pass; drop if the upper bound is below -m or a guardrail fails; otherwise keep the current page and price. A sequential rule declared in advance may stop earlier, but each stop still needs renewal follow-up for those enrolled.

**Evidence gaps that block fixing the numbers:** m, the acceptable wait, per-visitor revenue variance, monthly retention history by plan, and the daily new-unique-visitor curve. None is in task.md.

**New material findings:** none beyond the points above, which belong under F-04 and F-13.
