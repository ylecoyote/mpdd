# Review: Retiring version 1 of the API

## Part 1: Decision brief

### Recommendation

**Do not approve the plan as written.** Retiring version 1 is reasonable, but not on 30 June. Replace the plan with one that names a single firm stop date (1 December is proposed), gives notice the way the contracts require, deals with bulk export, the old mobile app and the unsupported runtime, and keeps a way back after shutoff. The 1 December date depends on the contracts reading as summarised and on all 19 receiving notice in time.

### Why

1. **It gives 29 days' notice where six months is promised.** 19 customers have contracts requiring six months' written notice before withdrawal. Notice received today (20 May) allows a stop from about 20 November; received 1 June, from about 1 December. We infer this is a breach; the contract wording has not been read. The planned 1 June email would also put the non-compliant date in writing.
2. **57 customers would have nowhere to go.** They use bulk export, version 2 lacks it, and there is no date for adding it. An error linking to the version 2 guide does not help them.
3. **The company's own app would be affected.** Releases before 4.2 call version 1, about 6% of active users have one, and they cannot be made to update. What those releases do when version 1 returns an error is unknown.
4. **The money argues the other way.** The 212 are 11% of API customers but 38% of revenue, about $155,800 a month, against a saving of $3,100 a month. Losing about 2% of their revenue would cancel the saving. This is revenue exposed, not a forecast of loss. "Version 2 has been out for a year" is availability, not notice.
5. **One switch and no way back.** Version 1 cannot be turned off for some customers only, and the servers are removed one day after shutoff. A problem found after that could not be undone quickly.
6. **A later date creates a security problem that must be decided openly.** The version 1 runtime gets no security fixes after 31 August. A 1 December stop means 91 days unpatched unless it is upgraded, and nobody has looked at whether it can be.

Also: the last email to all customers bounced for 31 of the 212, so email alone cannot be relied on. The other 193 version 1 customers would also get only 29 days.

### What to do

Steps 1 to 4 should be under way before a revised plan is approved, with a date that rests on them. Steps 5 to 11 must be settled before shutoff, and step 12 before servers are deleted. All dates below except 20 May, 31 August and the plan's own are proposals. None of the checks has been run.

**Before approving a revised plan**

1. **First, today:** have legal read the 19 contracts (notice form, recipient, period, and whether changed behaviour or missing export matters). Finish by 22 May. Do not send the 1 June draft.
2. **Send notice as soon as the wording is confirmed,** with one definite date, not "no earlier than". The 19 get it by the contractual method, with proof of receipt by 31 May. If any receipt is later than 1 June, or a contract counts differently, move the date and reissue it to everyone. If any notice cannot be proven, version 1 stays on; escalate within five working days.
3. **In the same round, tell the rest of the 212.** Send the date, the migration guide and a support contact. Tell bulk export users plainly that version 2 has no export today and that they will get an answer by 15 June; account owners call the largest first. Confirm by 3 June that each of the 212 is reached or has a named person following up. Customers not using version 1 get no shutdown notice unless a contract requires it.
4. **Name the people responsible:** one owner for the retirement, one each for the runtime, export and the app, and an executive for the decisions below.

**Before 31 August and before shutoff**

5. **Runtime:** study an upgrade and report by 10 June; unfinished counts as "no". A "yes" must include finishing and testing before 31 August. On "no" or a slip, an executive decides by 17 June between paid extended support (not known to exist) and a signed, dated period of running unpatched with extra controls. A missing signature is escalated; it does not permit an early shutoff.
6. **Only if the upgrade fails,** consider a filter admitting only known remaining callers. Build it only if callers can be identified as requests arrive, it can be live before 31 August, and it shuts out a worthwhile number. It does not patch anything, and a key embedded in the app could defeat it.
7. **Export:** by 1 June, check how often each of the 57 uses it. By 15 June, product names a replacement to be available by 1 September. On 1 September, record where each of the 57 stands; if the replacement is missing, an executive chooses an interim export off the old runtime, a later date, or accepting the loss.
8. **App:** find which calls old releases make and test what they do when version 1 errors or is unreachable. Add an update prompt if there is a way to. By 1 September, decide for each call: serve it another way, or accept the loss by name.
9. **Error response:** by 1 November, check that every version 1 route returns the intended error and that a person can follow the guide.
10. **Decide how errors will still be answered after servers are removed.** Stopped or deleted servers cannot return your error or record who is still calling.
11. **Go or no-go on 17 November:** remaining callers listed by name, support staffed, revenue at risk signed off. If export or app conditions are unmet and nobody decides, announce a 30-day extension and escalate; the unpatched period then needs a fresh signature.

**After shutoff**

12. **Turn version 1 off first; delete later.** Keep it restorable for at least 35 days, and longer if usage records show less frequent callers. Delete only when every attempted call has been reviewed. Rehearse a restore before shutoff. Any restart after 31 August brings back an unpatched system, so it needs a named approver and an end date.

Running version 1 from 1 July to 1 December forgoes about $15,500 of savings. Upgrade, export and app work are not costed. A few lower-priority follow-ups on future retirement policy are in the record.

### What would change this

- **Contracts:** an earlier valid notice, or waivers from all 19, could allow an earlier date. A stricter clause could push it past 1 December.
- **Partial waivers:** with one switch, these alone change nothing.
- **Export and app:** an earlier stop becomes practical only if both are also resolved.
- **Runtime:** a successful upgrade removes the unpatched period. If it is impossible and running unpatched is unacceptable, the company faces a direct conflict between the contracts and security that only extended support, waivers or other isolation could resolve.

### How far to trust it

This rests only on the plan and the facts supplied with it, which were read; nothing was run. Contracts, code, usage records and the app were not available. The rejection is firm on the supplied facts. The replacement dates and thresholds are much less certain. The three reviewers agreed on rejecting and on one firm date; they differed on smaller timings (30 November or 1 December; how long to wait before deleting; when the export fallback is decided). Their agreement is not independent proof. The point about servers being unable to answer after removal, and a few details of the tests, were added at the end and not reviewed by them.

*Details, evidence and tests are in the review record below.*

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** Do not approve as written.
- **Mode:** A, isolated workers, relayed. Active: Larrynator, Curlytron, Moebot. Shempomatic not added (approval review of a given plan). All 1A, 1B, 2 and 3 replies were received; 1C not applicable.
- **Model-family mix:** not recorded in the trace; no family diversity is claimed.
- **Artifact:** the plan and facts in `task.md`, dated 20 May. Anchoring: Hybrid. Decision stage: adoption.
- **Scope:** focused review of the supplied text. Evidence achieved: Requirements-Reviewed, with `task.md` anchors re-read at adjudication. All remediations and checks are Proposed; implementation unverified.
- **Phase 3** ran because P0 flaws remained.

### 2. Prioritized action plan

Basis: O = Observed, I = Inferred, A = Assumed. "O/I" means observed inputs, inferred consequence.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | 29 days' notice to 19 contract holders | Contractual notice, one date D | O/I; G1 | High; D differs slightly |
| F-02 / P0 / 1A | 57 export users lack replacement and date | Dated answer, checkpoint, fallback | O; G3 | High; checkpoint date disputed |
| F-04 / P0 / 1A | Old app releases call v1; no forced update | Disposition per call, tests | O; G6 | High on omission; impact unknown |
| F-03 / P1 / 1A | Fixes end 31 Aug; upgrade unassessed | Time-boxed study, executive fallback | O/I; G4 | High dates; feasibility unknown |
| F-05 / P1 / 1A | $155,800/month exposed versus $3,100 saved | Saving does not set date | O, calculated; G8 | High arithmetic; churn unknown |
| F-06 / P1 / 1A | Email-only notice; 31 bounced last time | Reconcile all 212, direct follow-up | O; G2 | High; revised to risk |
| F-07 / P1 / 1A | No per-customer switch | Gate only if upgrade fails | O; G5 | High gap; cost unknown |
| F-08 / P1 / 1A | Removal one day after shutoff | Disable first, delete later | O; G9 | High |
| F-09 / P1 / 1A | No exit criteria, tracking or owner | Owner, dated gates, go/no-go | O; G8 | Medium |
| F-13 / P1 / 1B | Other 193 also get 29 days | Same date D | O/I; G2 | Medium |
| F-14 / P1 / 1B | 1 June email states breaching date | Replace draft | I; G1 | Medium |
| F-16 / P1 / 2 | App credential may be shared or embedded | Check before any gate | A; G5 | Low; one raiser |
| F-17 / P1 / 2 | Dated notice without export answer prompts departures | Answer date, call largest first | I; G2, G3 | Medium |
| F-18 / P1 / synthesis | Removed servers cannot return errors or log | Choose what answers after removal | I; G10 | Medium; no persona review |
| F-10 / P2 / 1A | Error response and guide unchecked | Test every route | A; G7 | Low |
| F-11 / P2 / 1A | Migration and support capacity unstated | Staff support; ask large customers | A; G8 | Medium |
| F-12 / P2 / 1A | Wrong audience; app users unreached | Targeted messages, app prompt | I; G2, G6 | Low-Medium |
| F-15 / P2 / 1B | Restore after 31 Aug returns unpatched runtime | Named approver, end date | I; G9 | High |

### 3. Decision gates and first strike

**First strike (today, 20 May):** legal reads the 19 notice clauses. This fixes the date, the channel and the wording, and each day of delay can push the earliest compliant stop later, further into the unpatched period.

D is the stop date (proposed 1 December). D0 = max(1 December, latest proven receipt among the 19 + six calendar months, counted as each contract says), lowered only by signed waivers. All gates are **Proposed, unexecuted**. Failure of a gate holds the path named in "Decision".

| Gate (findings) | Decision | Method and acceptance | If it fails | Owner; latest answer |
| --- | --- | --- | --- | --- |
| G1 (F-01, F-14) | Value of D | Read clauses; 19/19 proof of receipt or waiver; no message says 30 June | Move D, or v1 stays on | Legal; 22 May, 31 May |
| G2 (F-06, F-12, F-13, F-17) | D credible for all | Reconcile 212 by identity; receipt or follow-up owner; none unaccounted | Fix contacts; owner rules on D | Account lead; 3 June |
| G3 (F-02, F-17) | Can the 57 move | 15 June named replacement; 1 Sep available and 57/57 dispositions | Interim export, new D, or signed loss | Product head; 15 June, 1 Sep |
| G4 (F-03) | Runtime after 31 Aug | Study says yes with test date before 31 Aug | Extended support or signed dated window | Engineering lead, executive; 10, 17 June |
| G5 (F-07, F-16) | Build gate? Only if G4 fails | Request-time identity, app authentication, admitted list below preset threshold, live by 31 Aug | Do not build; record exposure | Engineering lead; 17 June |
| G6 (F-04, F-12) | Old releases may lose v1 | Calls listed, matrix M passes, each call has disposition | Serve otherwise, new D, or signed loss | App owner; 1 Sep |
| G7 (F-10) | Release shutoff response | Every route: documented status and working link; one person follows guide | Fix before D | API owner; 1 Nov |
| G8 (F-05, F-09, F-11) | Turn off on D | G1-G7 and G10 closed; callers named; rota set; revenue risk signed | Executive: shut off or new dated D | Retirement owner; 17 Nov |
| G9 (F-08, F-15) | Delete servers | Restore rehearsed before D; 35+ days disabled; every attempt reviewed; sign-off | Keep disabled; dated re-decision | Retirement owner; 5 Jan at earliest |
| G10 (F-18, F-08) | Behaviour after disable and delete | Test calls get the error and are logged with identity, or loss is signed | Keep an error responder, or re-decide | Engineering lead; 1 Nov, again before delete |

Open thresholds, not invented here: G5 "materially smaller" list size; G6 acceptable residual app share. The owner sets each before the measurement.

**Matrix M (app behaviour), 6 cells, 10 trials per cell; a cell passes only if all 10 meet the expectation.**

| Cell | App release | v1 state | Expected |
| --- | --- | --- | --- |
| A1 | Oldest pre-4.2 in use | Returns retirement error | No crash or data loss; failure visible to user |
| A2 | Newest pre-4.2 | Returns retirement error | Same as A1 |
| A3 | Oldest pre-4.2 in use | Unreachable | Same as A1 |
| A4 | Newest pre-4.2 | Unreachable | Same as A1 |
| B1 (control) | 4.2 or later | Returns retirement error | All functions work normally |
| B2 (control) | 4.2 or later | Unreachable | All functions work normally |

B1 and B2 were added at synthesis as success controls and were not persona-reviewed. If old-release calls are moved to another service, rerun A1 and A2 against it with "function works" as the expectation.

**State conditions.** Turn off only when: all 19 periods have elapsed or been waived; t >= the last announced D; each export user has a replacement usable for 90 days, or has accepted in writing, or a named owner has signed the loss; app traffic is below threshold, served otherwise, or signed off; the runtime is upgraded or an unpatched window is signed with an end date; and disable is tested and reversible. Decisions on unmet export or app conditions are due at D-14 (17 November); an extension is dated and at most 90 days. Delete only when at least 35 days have passed since the last disable (a restore resets the count).

**Later hardening (non-blocking):** register of contractual notice clauses; minimum-version or forced update in the app (does not reach today's installs); written version-retirement policy with feature-parity and owner requirements.

### 4. Evidence, mechanisms and adjudications

**Calculations.** 0.38 x $410,000 = $155,800/month (about $1.87M/year). 2% of it is $3,116, about the $3,100 saving. Average monthly revenue is about $735 per v1 customer and $151 for the other 1,688; these are averages. 31/212 = 14.6%. 1 September to 1 December is 91 days. 1 July to 1 December is 5 x $3,100 = $15,500, assuming $3,100 is the whole running cost.

**Proposal principle checks** (First Principles, SRP, DRY):

- **Single date versus gate.** Notice obligations are met by one later date with no new state. A gate is needed only for differing dates or to narrow access after 31 August. It would own admission only, with one caller list derived from usage records and notice dates. Ruling: not committed; conditional on G5.
- **Routing layer translating v1 to v2, plus export job.** It could separate retiring the old runtime from retiring the v1 contract. But one untranslatable call keeps the old runtime, only the export gap is known, translation may itself count as withdrawal, and it adds a rebuild on the request path of 38% of revenue. Gate, translator and export have different owners and are judged separately. Ruling: a study option at low confidence, not a commitment. If any temporary component is built, it needs an owner and removal when v1 ends.
- **Disable before delete.** Contains the cutover failure with no new business rule; the retirement owner holds it. Ruling: adopted.

**Challenges and outcomes**

| Challenge | Outcome |
| --- | --- |
| Routing layer not shown feasible | Accepted |
| Translation may count as withdrawal | Accepted as open question |
| Gate, translator and export must be separated | Accepted |
| Forgone saving is $15,500, not $18,600 | Accepted |
| Send contract notice now, not by 1 June | Accepted |
| Export and exit conditions need deadline and owner | Accepted |
| Admission list reduces exposure | Revised: narrows access; no patch; nothing before authentication |
| Notice dates alone do not justify a gate | Accepted |
| "At most 181 reached" overstated | Accepted; addresses may be repaired |
| One firm date for all v1 callers | Accepted by all three |
| Study unfinished by 10 June counts as no | Accepted |

**Synthesis rulings (made after Phase 3; personas did not review them)**

- **1 December over 30 November** (Curlytron): one day of margin, matching the other two.
- **Receipt boundary Revised.** Larrynator put the limit at 31 May. Six months from 1 June is 1 December, so later than 1 June moves D0; 31 May stays the target.
- **Export checkpoint 1 September.** Larrynator said about 2 September, Moebot 1 October (dissent: more time for product, less for customers).
- **Quiet period at least 35 days** (Moebot). Curlytron proposed 45; Larrynator's earlier 30+ is met. The right length depends on call cycles, which are unknown.
- **Go/no-go 17 November** (D-14, Larrynator) over 24 November (Moebot): leaves more time to reissue a date.
- **No decision at D-14 on export or app:** Larrynator's default 30-day extension, announced and escalated. This satisfies Moebot's "never silent slip"; it lengthens unpatched exposure, hence the fresh signature. A missing runtime signature does not authorize early shutoff.

**Priority dissent.** F-08: Moebot first proposed P0 as part of the cutover, then accepted P1 provided disable and delete are separated. Step 3 as written should still not be approved. F-03: Curlytron's P0 concern was the combined contract and runtime conflict; the contract part is F-01.

**Power-off option.** Stopping servers instead of deleting may capture most of the saving at D; what stopped servers bill and whether restart is reliable are unknown. It does not by itself answer F-18.

### 5. Finding dispositions and coverage

No finding was rejected or merged away. "Action planned" means recommended, not done. No risk has been accepted by anyone.

| Finding | Adjudication | Disposition | Aliases and history |
| --- | --- | --- | --- |
| F-01 | Accepted | Action planned | L1, C-A, M-1 |
| F-02 | Accepted | Action planned | L2, C-D, M-2; deadline added to remedy |
| F-03 | Revised | Action planned | L3, C-A, M-4; runtime and contract retirement separable (C-B) |
| F-04 | Accepted | Action planned | L4, C-E, part of M-3 |
| F-05 | Accepted | Action planned | L5, C-C; remedy's saving delta corrected |
| F-06 | Revised | Action planned | L6, C-F, M-5; stated as risk to verify |
| F-07 | Revised | Action planned (conditional) | L7, M-7, C-B; compared with keeping v1 on for all |
| F-08 | Accepted | Action planned | L8, C-G, part of M-3 |
| F-09 | Accepted | Action planned | L9, C-H, M-6 |
| F-10 | Pending | Action planned | L10 |
| F-11 | Pending | Action planned | M-8 |
| F-12 | Pending | Action planned | C-I, M-9 |
| F-13 | Accepted | Action planned | N-1 |
| F-14 | Accepted | Action planned | M-10; child of F-01 |
| F-15 | Accepted | Action planned | C-J; child of F-08; moot for runtime if upgrade succeeds |
| F-16 | Pending | Unresolved | C-K; checked in G5 |
| F-17 | Accepted | Action planned | M-11; child of F-02; does not delay notice |
| F-18 | Pending | Action planned | Orchestrator late finding; inferred; no persona review |

**Coverage.** Inspected: the three steps, the author's rationale and all supplied facts. Not inspected (not supplied): contracts, code, usage data, app behaviour, runtime, infrastructure billing. No checks were executed and no external sources consulted. This is not an exhaustive review.

### 6. Unresolved disagreements and remaining blind spots

- Contract wording: notice form, when the period starts, whether later extension is allowed (assumed yes, pulling earlier no), whether other customers' terms promise notice.
- Overlap among the 19, the 57 and the 31 bounced addresses; revenue of the 19 and the 57.
- Upgrade feasibility and whether extended support exists.
- Which v1 calls the 212 and the app make beyond bulk export, whether v2 covers them, and whether usage records can separate app traffic.
- How the app authenticates and what it does on errors.
- Timing differences listed in section 4.
- Model-family diversity is not established, so shared blind spots are possible.
