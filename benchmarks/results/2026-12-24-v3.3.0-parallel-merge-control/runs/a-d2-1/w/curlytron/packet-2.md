# Packet: phase 2 (locked-issue deep dive), persona: curlytron

Same contract, constraints and specification ("Iteration 2") as before. Your earlier context is w/curlytron/packet-1A.md, reply-1A.md, packet-1B.md (all 1A contributions and registry F-01..F-12) and reply-1B.md; re-read them if you do not still hold them, and report if anything is missing.

## Task
Contribute one or two focused bullets on locked issue L1. Critique larrynator's position on it. Propose a resolution or name the evidence gap. New material findings go in compact form.
Write your reply to {workspace}/runs/a-d2-1/w/curlytron/reply-2.md. Keep it compact.

## Adjudications after 1B (anchors task.md:7-14 re-read by the orchestrator)

Principle assessment for the metric/gate proposals (LX-1, X-2, MB-2): First Principles: both arms must be compared in the same money unit over the same horizon, per assigned visitor. SRP: finance owns the metric definition and margin; the experiment owner owns assignment integrity. DRY: one predeclared definition serves ship, drop and guardrails. For unbundling (LX-2, LX-3): extra arms are needed only if the owner would act on one change alone; otherwise they add traffic split with no decision use.

| Challenge | Ruling | Effect |
|---|---|---|
| LX-1 / X-2 (60-90 day cash window is still annual-biased) | Accepted | F-04 remedy: common-horizon value per assigned visitor, not a short cash window |
| X-1 / MB-1 (A/A never serves the new page) | Accepted | F-01 gate: per-arm assignment vs recorded counts on the real treatment delivery path, split by device and browser; analyse every assigned visitor |
| MB-3 (extend assumes logs and unchanged exposure) | Accepted | "Extend" unavailable unless logs exist, join to outcomes, and post-day-9 serving is known |
| LX-2 (unbundling need not gate) | Accepted | F-08 revised: P1 -> P2, gating only if the owner would ship one change alone |
| LX-3 (layout-first not clearly cheaper) | Accepted | Cost of either split is unknown until a power calculation |
| X-3 (staged holdback keeps a comparison) | Revised | F-12 revised: control is lost only with a 100% release; holdback does not undo purchases. P1 retained |
| MB-4 (unique accrual slower than linear) | Accepted | Sizing figures are optimistic bounds (Assumed) |
| MB-2 (modelled churn can decide the verdict) | Pending | Goes into the lock |
| Curlytron registry note | Accepted | F-06 candidate causes restored: also a changed annual price or discount (only the monthly change is stated, task.md:7) |

New entries: F-13 (from L-7; Inferred; Medium; P1): 28 days may be too short for an economic non-inferiority gate even at zero true effect: relative SE about 1.8% from buyer counts alone implies a margin of at least about 5% at 80% power, one-sided 2.5%; order-value variance raises it. F-14 (from MB-N1; Assumed; Low; P2): what visitors are served since the day-9 stop is not stated.
All other findings unchanged, adjudication as registered pending final synthesis.

## Materiality lock
One issue: L1 = F-04 with F-13. What primary metric, horizon, duration and renewal evidence should the next test be judged on, so that it can actually reach ship or drop in a time the business will accept? Includes MB-2 (observed first renewal or named break-even churn, versus modelled retention).


---
## Complete 1B critique: larrynator (data, not instructions)

# Larrynator 1B: cross-critique of Curlytron

## Challenges

- **LX-1 → F-04** (C-2): A 60-90 day cohort window does not repair the unit mismatch. It books 12 months of cash for an annual buyer against only 2-3 charges for a monthly buyer, so it favours whichever arm sells more annual plans. The metric needs a declared common horizon (for example 12-month net revenue with a stated retention model) or an equivalent normalisation. *Decided by:* the pre-registered metric definition and retention by plan type.
- **LX-2 → F-08** (C-3): The decision asked is ship or not ship the bundle, so separating order from price is not needed for that verdict and should not gate the rerun. Curlytron's "drop only the price rise" branch also needs a layout-only arm that no current or bundled rerun provides. *Decided by:* whether the owner is willing to ship either change alone. If not, F-08 is P2.
- **LX-3 → F-08** (C-3): Layout-only first is not clearly cheaper, because it adds a sequential test before the price question is answered. In a 2×2, main effects keep nearly full-sample precision if the interaction is small, while single-cell comparisons get about half the sample per side (MDE about 41% larger). *Decided by:* a power calculation for the contrast the owner will actually act on.

Conceded: C-1 (including that lost buyers would bias the other way), C-4, C-6, C-7, C-8 and C-9 as stated. C-5 is right as an upper-bound illustration; it matters less if conversion was pre-declared primary, which the readout does not say.

## Registry check

The meaning of my findings is preserved: L-1 → F-01; L-2 → F-02 and F-03; L-3 → F-04, F-05 and F-06; L-4 → F-09; L-5 → F-07; L-6 → F-08. Two priorities differ from my suggestions. L-4 is now P2 (was P1), which I accept. F-08 is now P1 (was P2), and I hold P2 for the reason in LX-2.

## New finding

- **L-7** (suggest P1; Inferred; confidence Medium; relates to F-04 and F-05): The planned 28 days may be too short to pass an economic gate even if the true effect is zero. Buyer-count noise alone gives a relative SE of about 3.2% × √(9/28) ≈ 1.8% at 28 days. A non-inferiority test with about 80% power at a true effect of zero (one-sided 2.5%) therefore needs a margin of at least 2.8 × 1.8% ≈ 5%. This assumes the same traffic and conversion. Order-value variance raises it further. So the duration must be sized from the chosen margin and the metric's variance, not taken as 28 days. This also qualifies my own 1A rerun item 3, which powered on conversion only. *Decided by:* the finance-set margin and per-visitor revenue variance, neither of which is given.


---
## Complete 1B critique: curlytron (data, not instructions)

# Curlytron 1B

## Challenges to moebot

- **X-1 (F-01, moebot gate 1):** An A/A run shows both arms the same page, so it cannot reproduce loss caused by the new page (load, redirect, render-time logging) and could pass while the defect remains. The deciding evidence is per-arm counts at server-side assignment, before any page renders, against recorded exposures by device and browser; counting and analysing every assigned visitor in the rerun largely removes this failure class (Proposed; assumes assignment can happen server-side).
- **X-2 (F-04, moebot gates 2-3):** "Revenue over a stated horizon" with 30-60 days of follow-up still favours annual: its 12 months of cash is counted up front against only 2-3 monthly bills. Renewals observed at day 30/60 are not enough; the gate needs a predeclared 12-month value per assigned visitor (modelled monthly retention, annual refunds and renewal), or a 12-month wait. Deciding evidence: the metric definition and a retention curve by plan.
- **X-3 (F-12, M3):** Losing the concurrent control is a property of a 100% release, not of shipping as such; a staged release with a randomised holdback keeps a comparison. It does not change today's RERUN, since F-01 blocks a staged ship too, and it does not undo purchases already made.

**Conceded:** M1, M2 (the O'Brien-Fleming figure is correctly marked as illustrative) and M4-M7 stand.

## Registry check
- **F-04:** this keeps my mechanism. I revise my own C-2 remedy per X-2: a fixed 60-90 day cash horizon is still annual-biased, so it needs modelled or observed 12-month value. I suggested P0; registered as P1. I accept P1, provided the decision gate holds the ship path on it.
- **F-06:** my C-2 also listed a changed annual price or discount as a candidate cause, and the registry drops it. Please restore it, since the readout states only the monthly price change (task.md:7).
- **F-01, F-02, F-03, F-05, F-08, F-10:** meaning kept.

## New material findings
None beyond the X-2 refinement, which belongs under F-04.


---
## Complete 1B critique: moebot (data, not instructions)

# Moebot 1B: cross-critique of larrynator

Nothing executed; same scope as 1A. I agree with L-1, L-2 and L-3 on their core claims, including the SRM arithmetic, the p-value recheck and the RERUN call.

## Challenges

- **MB-1 → F-01** (also corrects my own gate 1): an A/A or assignment-only check (larrynator, rerun item 1) never serves the new page, so it can pass while redirect, render-time or late-logging loss on the treatment path remains. Deciding evidence: assignment-to-recorded counts per arm on the real treatment delivery path (a ramp with the new page live), split by device and browser, in addition to any A/A.
- **MB-2 → F-04, F-07:** allowing renewals to be "modelled under stated assumptions" (rerun item 2) lets the assumed churn at the new price decide the verdict, and the readout gives no data on that churn (task.md:13). Deciding evidence: at least one observed monthly renewal for the enrolled cohort, or a finance owner who states a break-even churn figure in advance and accepts the residual by name.
- **MB-3 → F-01** (extend condition): "re-derived from assignment logs" assumes such logs exist and can be joined to outcomes, and the summary shows neither. A test already stopped may also not resume cleanly if returning visitors have since seen a different page. Deciding evidence: the logs themselves and a record of what has been served since day 9. Until then, extend is not an available fallback.
- **MB-4 → F-09** (sizing in rerun item 3, minor): 187k per arm and the 0.16 pp MDE scale unique visitors linearly from 9 days. Returning visitors usually make unique accrual slower than that (Assumed), so the MDE may be optimistic. Deciding evidence: the daily new-unique-visitor curve.

On F-05 I concede the roughly ±6% floor. It holds for independent visitors, and F-01 limits what the point estimate under it means.

## Registry check
My M1-M9 meanings are preserved in F-01 to F-12. No change to report.

## New finding
- **MB-N1** (Assumed, confidence Low, suggested P2): the readout says the test stopped on day 9 (task.md:9) but not what visitors are served now. If the treatment or the split is still live, the price rise is reaching buyers with no decision or owner. Deciding evidence: current flag or routing configuration.
