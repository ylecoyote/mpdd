# Decision Brief

## Recommendation

Do not sign $60,000 a month for three years. Before 31 March, sign a much smaller amount that covers about $34,800 a month of usage at on-demand prices: **$25,056 a month for one year** by default, or **$19,140 a month for three years** only if engineering confirms in writing that at least that much usage will stay on the current processor type for at least 28 months. Add more later, from actual usage after the move.

## What decides it

| Problem | What it causes | How it is known |
|---|---|---|
| $60,000 at 45% off buys $109,091 of on-demand usage, more than any month in the last year ($97,000 at most) | At $92,000 the saving is $32,000 a month, not $41,400, so about $1.15 million over three years, not $1.5 million, even with no move. In a $58,000 month it loses $2,000. | Calculated from the given terms |
| The planned move takes about 40% of usage to a processor the commitment does not cover | At $92,000 total, the bill becomes $96,800 against $92,000 with no commitment: a $4,800 monthly loss. Over three years the result is about $25,600 worse than no commitment. | Calculated. The three-year figure assumes an April start, the whole move done on 1 August and flat usage. A slower move loses less. |
| A commitment can be added to, but the terms give no way to reduce it | $60,000 for 36 months is $2,160,000 payable whether used or not | Given in the task and calculated |
| Nobody has said how long the remaining usage will stay | A three-year term beats renewing one-year terms only if the usage lasts more than about 24 to 27.5 months | Unknown; the range is calculated |
| $92,000 is a three-month average near the top of a $58,000 to $97,000 range | Sizing on it risks paying for unused commitment | Given in the task |

The amount of $34,800 is 60% of the lowest month ($58,000). It is a lower-risk size, not a guaranteed floor: it assumes the 40% move applies evenly to a low month and that usage is not trending down.

| Option | Saving per month if at least $34,800 stays | Total fixed payment | Months of full use to beat on-demand |
|---|---|---|---|
| One year, $25,056 (28% off) | $9,744 | $300,672 | 8.6 |
| Three years, $19,140 (45% off) | $15,660 | $689,040 | 19.8 |

The default gives up $5,916 a month (about $71,000 in the first year) in exchange for not being locked in. If usage on the current type stopped after 12 months, the three-year option would end $271,440 worse than on-demand, and the one-year option $116,928 better.

## What to do

**Before signing**

1. Tell finance that the $60,000 three-year proposal is declined.
2. Get the 12 monthly on-demand figures and check whether usage is trending down.
3. Ask engineering this, in writing, with an answer by about 24 March (a suggested date): "Will at least $34,800 a month of on-demand usage stay on the current processor type for at least 28 months, and which workloads are moving?"
4. Ask engineering whether anything would take current-type usage below $34,800 in the next 9 months.
5. Get the provider's written confirmation of the rate, amount, term and start date for the option you will sign.
6. Name one person to own the commitment size, with engineering sign-off.

**Choose**

| Result of steps 2 to 4 | What to sign |
|---|---|
| Engineering confirms $34,800 for 28 months or more, with no downward trend | $19,140 a month, three years |
| No answer, or an answer covering less than 28 months, with no known drop | $25,056 a month, one year |
| A drop below $34,800 within about 9 months is known | Not $25,056. Set the one-year amount at 72% of the lower expected usage, or wait until it is resolved. |
| Usage is trending down | Redo the size from the lower level: take 60% of the expected low month, then multiply by 72% (one year) or 55% (three years) |

A missing list of workloads alone should not block the three-year option if engineering firmly confirms the $34,800 for 28 months.

**Sign**

7. State the total fixed payment in the approval request ($300,672 or $689,040).
8. Sign the chosen option by 31 March.

| Stage | Must be true first | How to undo |
|---|---|---|
| One-year signature | Steps 2 to 6 done, no known drop below $34,800 | No way given in the terms; it ends after 12 months |
| Three-year signature | The above, plus engineering's 28-month confirmation | No way given in the terms |
| Any later addition | Post-move monthly data, and the provider's terms for additions | No way given in the terms |

Waiting for the move to finish is not a free option: each month without the one-year amount gives up $9,744.

**Later**

- Ask the provider what rate, term and start date apply to an added commitment.
- Ask the provider whether any discount applies to the new processor type.
- Ask engineering what the move gains. It costs about the same on-demand, and it can remove up to $16,560 a month of possible three-year discount ($10,304 one-year). That is an upper limit at flat $92,000 usage, not a reason by itself to stop the move.
- After the move settles, add commitment from actual monthly usage. An extra dollar pays off against on-demand only if it would be used in more than 55% of months (three-year) or 72% (one-year).
- Check each month how much of the commitment was used.

## What would change this

- **The move is cancelled or much smaller.** A larger commitment could then pay, but set it from monthly data. Even flat $92,000 usage needs only $50,600 a month on three years.
- **You will not accept a loss in any month.** In a severe case (a $58,000 month with $36,800 moved out), $25,056 loses $3,856 that month. A one-year amount of $15,264 avoids this, and saves $5,936 a month when fully used.
- **The provider offers cover for the new processor type.** Redo the sizing.

The same discounts have been offered for four years, so 31 March should not push you to a bigger amount. That history does not guarantee future rates.

## What this rests on

Only the figures and terms in the task were used, with hand-checked arithmetic. No invoices, monthly data, engineering plan or provider contract were seen, and future payments were not discounted for the time value of money.

*The review record below adds the evidence, the adjudications and the full list of findings, including lower-priority items.*

# Review Record

## 1. Verdict and scope

Reject $60,000 x 36 months; sign a floor-sized tranche, one-year by default, three-year only on a confirmed 28-month persistence.

- Mode A, isolated workers with relayed packets. Active: Larrynator, Curlytron, Moebot. Shempomatic not added: the question is which purchase to make under given terms, not a zero-based design. None missing.
- Model family: not reported to the orchestrator; treat as possibly shared. Agreement is not independent verification.
- Artifact: task.md (dated 10 March), Strategy mode, focused review, adoption stage.
- Phases run: 1A, 1B, 2. No 1C (no Shempomatic). Phase 3 not triggered: not a code or security review, no three-round request, no greenfield alternative. The P0 items are defects of the proposal, removed by rejecting it.
- Evidence scope: Source-Checked against task.md and arithmetic recalculated. No remediation is Verified; all actions are Proposed.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Evidence | Confidence / Position |
|---|---|---|---|---|
| F-01 / P0 / 1A | $60k covers $109,091; saving overstated | Reject proposal | Observed; Source-Checked | High; all three |
| F-02 / P0 / 1A | Post-move loss $4,800 monthly | Reject; size on remaining usage | Inferred; Source-Checked | High arithmetic, medium timing |
| F-03 / P1 / 1A | $92k base unsupported | Pull monthly series | Observed; Source-Checked | High |
| F-04 / P1 / 1A | Fixed $2.16M; no reduction | State obligation at approval | Observed; Source-Checked | High |
| F-05 / P1 / 1A | Term depends on persistence | Gate G1 | Inferred; Source-Checked | Medium |
| F-06 / P1 / 1A | Floor-sized first tranche | $25,056 or $19,140 | Inferred; Source-Checked | Medium |
| F-07 / P1 / 1A | Waiting forgoes savings | Sign floor by 31 March | Inferred; Source-Checked | Medium |
| F-13 / P1 / 1A | Finance case omits engineering | Named owner, engineering sign-off | Inferred; Source-Checked | Medium |
| F-14 / P1 / 1A | Move removes discount eligibility | Question to engineering, provider | Inferred; Source-Checked | Medium; narrowed by all three |
| F-15 / P1 / 1B | Oversize rewards delaying the move | Keep coverage below persisting usage | Inferred; Source-Checked | High arithmetic |
| F-08 / P2 / 1A | Mix trades discount for flexibility | No mix at first signature | Inferred; Source-Checked | Medium |
| F-09 / P2 / 1A | No short pre-August top-up | Do not add one | Inferred; Source-Checked | High |
| F-10 / P2 / 1A | Move share and date uncertain | Review monthly; add later | Assumed; Source-Checked | Medium |
| F-11 / P2 / 1A | Move order could keep floor high | Not a decision basis | Assumed; Unreviewed | Low-medium |
| F-12 / P2 / 1A | No new-type discount supplied | Ask provider | Observed; Source-Checked | High on absence |
| F-16 / P2 / 1B | Addition terms unknown | Ask before adding | Observed; Source-Checked | High |
| F-17 / P2 / 2 | One-year floor delays three-year rate | Seek engineering answer before 31 March | Inferred; Source-Checked | Medium |

Material dissent (conditions for three years): Larrynator and Curlytron listed the moving-workload list as part of the condition. Moebot held that the list only refines the size and must not veto. Ruled for Moebot: the condition is persistence of $34,800; the list is supporting evidence, since a $19,140 commitment still beats on-demand down to $19,140 of eligible usage.

## 3. Decision Gates and First Strike

All gates are Proposed and unexecuted. The persistence and default gates were reviewed by all three in Phase 2; G2, G4 and G5 are assembled by the orchestrator from findings and had no separate persona review. These are requirement and business gates; no empirical matrix applies.

| Gate | Claim / decision | Method | Accept if | If it fails | Traces |
|---|---|---|---|---|---|
| G1 | Three-year term | Engineering's written answer | $34,800/month stays at least 28 months | One-year default | F-05, F-17 |
| G2 | Floor size | 12 monthly figures | No downward trend | Resize: 0.6 x expected low x (1-d) | F-03, F-06 |
| G3 | One-year default | Engineering check | No known drop below $34,800 within about 9 months | Smaller amount or wait | F-06, F-10 |
| G4 | Coverage C/(1-d) | Arithmetic on signed amount | Coverage does not exceed expected persisting usage | Reduce amount before signing | F-01, F-02, F-15 |
| G5 | Approval and terms | Provider confirmation, approval paper | Terms match task.md; total obligation stated; owner named | Do not sign | F-04, F-13 |
| G6 | Later additions | Provider terms, post-move data | Terms known; usage above new coverage in >55% (3-year) or >72% (1-year) of months | No addition | F-16, F-06 |

Expected decision value: G1 decides a $5,916 monthly difference against a fixed exposure of $689,040 versus $300,672. The 28 months and 24 March dates are chosen margins, not supplied figures. The 9-month window is rounded from the 8.6-month break-even.

**Later hardening (non-blocking):** monthly utilisation review; new-type discount question; engineering's reasons for the move.

**First Strike:** send engineering the G1 question today. It is the one unsupplied fact that changes the term, and there are three weeks until 31 March.

## 4. Evidence, mechanisms and adjudications

**Model (task.md:11-13).** C = monthly commitment, d = discount, U = eligible usage at on-demand prices. Coverage = C/(1-d). Bill = C + max(0, U - coverage). Saving = U - bill.

| Commitment | U = $92,000 | $55,200 | $34,800 | $21,200 |
|---|---|---|---|---|
| $60,000, 3-year | +32,000 | -4,800 | -25,200 | -38,800 |
| $19,140, 3-year | +15,660 | +15,660 | +15,660 | +2,060 |
| $25,056, 1-year | +9,744 | +9,744 | +9,744 | -3,856 |

Figures are monthly dollars against on-demand. $55,200 = 60% of $92,000. $34,800 = 60% of $58,000. $21,200 = $58,000 - $36,800.

- **F-01:** $41,400 = 0.45 x 92,000 would require C = $50,600 and U = $92,000 every month.
- **F-02:** bill $60,000 + $36,800 = $96,800. Term: 4 x 32,000 - 32 x 4,800 = -$25,600. Post-move total usage must reach $100,000 to break even. At $92,000 total, a moved share above 34.8% removes all saving.
- **F-05:** for the $19,140 floor, against on-demand break-even is 19.8 months (one-year 8.6). Against one-year renewals, with usage stopping abruptly: 24 months if the third year is renewed blind, about 26.5 if renewal is decided knowing the stop date, 27.5 ignoring 12-month granularity. Assumes today's one-year rate renews.
- **F-14:** 0.45 x 36,800 = $16,560 (one-year 0.28 x 36,800 = $10,304). Ceiling against an ideally sized no-move plan; not additive to F-02.

**Principle check.** The requirement is a lower bill, not a large discount rate. A fixed commitment trades price for rigidity, so it should cover only usage that will persist. Finance signs; engineering owns the usage plan; one named owner holds sizing. No DRY issue.

**Rulings on challenges** (before the lock, after re-reading task.md:7, 11-16, 20-23):

| # | Challenge | Ruling |
|---|---|---|
| A1 | $19,140 floor is not "safe" | Accepted: lower-risk, two assumptions |
| A2 | ~$30,000 is not a first tranche or ceiling | Accepted; its author narrowed it |
| A3 | 55%/72% rule tests only against on-demand | Accepted |
| A4 | Mix's one-year layer should not be the volatile slice | Accepted |
| A5 | Break-even of 20 or 27.5 months as the term gate | Revised: range 24 to 27.5 against renewals |
| A6 | Floor depends on which workloads move | Accepted (later weighting ruled above) |
| A7 | F-14 overstates if unqualified | Revised: upper bound, a question |
| A8 | Incentive applies only below coverage | Accepted |
| A9 | Under-committing is only partly correctable | Accepted |
| A10 | Workload ordering should not drive signing | Accepted |

All three accepted A1 to A10 in Phase 2 (one arithmetic note: 26.5, not 26.6, adopted).

**Lock (one issue):** what to sign before 31 March when persistence, workload mix and monthly series are unknown. Outcome: all three reached the same default (one-year, $25,056), the same three-year amount ($19,140) and persistence threshold (28 months), and no mix at first signature. Rejected alternatives: $60,000 three-year; $60,000 one-year (same post-move loss); about $30,000 as a first tranche; signing nothing until after the move.

## 5. Finding dispositions and coverage

| ID | Adjudication | Disposition | Origin aliases / history |
|---|---|---|---|
| F-01 | Accepted | Action planned | L1, C1, M2 |
| F-02 | Accepted | Action planned | L2, C2, M1 |
| F-03 | Accepted | Action planned | L4, C7, M4 |
| F-04 | Accepted | Action planned | L5, C8, M2 |
| F-05 | Revised (A5) | Action planned | L6, C4, M3 |
| F-06 | Revised (A1-A3) | Action planned | L3, C3, M5; ~$30k withdrawn as first size |
| F-07 | Accepted | Action planned | L9, C6, M6, M7 |
| F-08 | Revised (A4) | Action planned | L7, M8 |
| F-09 | Accepted | Action planned | L8, C3 |
| F-10 | Accepted | Deferred to monthly review | L10, M9 |
| F-11 | Revised (A10) | Deferred | C5 |
| F-12 | Accepted | Action planned | C9, M10 |
| F-13 | Accepted | Action planned | M11 |
| F-14 | Revised (A7) | Action planned | Raised by orchestrator |
| F-15 (parent F-02) | Revised (A8) | Action planned | Moebot N1; Curlytron C2 |
| F-16 | Accepted | Action planned | Larrynator L11 |
| F-17 | Accepted | Action planned | Moebot N2 (Phase 2), not cross-examined |

Priorities were assigned at registration and not changed.

Coverage: all of task.md inspected. Checked: saving claim, migration effect, sizing, term break-even, deadline. Excluded: prices or terms not supplied, discounting, external sources, any code.

## 6. Unresolved disagreements and remaining blind spots

- No open disagreement on the recommendation. The weighting of the workload list is ruled in section 2.
- Unknown: how long usage persists; monthly series and trend; how fast the move runs; whether more than 40% will move; terms for additions; whether the quote covers the one-year option or when a commitment starts.
- The workers may share a model family, so shared blind spots are possible.
