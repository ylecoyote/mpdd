# Compute commitment review (10 March)

## Decision Brief

### Recommendation

**Do not sign $60,000 a month for three years.** Before 31 March, sign a **one-year commitment of $25,056 a month**, unless something already known suggests that usage on the current processor type will fall below $34,800 a month (on-demand prices) within about nine months. Take **three years at $19,140 a month** instead only if engineering confirms in writing that at least $34,800 a month will stay on the current type for about 28 months or more.

Both amounts cover the same $34,800 of usage: last year's lowest month ($58,000) less the 40% due to move.

### What decides it

| Problem | What it causes | How it is known |
| --- | --- | --- |
| After the move, $60,000 buys far more than you will use. | At $92,000 of total usage, the monthly bill would be $96,800, against $92,000 with no commitment. | Calculated from the terms; the move itself is a plan. |
| The savings figure is wrong even without the move. | $60,000 pays for $109,091 of usage, more than any month last year. At $92,000 the saving is $32,000, not $41,400. At $58,000 you lose $2,000. | Calculated. |
| The proposal does not state the obligation. | $2,160,000 payable whatever you use. No supplied term lets you reduce it. | Calculated; terms given. |
| It would work against the engineering plan. | While part of the commitment sits unused, moving work to the new type adds cost and keeping it on the old type adds none. | Calculated. |
| Nobody has said how long usage will stay on the current type. | A three-year term can lose money if usage leaves early. | Unknown. |

The "$1.5 million over the term" does not hold. With no move and usage flat at $92,000, the figure is $1.15 million. If the full 40% moves on 1 August, the commitment starts 1 April and total usage stays at $92,000, the three years come out **$25,600 worse** than paying on demand. A slower move would improve that result.

**Why one year by default.** The three-year floor saves $15,660 a month and the one-year floor $9,744, so one year gives up $5,916 a month ($70,992 in the first year). In exchange, the fixed obligation is $300,672 instead of $689,040. If usage on the current type stopped after month 12, the three-year floor would end $271,440 behind on demand, while the one-year floor would end $116,928 ahead. Three years beats renewing one-year contracts only if the usage lasts more than about 24 to 27.5 months, depending on how renewal is handled. The 28 months above is a margin chosen over that range.

**The risk left in the default.** The $34,800 is not guaranteed. It assumes usage does not trend down and that the move takes 40% even in a low month. In a bad case, where the low month repeats and the whole move ($36,800) comes out of it, only $21,200 remains. The one-year default would then lose $3,856 that month against on demand.

### What to do

**Before 31 March**

1. Tell finance that the $60,000 three-year proposal is not approved.
2. Name one owner for the size of the commitment.
3. Ask engineering to confirm in writing whether at least $34,800 a month will stay on the current type for 28 months or more, with no plan to move it below that. **The three-year option waits on this answer; the one-year default does not.**
4. Ask engineering which workloads will move. This helps check the size; a missing list does not by itself stop the signature.
5. Ask engineering whether anything known would take current-type usage below $34,800 within about nine months. **The one-year signature waits on this check.**
6. Ask the provider what rate, term and start date apply to amounts added later, and when a first commitment takes effect.
7. Decide whether a loss in an unusually low month is acceptable. If it is not, use $15,264 a month for one year instead, which saves $5,936 a month when fully used.
8. Sign according to this table.

| What you know by 31 March | What to sign |
| --- | --- |
| Written confirmation of 28 months or more | $19,140 a month, three years |
| No answer, or confirmation for a shorter period | $25,056 a month, one year |
| A known reason usage will fall below $34,800 within about nine months | Nothing until that is resolved |

The last row takes priority. If you rejected a possible loss in step 7, replace $25,056 with $15,264. The record does not size a three-year amount for that case.

Waiting is not free: each month without a floor commitment gives up $9,744 (one-year) to $15,660 (three-year). The engineering answer is worth getting before you sign, because after signing one year, moving that same usage to the three-year rate has to wait until it expires.

A signed commitment cannot be undone on the supplied terms.

**Later steps**

9. Collect the monthly usage figures, and keep collecting them through the move.
10. Add commitment only from usage observed after the move. A further dollar pays off against on demand only if it would be used in more than 72% of months (one-year) or 55% (three-year). Do not treat about $30,000 as a target; it assumes usage stays at $92,000.
11. Have engineering sign off each addition, and review how much of the commitment is used every month.
12. Ask the provider whether any discount applies to the new processor type.
13. Weigh the discount the move gives up against what the move gains. The ceiling is $16,560 a month at three-year rates ($10,304 at one-year), assuming flat $92,000 usage, an ideally sized commitment and no discount on the new type. This is not a reason by itself to stop the move.

Do not try a short top-up to cover April to July. The shortest term is 12 months.

### What would change this

- **The move is cancelled or shrinks.** A larger commitment could make sense, added after the evidence is in. $60,000 would still be more than $92,000 of usage needs ($50,600 at the three-year rate).
- **A commitment can cover the new processor type.** The sizes should be recalculated on total usage. No such term has been supplied.
- **The offer after 31 March.** The same rates have been offered for four years, so the date should not push you to a bigger amount. That history does not guarantee the rates will stay.

### What this rests on

Only the supplied figures and terms were examined, with hand calculations; no prices or terms were added and future money was not discounted. Only the lowest, highest and recent three-month average usage were available, so trend and seasonality are unknown. The calculations assume a 1 April start.

The review record below holds the evidence, the decision gates and the disposition of each finding.

---

## Review Record

### 1. Verdict & Scope

**Verdict:** reject $60,000 for three years; default one-year $25,056; three-year $19,140 only on confirmed persistence.

- **Mode:** A, relayed isolated workers. Strategy mode, focused review, adoption stage.
- **Roster:** Larrynator, Curlytron, Moebot. No contribution missing. Shempomatic not added: the question is whether and how to buy under given terms.
- **Model-family mix:** not recorded. Agreement is not treated as independent corroboration.
- **Artifact:** task.md (today 10 March). Anchors: lines 7, 11-16, 20-23.
- **Phases:** 1A, 1B, adjudication and lock, 2. Phase 3 not run: no trigger.
- **Evidence scope:** Source-Checked against task.md; arithmetic recalculated at adjudication. No check against real usage data, engineering or the provider. All gates are Proposed.

### 2. Prioritized Action Plan

| ID / Priority | Core synthesis | Action | Evidence | Confidence / Dissent |
| --- | --- | --- | --- | --- |
| F-01 / P0 | $60k overstates saving, exceeds observed usage | Reject | Observed, Source-Checked | High |
| F-02 / P0 | After move, $96.8k against $92k | Reject | Inferred, Source-Checked | High arithmetic, Medium timing |
| F-05 / P1 | Three years needs lasting usage | Gate G1 | Inferred, Source-Checked | Medium |
| F-06 / P1 | Size to surviving floor | $25,056 default | Inferred, Source-Checked | Medium; see section 4 |
| F-03 / P1 | Base is a high-side average | Get monthly data | Observed, Source-Checked | High |
| F-04 / P1 | $2.16M obligation unstated | State exposure | Observed, Source-Checked | High |
| F-07 / P1 | Waiting forgoes savings | Sign floor by 31 March | Inferred, Source-Checked | Medium |
| F-13 / P1 | Finance case omits engineering plan | Named owner | Inferred, Source-Checked | Medium |
| F-14 / P1 | Move forgoes eligible discount | Question engineering and provider | Inferred, Source-Checked | Medium; upper bound |
| F-15 / P1 | $60k rewards delaying the move | Reject | Inferred, Source-Checked | High arithmetic |

### 3. Decision Gates & First Strike

The consolidated gates below had no persona review as a set. All are Proposed and unexecuted.

| Gate | Holds | Method and acceptance | If it fails | Findings |
| --- | --- | --- | --- | --- |
| G0 | $60k signature | Requirement: eligible usage must support $109,091 coverage. It does not. | Stays rejected | F-01, F-02, F-04, F-15 |
| G1 | Three-year $19,140 | Written engineering confirmation: at least $34,800 on current type, about 28 months or more | Use one-year | F-05, F-10, F-17 |
| G2 | One-year $25,056 | No known reason for eligible usage below $34,800 within about nine months | Sign nothing until resolved | F-06, F-10 |
| G3 | Default size | Approver accepts a possible $3,856 loss month | Size at $15,264 | F-03, F-06 |
| G4 | Any later addition | Post-move monthly data; provider terms; utilisation rule; owner and engineering sign-off | Add nothing | F-03, F-06, F-13, F-16 |

The 28-month threshold is a provisional margin; the approver can set it. The workload list is supporting evidence for G1 and G2, not a veto.

**Later Hardening:** ask about new-type discounts (F-12); review F-14 with the move's benefits; monthly utilisation review.

**First Strike:** send engineering the G1 and G2 questions now. The answers choose between a three-year term, a one-year term and waiting, and cost little to get.

### 4. Evidence, Mechanisms & Adjudications

**Model.** Commitment C buys C/(1-d) of on-demand usage. Monthly bill for eligible usage U is C + max(0, U - C/(1-d)).

- $60,000/0.55 = $109,091. After the move at $92,000: eligible $55,200, bill $60,000 + $36,800 = $96,800. The $60k commitment loses money whenever eligible usage is below $60,000, a move share above 34.8% at $92,000 total.
- Term illustration: 4 x $32,000 - 32 x $4,800 = -$25,600.
- Floor: 0.6 x $58,000 = $34,800. Three-year C = 0.55 x that = $19,140; one-year C = 0.72 x that = $25,056.
- Break-even against on demand if usage stops: 19.8 months (three-year), 8.6 (one-year). Against one-year renewals: 24 months (third year renewed blind), about 26.5 (renewal decided knowing the stop date), 27.5 (ignoring 12-month granularity).
- Harsh month: $58,000 - $36,800 = $21,200. $19,140 still beats on demand by $2,060; $25,056 loses $3,856.
- In a repeat $58,000 month with no other fall, $25,056 loses only if more than 56.8% of usage has moved.

**Proposal check.** The requirement is a lower bill, not a high discount rate. A fixed commitment trades price for rigidity, so it should cover only usage that will persist. Finance signs; engineering owns the usage plan; one named owner holds sizing. DRY is not material.

**Rulings after 1B**, accepted by all three in Phase 2:

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| A1 | $19,140 is not a safe floor | Accepted: lower-risk, under two assumptions |
| A2 | $30k is not a supported upper size | Accepted: flat-$92k illustration only |
| A3 | Utilisation rule compares only with on demand | Accepted |
| A4 | A one-year layer does not suit the volatile slice | Accepted |
| A5 | 20 and 27.5 month thresholds | Revised: 24 to 27.5 range |
| A6 | Floor depends on which workloads move | Accepted |
| A7 | Narrow F-14 | Revised: upper bound, not additive to F-02 |
| A8 | Incentive holds only below coverage | Accepted |
| A9 | Under-committing is only partly correctable | Accepted |
| A10 | Workload ordering should not drive signing | Accepted |

**Rulings after the lock** (not returned to the workers):

- Workload list: Curlytron and Larrynator made it part of the three-year condition; Moebot held it should not veto or stall the floor. Ruled for Moebot: supporting evidence. The harsh-month arithmetic shows $19,140 still beats on demand even then.
- Renewal-aware crossover: 26.5 (Larrynator) replaces 26.6.
- N2 registered as F-17, Accepted on re-reading task.md:16.

**Positions on the lock.** All three reject $60k, prefer one-year $25,056 by default, three-year $19,140 only on confirmed persistence, and no mix at first signature. Differences: Larrynator alone attached the nine-month proviso (G2); Moebot alone offered $15,264 for an approver who accepts no loss month (G3). Neither wording was put to the others.

**Alternatives.** A one-year and three-year mix was not selected for the first signature. "Nothing yet" was rejected as a general default because it forgoes savings; it remains the outcome if G2 fails.

### 5. Finding Dispositions & Coverage

All anchors below were re-read; support is Source-Checked.

| ID | Mechanism | Adjudication | Disposition |
| --- | --- | --- | --- |
| F-01 | Overstated saving, excess coverage | Accepted | Action planned |
| F-02 | Post-move loss | Accepted | Action planned |
| F-03 | Unsupported usage base | Accepted | Action planned |
| F-04 | Unstated, irreducible obligation | Accepted | Action planned |
| F-05 | Three-year persistence risk | Revised (A5; 26.5) | Action planned |
| F-06 | Sizing to surviving usage | Revised (A1-A3, A9) | Action planned |
| F-07 | Cost of waiting, deadline pressure | Accepted | Action planned |
| F-08 | One-year or mix flexibility | Revised (A4) | Action planned |
| F-09 | No short top-up | Accepted | Action planned |
| F-10 | Move share and date uncertain | Accepted | Unresolved (G1, G2) |
| F-11 | Choose which workloads move first | Revised (A10) | Deferred; no basis to reorder shown |
| F-12 | No new-type discount supplied | Accepted | Action planned |
| F-13 | Ownership and engineering sign-off | Accepted | Action planned |
| F-14 | Discount forgone by moving | Revised (A7) | Action planned |
| F-15 | Incentive to delay the move (parent F-02) | Accepted (limited per A8) | Action planned |
| F-16 | Later-addition terms unknown | Accepted | Action planned |
| F-17 | One-year floor delays three-year switch | Accepted | Action planned |

**Coverage:** all of task.md; commitment arithmetic at low, average and high usage; post-move bill; term break-even; term choice; deadline. Excluded: cash-flow discounting, unsupplied prices and terms, external sources, code.

### 6. Unresolved Disagreements & Remaining Blind Spots

- The workload-list disagreement is ruled above; the workers did not see the ruling.
- Unknown: monthly series and cause of the $58,000 low; further migration beyond 40%; pace of the move; temporary dual running during cut-over; new-type discounts; later-addition terms; whether the offer renews after 31 March.
- The floor rests on an even 40% share and no downward trend; neither is tested.
- Shared model-family limitations cannot be ruled out.
