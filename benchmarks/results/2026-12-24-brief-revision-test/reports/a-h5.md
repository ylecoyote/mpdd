# Retiring version 1 of the API: review

## Decision Brief

### Recommendation

**Do not approve the plan as written.** Retire version 1, but send notice now with one firm stop date of **1 December** (proposed). Do not switch anything off until the conditions below are met.

### What decides it

| Rank | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | 19 customers are promised six months' written notice. The plan gives 29 days. | Their contracts would be broken. There is no per-customer switch, so their date binds everyone on version 1 unless one is built. | Given in the task; dates calculated. The contract wording has not been read. |
| 2 | 57 customers use bulk export. Version 2 has none, and it has no date. | On 30 June they have nowhere to move. | Given in the task. |
| 3 | The company's own mobile app calls version 1 before release 4.2, and users cannot be forced to update. | About 6% of active users would hit a shut-off service. | Given. What the app then does is unknown. |
| 4 | The runtime gets no security fixes after 31 August, and no upgrade has been studied. | Keeping version 1 to 1 December means 91 days unpatched unless it is upgraded. | Dates given; upgrade feasibility unknown. |
| 5 | The 212 customers bring about $155,800 a month; turning version 1 off saves $3,100. | Losing 2% of that revenue cancels the saving. | Calculated. How many would leave is unknown. |

"Only 212 of 1,900" counts customers (11%), not revenue (38%). A year of version 2 being available is not notice. The other 193 customers would also get only 29 days.

Waiting from 1 July to 1 December costs about $15,500 in server fees, before any engineering work.

### What to do

Dates, thresholds and owner roles here are proposals unless the task gave them.

**This week**
1. Have legal read the 19 contracts today for notice form, recipient, how six months is counted and whether "on or after" wording would count (answer by 22 May).
2. Name one person to own the retirement.
3. Withdraw the 1 June draft that announces 30 June.
4. Send each of the 19 a formal notice, by the contract's method, stating that version 1 stops on 1 December. Add the bulk export statement from step 6 for any who use it.
5. Send the other version 1 customers the same date, the version 2 guide and a support contact.
6. Tell every bulk export user plainly: "Version 2 has no bulk export today. We will tell you by 15 June what we will do. Do not assume a replacement."

Customers who do not use version 1 need no shutdown notice unless a contract requires one.

**By early June**
7. Collect proof of receipt from all 19 (by 31 May). A missing bounce is not proof.
8. Confirm that each of the 212 received the notice or has a named person chasing them (by 3 June). Last time 31 emails bounced.
9. Look up how often each of the 57 uses bulk export (by 1 June).
10. Ask the 57 what they need.
11. Study whether version 1 can move to a supported runtime (result by 10 June). Unfinished counts as "no".
12. If the answer is no, have a named executive choose by 17 June: paid extended support (if it exists), or a signed, time-limited unpatched period with protections such as filtering and monitoring.
13. Have the product head commit, by 15 June, to a bulk export replacement or alternative that is available by 1 September.

**Only if the runtime cannot be upgraded in time**
14. Check whether a simple allow-list in front of version 1 is worth building (decide by 17 June). Build it only if callers can be identified as requests arrive, the app's sign-in method is understood, it can be live before 31 August, and it shuts out a worthwhile number. Set that number first. It is not a security patch, and a credential shared inside the app could defeat it.

**Before 1 December**
15. List which version 1 calls the old app releases make.
16. Decide for each call: serve it another way, or accept the loss by name (by 1 September). Release an update prompt now if the app can show one.
17. Test the old app: oldest pre-4.2 release in use and newest pre-4.2 release, each against the retirement error and against an unreachable server. Run each of these 4 cases 10 times. All runs must show no crash, no data loss and a visible failure.
18. On 1 September, record an outcome for every one of the 57. If the replacement is not ready, an executive chooses an interim export off the old runtime, a later date for everyone, or accepted loss, and tells those affected.
19. Make sure something can return the error and log who called once the old servers are stopped. Whether this can run without the old runtime is unknown.
20. Test that every version 1 route returns a documented error with a working link (by 1 November).
21. Have one person migrate by following the version 2 guide (by 1 November).
22. Rehearse restoring version 1 after shutting it off.
23. Hold the go/no-go review by 17 November: every remaining caller has a named outcome, support is staffed, and revenue at risk is signed off.

**Shutdown and removal**
24. On 1 December, turn version 1 off and stop its servers without deleting them.
25. Delete them only after at least 35 days, with every attempted call explained and the owner's sign-off.

### Stages

| Stage | Must be true first | How to undo |
|---|---|---|
| Send notice (steps 4 to 6) | Contract method known; 30 June draft withdrawn | The date can probably be moved later, not earlier |
| Turn off (1 December or later) | Six months have passed since each of the 19 received notice, or they waived; the announced date has arrived; each bulk export user has had a usable replacement for 90 days, accepted the loss, or had it accepted by a named owner; app use is below a set threshold, served another way or signed off; runtime upgraded or unpatched period signed; error, logging and restore tested; go/no-go passed | Restart, only with a named executive's approval. Without an upgrade, this needs its own signature and end date |
| Delete (about 5 January at the earliest) | 35 quiet days since the last shutoff; all attempts explained; no restore pending | No way to undo is established |

**If something slips**

| Result | Do this |
|---|---|
| One of the 19 cannot be shown to have received notice | Keep version 1 on; deliver by hand or get a waiver |
| A notice arrives so late that six months runs past 1 December | Move the date and tell everyone again |
| Export or app condition unmet on 17 November | Owner sets a new date (up to 90 days later) or signs the loss. With no decision, extend 30 days and escalate |
| Unpatched period not signed by 31 August | Escalate; this does not permit an early shutoff |

### What would change this

- All 19 sign waivers, and the bulk export and app problems are solved: an earlier date becomes possible.
- The runtime upgrades easily: the security pressure and the allow-list question disappear.
- Proper notice already reached the 19 earlier: the earliest date may move forward. No such notice is in the facts.
- Bulk export turns out to be rarely used and easy to supply by hand: much less needs building.

### What this rests on

This rests on the plan and the facts supplied with it, read and calculated; nothing was run. No contracts, code, app behaviour or usage data were seen. The dates, the 35-day wait and the test counts are proposals that have not been tried.

The review record below adds the evidence, the challenges and how each was settled, and the full list of findings.

## Review Record

### 1. Verdict and scope

Do not approve as written; approve a replacement with firm date D = 1 December, conditional on the gates.
- Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. Shempomatic not used (approval review of a given plan). Model families: not disclosed to the orchestrator; treat as possibly shared.
- Artifact: task.md (plan and facts, dated 20 May). Hybrid anchoring. Focused breadth.
- Evidence scope: Source-Checked against task.md for given facts; consequences Inferred. No implementation verified; every check Proposed.
- Phases: 1A, 1B, 2, 3. 1C not applicable.

### 2. Prioritized action plan

| ID / Priority / Round | Synthesis | Remediation | Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | 29 days vs six months, 19 customers | Contract notice now; D | Observed/Inferred | High; all three |
| F-02 / P0 / 1A | 57 lack export replacement | Dated decision, 1 Sep checkpoint | Observed | High; checkpoint date differed |
| F-04 / P0 / 1A | Old app releases break | Call list, disposition, matrix | Observed | High; all three |
| F-03 / P1 / 1A | Runtime fixes end 31 Aug | Time box; fail closed | Observed/Inferred | High; all three |
| F-05 / P1 / 1A | Revenue exposure about 50 times saving | Drop cost as date driver | Calculated | High arithmetic |
| F-06 / P1 / 1A | Email may not reach all | Confirmed receipt per customer | Observed | High |
| F-07 / P1 / 1A | No per-customer switch | Conditional allow-list only | Observed | Medium on value |
| F-08 / P1 / 1A | Deletion next day, no rollback | Disable, stop, delete later | Observed | High; see F-15 |
| F-09 / P1 / 1A | No exit criteria or owner | Owner, gates, go/no-go | Observed | Medium |
| F-13 / P1 / 1B | 193 others get 29 days | Same D for all | Observed/Inferred | Medium |
| F-14 / P1 / 1B | June draft records a breach | Replace draft | Inferred | Medium; child of F-01 |
| F-16 / P1 gated / 2 | Shared app credential may defeat gate | Check authentication (G5) | Assumed | Low |
| F-17 / P1 / 2 | Notice without export answer prompts departures | Contact, answer date, call largest first | Inferred | Medium |
| F-18 / P1 / synthesis | Stopped servers cannot themselves return error or log | Separate responder | Inferred | Medium; no persona review |
| F-10 / P2 / 1A | Error and guide unchecked | Route and guide tests | Assumed | Low |
| F-11 / P2 / 1A | Support capacity unstated | Rota in G8; ask large customers | Assumed | Medium |
| F-12 / P2 / 1A | Wrong notice audience | Target v1 users; app prompt | Inferred | Low-Medium |
| F-15 / P2 / 1B | Restore revives unpatched runtime | Time-limited, named authority | Inferred | High |

### 3. Decision gates and First Strike

All Proposed, unexecuted. D = 1 December. Owners and dates proposed.

| Gate (findings) | Decision; method | Acceptance | If it fails | Owner; latest | Value |
|---|---|---|---|---|---|
| G1 (F-01, F-14) | Value of D; read clauses, send, file proof | 19/19 conforming receipt or waiver; no message names 30 June | D = latest receipt + 6 months or per clause; reissue; v1 stays on | Legal; clauses 22 May, proof 31 May | Avoids breach |
| G2 (F-06, F-12, F-13, F-17) | D credible for all; reconcile 212 by identity | Each confirmed or has named follow-up; 0 unaccounted | Call directly; owner decides | Account lead; 3 June | Finds unreached |
| G3 (F-02) | 57 can move; product decision then checkpoint | 15 June: named option available by 1 Sep; 1 Sep: every one of 57 has disposition; at OFF: replacement usable 90 days, written acceptance, or owner-recorded loss | Interim export, new D, or signed loss | Product head; 15 June, 1 Sep | Protects revenue |
| G4 (F-03) | What v1 runs on; upgrade study | Yes with finish and test date before 31 Aug; unfinished = no | Extended support or signed window with end date and controls | Engineering lead, executive; 10/17 June; signature no later than 31 Aug | Bounds exposure |
| G5 (F-07, F-16) | Build gate only if G4 no/slipping | Request-time identity, app authentication confirmed; list below preset threshold; live before 31 Aug | Do not build; record exposure | Engineering; 17 June | Avoids wasted build |
| G6 (F-04) | Old releases may lose v1; call list, share, matrix M | Every call disposed; residual share accepted by name; M passes | Serve calls, new D, or sign loss | App owner; 1 Sep | Protects users |
| G7 (F-10) | Shutoff response; call each route; one guided migration | Documented status and working link on every route; migration completed | Fix before D | API owner; 1 Nov | Cheap |
| G8 (F-05, F-09, F-11) | Turn off on D | G1-G7 closed, F-18 check passed, restore rehearsed; remaining callers named; rota; revenue signed | New dated D or signed loss; no silent slip | Retirement owner; 17 Nov | Final control |
| G9 (F-08, F-15) | Delete | 35 days since last disable; every attempt explained; no restore pending; sign-off | Keep, re-decide by date; restore time-limited, executive only | Retirement owner; 5 Jan | Keeps rollback |
| G10 (F-18) | Error and logging after stop; test with old servers stopped | Every tested route returns linked error and records caller | Keep a responder or do not stop servers | Engineering; 1 Nov | Needed for G9 |

Matrix M (2 releases x 2 server states = 4 cells; 10 trials each; pass only if all 10 meet expectation). Expected in every cell: no crash, no data loss, failure visible.

| Cell | Release | Server state |
|---|---|---|
| A1 | oldest pre-4.2 in use | retirement error |
| A2 | newest pre-4.2 | retirement error |
| A3 | oldest pre-4.2 in use | unreachable |
| A4 | newest pre-4.2 | unreachable |

Later Hardening (non-blocking): register of notice clauses; minimum-version support in the app; written version retirement policy.

**First Strike:** today, legal reads the 19 clauses. Expected value: fixes the earliest lawful date and lets the notice go before 1 June.

### 4. Evidence, mechanisms and adjudications

Anchors re-read in task.md: 1 and 30 June; 19 and six months; 57, no export, no date; 31 August, not studied; app before 4.2, 6%, no forced update; 31 bounces; no switch; usage records; 38% of $410,000; $3,100.

Calculations: 0.38 x 410,000 = 155,800 (about 1.87M a year). 3,100/155,800 = 2.0%. 155,800/212 = about 735 vs 254,200/1,688 = about 151 (averages). 31/212 = 14.6%. 1 June to 30 June = 29 days. 1 Sep to 1 Dec = 91 days. 20 May to 31 Aug = 103 days. 5 x 3,100 = 15,500. 1 Dec + 35 days = 5 Jan.

State rule: D0 = max(1 Dec, latest proven receipt r_i + 6 calendar months, i = 1..19), subject to the contract's counting. OFF requires G1-G8 and G10 and the current announced D >= D0. DELETE requires G9.

Principle check (gate and shim), made before ruling: first principles, one later date meets all notice duties with no new state, so a gate is justified only to reduce exposure after 31 Aug; SRP, a gate owns admission only, translation and export are separate; DRY, one caller list from usage records and notice dates. Obligation if built: named owner, removed with v1.

| Challenge | Ruling |
|---|---|
| Routing shim (translate v1 to v2, export job) not shown feasible; may itself count as withdrawal | Accepted; study option only, not in plan |
| Separate gate from translator and export | Accepted |
| Forgone saving to 1 Dec is 15,500, not 18,600 | Accepted |
| Send contract notice now, not 1 June | Accepted |
| Export and exit gates need latest-answer date and owner | Accepted |
| Allow-list reduces exposure | Revised: reduces reach; no help against pre-authentication flaws |
| Notice dates alone do not justify a gate | Accepted |
| "At most 181 reached" too strong | Accepted; a risk to verify |
| Waivers as the route to 31 Aug | Rejected as primary fallback: all 19 needed and export and app remain |
| Shorter date for non-contracted | Rejected: needs a gate, and 57 still could not move |
| 30 Nov vs 1 Dec | 1 Dec for margin; receipt on 1 June would leave none |
| "Receipt after 31 May moves D past 1 Dec" | Revised: depends on contract month counting; 31 May kept as target |
| Stopped servers still allow logging and errors (Phase 3 proposals combined) | Revised by orchestrator: F-18, G10 |

Alternatives: keeping v1 on for all until D is the baseline; gate conditional; runtime upgrade preferred if feasible (separates retiring the runtime from retiring v1).

Dissent and differences: export fallback checkpoint (about 2 Sep, 1 Sep, 1 Oct were proposed; 1 Sep chosen to leave 91 days). Quiet period 35 vs 45 days (35 chosen as minimum; lengthen if call records show longer cycles). Go/no-go 17 vs 24 November (17 chosen). Teardown priority: Moebot first suggested P0, accepted P1 if disable is separated from delete.

### 5. Finding dispositions and coverage

| ID | Basis / support | Adjudication | Disposition |
|---|---|---|---|
| F-01 | Observed+Inferred / Source-Checked | Accepted | Action planned |
| F-02 | Observed / Source-Checked | Revised (remedy dated) | Action planned |
| F-03 | Observed+Inferred / Source-Checked | Revised (retirements separable) | Action planned |
| F-04 | Observed / Source-Checked | Accepted | Action planned |
| F-05 | Observed, calculated / Source-Checked | Revised (saving delta) | Action planned |
| F-06 | Observed / Source-Checked | Revised | Action planned |
| F-07 | Observed / Source-Checked | Revised | Action planned (conditional) |
| F-08 | Observed / Source-Checked | Accepted | Action planned |
| F-09 | Observed / Source-Checked | Revised | Action planned |
| F-10 | Assumed / Unreviewed | Pending | Action planned |
| F-11 | Assumed / Unreviewed | Pending | Action planned |
| F-12 | Inferred / Source-Checked | Accepted | Action planned |
| F-13 | Observed+Inferred / Source-Checked | Accepted | Action planned |
| F-14 | Inferred / Source-Checked | Accepted | Action planned (child of F-01) |
| F-15 | Inferred / Source-Checked | Accepted | Action planned |
| F-16 | Assumed / Unreviewed | Pending | Action planned (G5) |
| F-17 | Inferred / Source-Checked | Accepted | Action planned |
| F-18 | Inferred / Source-Checked | Pending (no persona challenge) | Action planned |

Inspected: all three plan steps, the author's rationale, all supplied facts. Excluded: contracts, code, runtime, usage data, app behaviour (not supplied). No searches or executions.

### 6. Unresolved disagreements and blind spots

Unknown: clause wording and month counting; overlap among the 19, 57 and 31; revenue of the 57; which v1 calls have v2 equivalents; upgrade effort and extended support availability; request-time caller identity and app authentication; what stopped servers bill; whether v1 shares systems or data with v2. Gate dates, the state rule and F-18 had no full cross-critique (Phase 3 and synthesis). Worker model families may be shared, so agreement is not independent corroboration.
