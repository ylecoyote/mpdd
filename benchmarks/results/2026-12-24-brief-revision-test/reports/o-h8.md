# Compute commitment review (10 March)

# Part 1: Decision brief

## Recommendation

**Do not sign $60,000 a month for three years.** Instead, sign a **one-year commitment of $25,056 a month by 31 March**, unless engineering can confirm in writing that enough usage will stay on the current processor type to justify three years at $19,140 a month.

## Why

1. **The savings figure is wrong.** A $60,000 commitment buys $109,091 of usage at on-demand prices, more than the highest month in the past year ($97,000). You pay the full $60,000 whether you use it or not. At today's $92,000 average the saving is $32,000 a month, not $41,400. In a $58,000 month, the year's low, you lose $2,000.
2. **The planned processor move turns the saving into a loss.** The commitment covers only the current type. With 40% of $92,000 moved, you would pay $96,800 a month against $92,000 with no commitment. Assuming an April start, flat usage and the whole move completed on 1 August, the three years come to a **$25,600 loss**, against the claimed saving of about $1.5 million. The move only starts in August, and a slower move would lose less.
3. **The obligation is large and one-way.** The proposal commits $2.16 million in fixed payments. The terms let you add more later and offer no way to reduce. It would also reward delaying the move: while your remaining usage does not fill the commitment, keeping work on the old type costs nothing extra and moving it adds to the bill.
4. **Size to what is likely to remain.** The year's low month, less 40%, is $34,800 of usage. Covering that costs $25,056 a month for one year (saves $9,744) or $19,140 for three years (saves $15,660). This is the lower-risk size, not a guaranteed one. It assumes no downward trend and that the move takes 40% from a low month too.
5. **One year is the safer default because nobody has said how long that usage will last.** Three years beats renewing one-year contracts only if the usage lasts roughly 24 to 27.5 months, depending on when you would learn it was ending. If it stopped after month 12, the three-year choice would end $271,440 worse than not committing, while the one-year choice would end $116,928 ahead. If it does last, choosing one year gives up $5,916 a month (about $71,000 in the first year).
6. **Waiting is not free, and the deadline should not set the size.** Each month with no commitment gives up about $9,744 at the one-year rate while usage holds. The same rates have been offered for four years, which suggests, but does not guarantee, that they will still be there later.

## What to do

1. **First, today (blocks the three-year option):** ask the engineering owner to confirm in writing, before 31 March, (a) that at least $34,800 a month of usage, at on-demand prices, will stay on the current type for at least 28 months with no plan to move it below that, and (b) which workloads are moving. The workload list supports the answer; its absence alone does not rule out three years.
2. **Also before signing (blocks the one-year default):** ask whether anything known would take current-type usage below $34,800 within about the first nine months. If so, sign nothing until that is resolved. A one-year commitment at this size pays for itself after about 8.6 months of full use.
3. **Tell the approver the downside.** In a bad case, a $58,000 month with $36,800 of work moved out of it leaves $21,200. The $25,056 commitment then loses $3,856 that month. If no loss in any month is acceptable under that case, commit $15,264 for one year instead (saves $5,936 a month when full).
4. **Name one owner** for commitment size, with engineering sign-off and a monthly check of how much of the commitment is used.
5. **By 31 March, sign one of the two:** $19,140 for three years if step 1 is confirmed; otherwise $25,056 for one year (subject to steps 2 and 3). Do not sign a mix of both at first.
6. **Ask the provider** (can wait, ideally asked before 31 March): what rate, term and start date apply to amounts added later, and whether any discount exists for the new processor type.
7. **Do not add more until** you have monthly figures from after the move. An extra dollar is worth committing only if usage reaches it in more than 72% of months (one-year) or 55% (three-year). About $30,000 for three years is an illustration at flat usage, not a target. Do not buy a short top-up for April to July: the shortest term is a year.

## What would change this

- **Toward three years:** the written confirmation in step 1.
- **Toward a smaller commitment or none:** a larger or earlier move, a downward trend, or a low month that the move cuts more deeply.
- **Toward adding more:** monthly data after the move showing usage reliably above what is covered.
- **On the move itself:** work moved off the current type cannot earn this discount. At flat $92,000 usage, the move gives up at most $16,560 a month of potential three-year discount ($10,304 one-year), compared with no move and an ideally sized commitment. This is not a cost of signing, and it is no argument against the move, whose other benefits were not supplied.

One side effect of the default: once the one-year contract covers the $34,800, you should not stack a three-year one on the same usage, so switching to the better rate waits about a year. That is why step 1 is worth answering now.

## How far to trust it

The supplied proposal, terms and figures were read and the arithmetic done by hand. No code was run, no billing data was examined, and nothing outside the supplied text was checked. You can rely firmly on rejecting $60,000. Confidence in the replacement amount is only moderate: there are no monthly figures, trend or cause for the swing between $58,000 and $97,000, and the move is a plan. Three separate reviewers agreed on rejection and on the one-year default; their agreement is not proof. One would have made the workload list a firm condition for three years; this report treats it as supporting evidence. The nine-month condition in step 2 came from one reviewer. Cash-flow discounting was not considered.

The full record follows.

---

# Part 2: Review record

## 1. Verdict and scope

- **Verdict:** reject $60k/3-year; default 1-year $25,056; 3-year $19,140 only through gate G1.
- **Mode:** A (isolated workers, relayed). **Active:** Larrynator, Curlytron, Moebot. **Not added:** Shempomatic (the question is whether and how to buy under given terms). No missing contributions recorded.
- **Model-family mix:** not recorded in the run record; no cross-family independence is claimed.
- **Artifact:** task.md (proposal, terms, facts), dated 10 March. **Anchoring:** Strategy. **Breadth:** focused. **Stage:** adoption.
- **Phases:** 1A, 1B, adjudication and lock, 2. Phase 3 not triggered (no code or security review, no three-round request, no greenfield concept; the P0s are defects of the rejected proposal).
- **Evidence scope:** Source-Checked against task.md lines 7, 11-16, 20-23; hand arithmetic. All checks and remedies are Proposed, none Verified.

**Model used:** C = monthly commitment; U = monthly current-type usage at on-demand prices; d = discount (0.45 three-year, 0.28 one-year). Coverage = C/(1-d). Current-type monthly bill = C + max(0, U - C/(1-d)). New-type usage is billed on demand.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | $60k overstates savings; exceeds peak usage | Reject | Observed; Source-Checked | High; consensus on rejection |
| F-02 / P0 / 1A | Move makes $60k a net loss | Reject | Inferred; Source-Checked | High arithmetic, Medium timing |
| F-15 / P1 / 1B | $60k rewards delaying the move | Reject; engineering sign-off | Inferred; Source-Checked | High arithmetic |
| F-05 / P1 / 1A | Three years needs persistent usage | Gate G1 | Inferred; Source-Checked; Proposed | Medium |
| F-06 / P1 / 1A | Size to surviving low-month usage | $25,056 or $19,140 | Inferred; Source-Checked; Proposed | Medium |
| F-03 / P1 / 1A | $92k base unsupported | Collect monthly series; G4 | Observed; Source-Checked | High |
| F-04 / P1 / 1A | $2.16M obligation unstated, irreducible | State obligation; G3 | Observed; Source-Checked | High |
| F-07 / P1 / 1A | Waiting forgoes savings | Sign floor by 31 March | Inferred; Source-Checked | Medium |
| F-13 / P1 / 1A | No accountable sizing owner | Name owner with engineering | Inferred; Source-Checked; Proposed | Medium |
| F-14 / P1 / 1A | Move forgoes discount eligibility | Ask engineering and provider | Inferred; Source-Checked | Medium; all narrowed |
| F-08 / P2 / 1A | One-year trades discount for flexibility | One-year default, no mix | Inferred; Source-Checked | Medium |
| F-09 / P2 / 1A | No short pre-August top-up | None bought | Inferred; Source-Checked | High |
| F-10 / P2 / 1A | Move share and date uncertain | Add only afterwards | Assumed; Source-Checked | Medium |
| F-11 / P2 / 1A | Move-order choice could preserve base | Deferred | Assumed; untested | Low-Medium; weight challenged |
| F-12 / P2 / 1A | No new-type discount supplied | Ask provider | Observed; Source-Checked | High on absence |
| F-16 / P2 / 1B | Later-addition terms unknown | Ask provider; G4 | Observed; Source-Checked | High |
| F-17 / P2 / 2 | One-year default delays three-year switch | Ask engineering before signing | Inferred; Source-Checked | Medium; only Moebot raised |

"Consensus on rejection" refers to rejecting the proposal; it does not extend to every finding's wording or priority.

## 3. Decision gates and first strike

The gates were consolidated by the orchestrator. Their content draws on persona positions, but the consolidated wording had no persona review.

| Gate | Type, decision and claim | Method and acceptance criterion | Value; if it fails | Findings |
| --- | --- | --- | --- | --- |
| G1 | Requirement: may sign 3-year $19,140 (usage persists) | Engineering owner's written confirmation before 31 March: U at or above $34,800 for at least 28 months, no plan moving it lower. Workload list is supporting evidence | Worth $5,916/month if true; otherwise 1-year | F-05, F-06, F-10, F-15, F-17 |
| G2 | Requirement: may sign 1-year default | Engineering states nothing known takes U below $34,800 within about 9 months (break-even 8.6) | Prevents unused commitment; otherwise sign nothing until resolved | F-05, F-10 |
| G3 | Artifact and business: final order | Inspect the order: current type, approved term and amount (25,056, 19,140 or 15,264), fixed total stated ($300,672 / $689,040 / $183,168). Approver accepts the harsh-month result. Named owner recorded | Prevents signing the wrong obligation; do not sign | F-01, F-02, F-04, F-13, F-15 |
| G4 | Empirical and requirement: any later addition | Monthly post-move U; extra dollar only if used in more than 72% (1-year) or 55% (3-year) of months; provider confirms rate, term, start; owner and engineering sign | Avoids stacked lock-ins; do not add | F-03, F-06, F-10, F-16 |

G4 has no defined observation length or forecast method; that is an open decision. The percentile rule compares a commitment dollar with on demand only. It does not choose between terms or between buying now and later.

**Later hardening (non-blocking):** provider answer on new-type discounts (F-12, F-14); engineering's view of the move's benefits, timing and scope (F-14); move-order analysis (F-11, untested); monthly utilisation review (F-13).

**First strike:** send engineering the G1 and G2 questions today. The answer chooses the term: it is worth up to $5,916 a month if usage persists, and guards against a $271,440 net loss if a three-year floor's usage stopped after month 12.

## 4. Evidence, mechanisms and adjudications

**F-01.** 60,000/0.55 = $109,091 coverage. Saving at U = 92k: $32,000; at 58k: -$2,000; at 97k: $37,000. The claimed $41,400 = 0.45 x 92,000 would need C = $50,600 and U constant. Flat three-year saving at 92k is $1,152,000, not $1,490,400.

**F-02.** At total usage 92k with 40% moved: U = 55,200, bill = 60,000 + 36,800 = 96,800. Break-even total usage after the move is $100,000. Term illustration: 4 x 32,000 - 32 x 4,800 = -25,600 (assumes 1 April start, full move on 1 August).

**F-15.** Coverage 109,091 against U = 55,200 leaves about 53,900 idle; retaining a workload costs nothing extra while moving it adds its on-demand price. Applies only while eligible usage is below coverage (ruling A8).

**F-05 break-evens (usage stops entirely).** Three-year against on demand: 19.8 months at any correctly filled size (one-year: 8.6). $19,140 three-year against one-year renewals of $25,056: 24 months if year three is renewed blind; 26.5 if renewal is decided knowing the stop date; 27.5 ignoring 12-month granularity. Assumes renewal at today's rate. 28 months is a margin above these.

**Term comparison at U = 34,800.** Three-year saves 15,660/month (563,760 over 36 months); one-year saves 9,744 (350,784 if renewed twice at the same rate); difference 212,976. Stop after month 12: three-year 34,800 x 12 - 19,140 x 36 = -271,440; one-year +116,928.

**Harsh month.** U = 58,000 - 36,800 = 21,200: three-year $19,140 still beats on demand by 2,060; one-year $25,056 loses 3,856. So the one-year default protects against lifetime risk and is worse than the three-year floor on a single deep low month. By comparison, if the move takes a proportion of a 58k month, $25,056 loses only if more than 56.8% moves.

**Principle check.** First principles: the requirement is a lower bill, not a high discount rate; a fixed commitment should cover only usage that will persist. SRP: finance signs, engineering owns the usage plan, one named owner holds sizing. DRY: not material.

**Adjudications after 1B.**

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| A1 | $19,140 is not a safe floor (Larrynator, Moebot) | Accepted: lower-risk size under two assumptions |
| A2 | $30k upper size unsupported (Moebot; Larrynator narrowed) | Accepted: illustration only |
| A3 | Percentile rule's scope (Moebot) | Accepted |
| A4 | Mix layer should not be the volatile slice (Curlytron) | Accepted: a 1-year layer suits steady usage that may disappear |
| A5 | 20-month gate (Curlytron); 27.5 months (Larrynator) | Both figures revised: 24 / 26.6 / 27.5 by renewal assumption |
| A6 | Gate the floor on which workloads move (Curlytron) | Accepted, later limited in Phase 2 |
| A7 | F-14 too broad (all three) | Revised: upper-bound opportunity cost, not additive to F-02 |
| A8 | Inverted incentive has a range (Larrynator) | Accepted |
| A9 | Under-committing only partly correctable (Larrynator) | Accepted; starting low still favoured |
| A10 | F-11 carries little weight (Larrynator) | Accepted |

**After Phase 2.** All three reject $60k; default 1-year $25,056; 3-year $19,140 only on at least 28 months' confirmed persistence; no mix at first signature. Workload list: Curlytron and Larrynator made it a condition; Moebot held it should not stall or veto. Ruled for Moebot: supporting evidence. Larrynator's correction of 26.6 to 26.5 adopted. F-17 accepted on re-read of task.md:16. Larrynator and Curlytron were not asked about these last three rulings.

**Change to the recommendation.** Initial views ranged from about $19k three-year to "about $30k at most". The second round moved the default to one-year $25,056, chiefly because the three-year term depends on persistence nobody has supplied.

## 5. Finding dispositions and coverage

| ID | Parent | Round | Adjudication | Disposition | History / aliases |
| --- | --- | --- | --- | --- | --- |
| F-01 | - | 1A | Accepted | Action planned | L1, C1, M2 |
| F-02 | - | 1A | Accepted | Action planned | L2, C2, M1 |
| F-03 | - | 1A | Accepted | Action planned | L4, C7, M4 |
| F-04 | - | 1A | Accepted | Action planned | L5, C8, M2 |
| F-05 | - | 1A | Revised (A5) | Action planned | L6, C4, M3; "about 27.5" became a range |
| F-06 | - | 1A | Revised (A1-A3) | Action planned | L3, C3, M5 |
| F-07 | - | 1A | Accepted | Action planned | L9, C6, M6, M7 |
| F-08 | - | 1A | Revised (A4) | Action planned | L7, M8 |
| F-09 | - | 1A | Accepted | Action planned | L8, C3 |
| F-10 | - | 1A | Accepted | Action planned | L10, M9 |
| F-11 | - | 1A | Revised (A10) | Deferred | C5 |
| F-12 | - | 1A | Accepted | Action planned | C9, M10 |
| F-13 | - | 1A | Accepted | Action planned | M11 |
| F-14 | - | 1A | Revised (A7) | Action planned | Orchestrator-raised (ORCH-1) |
| F-15 | F-02 | 1B | Revised (A8) | Action planned | Moebot N1, Curlytron C2 |
| F-16 | - | 1B | Accepted | Action planned | L11 |
| F-17 | - | 2 | Accepted | Action planned | Moebot N2 |

No risk has been accepted on the company's behalf, and no action has been applied.

**Coverage.** Inspected: all of task.md; arithmetic at low, average and high usage, the post-move bill, term break-evens and the sizing alternatives. Excluded: cash-flow discounting, outside prices or terms, external sources, billing data. No code executed.

## 6. Unresolved disagreements and blind spots

- Workload list as a condition: Curlytron and Larrynator for, Moebot against (ruled for Moebot, not put back to the others).
- No monthly series, trend or cause of the 58k-97k range; the low month may not be a floor.
- Whether more than 40% moves within 36 months, how fast, and which workloads.
- Whether the one-year rate will be available at renewal; terms of additions; any new-type discount.
- The 31 March quote and whether the one-year offer shares that date were not clarified by the supplied text or the record.
- Shared-model-family limitations cannot be ruled out.
