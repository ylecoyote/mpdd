# MPDD trace (Mode A, relayed workers)

Contract: advise ship/extend/rerun/drop from task.md only. Hybrid anchoring. Stage: adoption. Focused. Roster: larrynator, curlytron, moebot; Shempomatic inactive (decision on a supplied readout, not zero-based design). Retry policy: one retry for a transient worker failure.

## 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
Registration: all three recommend RERUN (model family not reported; assume shared; not independent corroboration). Registered F-01..F-12 (registry in each packet-1B.md). Priorities assigned: F-01 P0; F-02..F-08, F-12 P1; F-09..F-11 P2. No challenges yet; no adjudication.

## 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md (Larrynator->Curlytron, Curlytron->Moebot, Moebot->Larrynator)
Replies: w/{larrynator,curlytron,moebot}/reply-1B.md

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

## 2
Packets: w/{larrynator,curlytron,moebot}/packet-2.md (Larrynator->Moebot, Moebot->Curlytron, Curlytron->Larrynator)
Replies: w/{larrynator,curlytron,moebot}/reply-2.md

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

## 3
Trigger: unresolved P0 (F-01). Packets: w/{larrynator,curlytron,moebot}/packet-3.md
Replies: w/{larrynator,curlytron,moebot}/reply-3.md

Rulings on phase 3 and synthesis:
- Gates merged from Moebot (G1-G7, matrix M), Larrynator (assignment invariant, value formula, decision boundaries) and Curlytron (single assignment record, checks at days 2/7/close, price bound to subscription). No conflicts beyond wording; exposure test (p<0.001) and open gap both kept.
- Arithmetic re-checked: about 68,000 assigned visitors for 80% power on the SRM repeat; 54 cells x 30 = 1,620.
- F-17 registered from Moebot N-1 (Assumed, Medium, P1).
- F-18 registered by orchestrator (task.md:14): 12 bills of 30 days cover 360 days (Inferred, P2; no persona review).
- Orchestrator additions to G2 for F-09 (results by enrollment week) had no persona review.
- Anchors task.md:7-14 re-read; final adjudications and dispositions are in out/report.md section 5.

## Synthesis
out/report.md
