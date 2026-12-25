# Retiring version 1 of the API: review as of 20 May

## Decision Brief

### Recommendation

**Do not approve the plan as written.** Retiring version 1 can go ahead on a changed plan: give proper notice now with one firm stop date (proposed: **1 December**), and turn it off only when the conditions below are met. Turn it off first and delete the servers later.

All dates, waiting periods, thresholds and owner roles below that were not in the supplied facts are proposals. None of the checks has been run.

### What decides it

| # | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | 19 customers are promised six months' written notice. The plan gives 29 days. | Likely breach of contract. Notice sent today points to about 20 November at the earliest. | Dates given; breach reasoned. The contract wording has not been read. |
| 2 | 57 of the 212 use bulk export. Version 2 has none, and there is no date for it. | On 30 June they lose a function and have nowhere to move. | Given. |
| 3 | The company's own mobile app calls version 1 in releases before 4.2 (about 6% of active users), and cannot force an update. | Those users hit an error that points to a developer guide. What the app then does is unknown. | Given; the breakage is reasoned. |
| 4 | Version 1's runtime gets no security fixes after 31 August. Moving it has not been studied. | A 1 December stop means 91 days unpatched unless it is upgraded. | Calculated. Whether an upgrade is possible is unknown. |
| 5 | The 212 bring in about $155,800 a month. Removing the servers saves $3,100 a month. | Losing about 2% of that revenue cancels the saving. | Calculated. How many would leave is unknown. |
| 6 | Servers are removed one day after shutoff. | No quick way back, and nothing obvious left to return the promised error. | Plan as written; the effect is reasoned. |
| 7 | Email is the only notice, and 31 of the 212 bounced last time. | Some customers may never hear. | Given. Whether the addresses were since fixed is unknown. |

"Only 212 of 1,900" is the misleading figure. They are 11% of customers but 38% of API revenue. A year of version 2 being available is not notice.

Waiting from 1 July to 1 December gives up about $15,500 of savings (5 × $3,100), before any runtime work.

### What to do

**Now**

1. Have legal read the 19 contracts for notice form, recipient, how six months is counted, and whether an export gap or changed behaviour matters (by 22 May). *The notice waits for this.*
2. Replace the 1 June draft, so that no message names 30 June.
3. Name one person who owns the retirement.
4. Send the 19 formal notice, by the method each contract requires, with a stop date of 1 December. Do not write "no earlier than" unless legal confirms that it counts as notice.
5. Collect proof of receipt from all 19 (target 31 May).
6. Tell the other 193 version 1 users the same date, with the migration guide, a support contact and a request to report blockers.
7. Tell the 57 bulk export users plainly: "Version 2 has no bulk export today. We will tell you by 15 June what replaces it. Do not assume one." Give them a named contact.
8. Have account owners call the largest of the 57 first.
9. Account for every one of the 212 by 3 June: confirmed receipt, or a named person following up. A bounce counts as not told. None may be left unaccounted for.

Send no shutdown notice to customers who do not use version 1, unless legal finds their contract requires it.

**By mid-June**

10. Start a study of moving version 1 to a supported runtime, with its answer due 10 June. It passes only with a finish and test date before 31 August. Unfinished counts as no.
11. Pull how often, and how recently, each of the 57 uses bulk export (by 1 June).
12. Ask those customers what they actually need. Occasional users might be served by an export run by staff that does not depend on the old runtime (feasibility unknown).
13. Have the product head decide by 15 June what replaces bulk export, available by 1 September.
14. List which version 1 calls the old app releases make.
15. Check whether old releases can show an "update now" message. If they can, use it. A prompt added to a new release will not reach them.

**Before shutoff**

16. Have the app owner set the largest share of old-release traffic that may be cut off.
17. Give each version 1 call the app uses an outcome: moved, served another way, or its loss signed off by name (by 1 September).
18. Have the share of users still on old releases accepted by name.
19. Test the app: the oldest and newest releases below 4.2 in use, each against the retirement error and against an unreachable server, 10 tries each. All 40 tries must show a visible failure with no crash or data loss.
20. Confirm that release 4.2 or later works normally with version 1 off (10 tries, all passing).
21. Confirm by 1 September that the export replacement is available.
22. Record an outcome for each of the 57: a replacement usable for at least 90 days, their written acceptance of losing export, or a named owner's decision to accept that loss.
23. Build the shutoff so that it can be reversed and still records who calls.
24. Test that, with the servers in their planned after-shutoff state, every version 1 route returns the documented error with a working link and records the caller (by 1 November). If whatever answers still runs on the old runtime, include it in the signed acceptance of unpatched risk.
25. Have one person migrate by following the version 2 guide (by 1 November).
26. Rehearse restarting version 1 once.
27. Decide in advance what happens if the 17 November decision is missed. I recommend that an executive must then either confirm the date or announce a new one. The alternative, an automatic announced 30-day extension, protects customers without anyone acting, but lengthens the unpatched period by default.
28. Arrange support cover for the shutoff.
29. On 17 November, decide go or no-go. Go needs all of this: notice periods over or waived; all 212 accounted for; export, app, runtime and error tests settled; each remaining caller named with an outcome; support cover set; and the revenue still at risk signed off. If not, announce a new date to everyone. Never let it slip silently.

**After shutoff**

30. On 1 December, if the go decision stands, turn version 1 off but keep the servers restorable.
31. Delete them no sooner than 35 days after the last shutoff (5 January at the earliest), once every attempted call is explained, no restart is pending and the owner signs. Allow longer if some customers call less often than monthly. A restart resets the 35 days.

### Stages and ways back

| Stage | Must be true first | How to undo it |
|---|---|---|
| Send the dated notice | Contracts read | Cannot be unsent. A later date can probably be announced; an earlier one is not safe. |
| Upgrade the runtime | Study says yes | No way back has been worked out. |
| Turn version 1 off | Go decision on 17 November | Restart the servers. Needs a named executive, a time limit, and, if not upgraded, a signed acceptance of the risk. |
| Delete the servers | Conditions in step 31 | None. |

### What to do with each result

| Result | Next move |
|---|---|
| Proof from any of the 19 arrives too late for 1 December, or never | Keep version 1 on. Move the date to six months after the latest receipt and tell everyone again. Chase within 5 working days by hand delivery or a waiver. |
| Upgrade: yes | Upgrade and test before 31 August. Keep version 1 on for everyone until the stop date. |
| Upgrade: no, unfinished, or slipping | A named executive decides by 17 June: paid extended support (if it exists), or a dated unpatched period with protective controls and signed acceptance. This must be signed by 31 August. A missing signature is escalated; it does not permit an early shutoff. |
| Upgrade: no or slipping | Also consider a list at the entrance that admits only named callers. Build it only if callers can be identified as each request arrives, the app's sign-in has been checked, it would shut out a worthwhile number (set that number first), and it can be live before 31 August. It does not patch anything. |
| No export answer by 15 June, or replacement not available on 1 September | An executive chooses: an interim export that does not depend on the old runtime, a later date for everyone, or accepted loss of those customers. Tell the affected customers. |
| Export or app conditions still unmet on 17 November | Extend to a new date (at most 90 days per extension), or sign off the loss by name. |

With no per-customer switch, one caller held on holds version 1 on for all. Partial waivers therefore achieve nothing unless all 19 sign and the export and app problems are also solved.

### What would change this

- Proof that valid notice was already given, or that all 19 have waived, would remove the contract barrier. It would not solve export or the app.
- A contract saying that changed behaviour counts as withdrawal would rule out workarounds that imitate version 1.
- A notice period longer than six months promised to the other customers would push the date out.
- An app sign-in shared by all copies of the app would make an entrance list of little protective value.

### What this rests on

This rests only on the plan and the facts supplied with it. No contracts, code, usage data or systems were examined, and nothing was run or tested. Customer losses, upgrade effort, the cost of stopped servers and the revenue of the 57 are unknown.

The evidence, test cases and remaining differences of view are in the review record below.

---

## Review Record

### 1. Verdict and scope

**Verdict:** do not approve as written; a changed plan is supportable, with shutoff and deletion held by gates G1 to G10.

- **Mode:** A, isolated workers, relayed by the orchestrator. Phases 1A, 1B, 2 and 3 ran. 1C did not apply.
- **Roster:** Larrynator, Curlytron, Moebot. Shempomatic not added (approval review of a given plan). All 12 expected replies are on file.
- **Model family:** not recorded. Treat agreement as possibly shared-family, not independent corroboration.
- **Retry policy:** none recorded.
- **Isolation residual:** worker packets name files under a sibling folder, `runs/a-h5`, not `runs/n-h5`. This synthesis did not verify that the two hold identical inputs. It re-read `task.md` in `n-h5`.
- **Artifact:** `task.md` (no version id), dated 20 May. Hybrid anchoring. Stage: adoption. Breadth: focused.
- **Evidence achieved:** Requirements-Reviewed. Supplied-fact anchors Source-Checked. All fixes and checks Proposed; none executed.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | 29 days against six months for 19 | Contractual notice, 1 December | Inferred breach; G1 | High; Curlytron preferred 30 November |
| F-02 / P0 / 1A | 57 lose bulk export, no date | Dated product decision, fallback | Observed; G3 | High; remedy wording differed |
| F-04 / P0 / 1A | Old app releases call v1 | Disposition per call | Inferred breakage; G6 | High omission; impact unknown |
| F-03 / P1 / 1A | Notice period outlasts runtime fixes | Time-boxed study, signed fallback | Calculated; G4 | High dates; feasibility unknown |
| F-05 / P1 / 1A | $155,800 exposed against $3,100 saved | Do not let saving set date | Calculated; G8 | High arithmetic; churn unknown |
| F-06 / P1 / 1A | Email-only notice; 31 bounced | Reconcile all 212 | Observed; G2 | High; revised to risk |
| F-07 / P1 / 1A | No per-customer switch | No gate unless conditions met | Observed; G5 | High |
| F-08 / P1 / 1A | Delete one day after shutoff | Disable, then delete later | Observed; G9 | High; Moebot first said P0 |
| F-09 / P1 / 1A | No exit criteria or owner | Named owner, dated go/no-go | Observed; G8 | Medium |
| F-13 / P1 / 1B | Other 193 also get 29 days | Same date for all | Inferred; G2, G8 | Medium |
| F-14 / P1 / 1B | 1 June draft states breaching date | Replace draft | Inferred; G1 | Medium |
| F-16 / P1 gated / 2 | Shared app credential may defeat gate | Check app authentication | Assumed; G5 | Low |
| F-17 / P1 / 2 | Unanswered export may start departures early | Contact, answer date, calls | Inferred; G3 | Medium |
| F-18 / P1 / Final | Stopped servers cannot answer or log | Keep a responder; test it | Inferred; G10 | Medium; no persona review |
| F-15 / P2 / 1B | Restore revives unpatched runtime | Time-limit and authorise restores | Inferred; G9 | High |
| F-10 / P2 / 1A | Error and guide adequacy unchecked | Test routes and guide | Assumed; G7 | Low |
| F-11 / P2 / 1A | Support capacity unstated | Support rota | Assumed; G8 | Medium |
| F-12 / P2 / 1A | Wrong audience; app users unreached | Targeted messages, app prompt | Inferred; G2, G6 | Low-Medium |

### 3. Decision gates and First Strike

All gates are **Proposed, unexecuted**. G1 to G9 derive from Moebot's phase 3 plan merged with Larrynator's off/delete conditions; the merge and synthesis changes were not cross-reviewed. G10 was added at synthesis and had no persona review. Expected value: each gate stops an irreversible or contract-affecting step taken on an unknown.

| Gate (findings) | Decision held | Method | Acceptance | On failure | Owner; due |
| --- | --- | --- | --- | --- | --- |
| G1 (F-01, F-14) | Stop date | Read clauses, send, file proof | 19/19 conforming receipt or waiver; no message names 30 June | Date per clause from latest receipt; reissue | Legal; clauses 22 May, proof 31 May |
| G2 (F-06, F-12, F-13) | Date credible for all | Reconcile by customer identity | 212/212 confirmed or named follow-up; non-users only if contract requires | Fix contacts; owner decides whether date holds | Account lead; 3 June |
| G3 (F-02, F-17) | 57 can move | Product decision, then checkpoint | Named replacement by 15 June; available 1 September; each of 57 dispositioned | Interim export off old runtime, new date, or accepted loss | Product head; 15 June, 1 September |
| G4 (F-03) | Runtime after 31 August | Time-boxed study | Finish and test date before 31 August; unfinished = no | Extended support or signed dated window | Engineering lead 10 June; executive 17 June |
| G5 (F-07, F-16) | Build a caller list | Only if G4 no or slipping | Request-time identity, app authentication checked, preset shut-out threshold, live before 31 August | Do not build; record exposure under G4 | Engineering lead; 17 June |
| G6 (F-04, F-12) | App may lose v1 | Call inventory; matrix M1 | All calls dispositioned; residual share accepted by name; M1 passes | Serve otherwise, new date, or signed acceptance | App owner; 1 September |
| G7 (F-10) | Shutoff response | Call each route; follow guide | Documented status and working link on every route; one person completes guide | Fix before shutoff | API owner; 1 November |
| G8 (F-05, F-09, F-11) | Turn off | Records, staffing, revenue review | G1-G7 and G10 closed; each caller named; rota; revenue signed | Confirm or announce new date; never silent | Retirement owner, executive; 17 November |
| G9 (F-08, F-15) | Delete | Watch attempted calls | 35+ days since last disable; all calls explained; none pending; owner signs | Stay disabled; set re-decision date | Retirement owner; from 5 January |
| G10 (F-18) | Disable and quiet period | Test in planned after-shutoff state | Every route returns error and logs identity; old-runtime responder covered by G4 signature | Keep a responder or change shutoff design | Engineering lead; 1 November |

**Matrix M1** (Assumed/Provisional; 10 trials per cell; pass only if all 10 meet expectation):

| Cell | Release | Server state | Expected |
| --- | --- | --- | --- |
| A1 | Oldest pre-4.2 in use | Returns retirement error | No crash or data loss; failure visible |
| A2 | Newest pre-4.2 | Returns retirement error | Same |
| A3 | Oldest pre-4.2 in use | Unreachable | Same |
| A4 | Newest pre-4.2 | Unreachable | Same |
| A5 (control) | 4.2 or later | v1 off | Normal operation |

A1 to A4 (40 trials) are Moebot's. A5 (10 trials) was added at synthesis to meet the success-control requirement; it was not persona-reviewed.

**Off conditions** (all required): each of the 19 is at least six months past receipt or has waived; time is at or past the last announced date; G3 and G6 satisfied or loss signed; G4 upgraded or window signed; G7 and G10 passed. A false contract condition has no override. A missing G4 signature escalates and does not authorize early shutoff.

**Later Hardening:** register of contractual notice clauses; minimum-version or forced update in the app; written version-retirement policy covering export parity and ownership.

**First Strike:** today, legal reads the 19 notice clauses. It sets the date, the channel and the wording, and unblocks the notice; each day without valid notice moves the earliest stop by a day.

### 4. Evidence, mechanisms and adjudications

**Anchors.** Re-read at adjudication: the plan dates, 19 and six months, 57 and no export, 31 August, app 6%, 31 bounces, no switch, usage records. Re-read at synthesis: all of `task.md`, including 38%, $410,000, $3,100 and steps 2 and 3.

**Calculations.** 0.38 × 410,000 = 155,800 per month; 3,100 / 155,800 = 2.0%. Average 155,800 / 212 ≈ $735 against 254,200 / 1,688 ≈ $151. 20 May to 30 November = 194 days. 1 September to 30 November = 91 days.

**Principle check, single date against gate or shim** (recorded before the ruling). First Principles: notice duties are met by one later date with no new state; a per-caller gate is needed only for differing end dates or to cut exposure after 31 August. SRP: a gate would own admission only; translation and export have separate owners. DRY: one caller list from usage records and notice dates. A shim adds a rebuild on the request path, cost unknown, and needs an owner and removal with v1.

| Challenge | Ruling | Effect |
| --- | --- | --- |
| Shim feasibility unshown; one untranslatable call keeps old runtime (Larrynator) | Accepted | Shim is a study option at Low confidence only |
| Translation may itself count as withdrawal (Larrynator) | Accepted as open question | In legal read |
| Separate gate from translator and export (Larrynator, Moebot) | Accepted | Curlytron conceded |
| Forgone saving is $15,500, not $18,600 (Larrynator) | Accepted | F-05 corrected |
| Send notice now, not "by 1 June" (Curlytron) | Accepted | First Strike |
| Export and exit gates need latest-answer date and owner (Curlytron, Moebot) | Accepted | Dates in G3, G8 |
| Default-deny list does reduce exposure (Curlytron) | Revised | Limits who reaches v1; not a patch; nothing against pre-authentication flaws |
| Notice dates alone do not justify a gate (Moebot) | Accepted | Gate not committed |
| "At most 181 reached" too strong (Moebot) | Accepted | F-06 is a risk to verify |
| One firm date for all, sent now | Accepted | All three; 1 December proposed |
| Study due 10 June, unfinished = no | Accepted | No automatic shutoff; waivers not primary fallback |

**Rulings on points raised after the lock**

- **1 December over 30 November** (Curlytron): the difference is margin for proof of delivery. Each margin day adds unpatched exposure.
- **Export checkpoint 1 September.** Alternatives: about 2 September (Larrynator), 1 October (Moebot, phase 2). 1 September leaves 91 days.
- **Quiet period at least 35 days.** Curlytron proposed 45. Longer if call cycles require; the cycles are unknown.
- **Go/no-go 17 November** (14 days before the date). Moebot proposed 24 November.
- **31 May delivery boundary: Revised.** Larrynator stated receipt after 31 May pushes past 1 December. By calendar months, receipt on 1 June still gives 1 December. Keep 31 May as the proof target; set the date from the clause's own counting.
- **Missed go/no-go: preference stated, choice left to the decision owner.** Larrynator: automatic 30-day extension plus executive escalation. Moebot: executive must confirm or announce a new date, never a silent slip. The brief prefers the latter and asks for the choice in advance. Larrynator's limit of 90 days per extension is retained.
- **Customer-facing export target.** Curlytron would state a 1 September target; Moebot would not promise a feature. The brief gives customers only the 15 June answer date.
- **Update prompt.** Curlytron suggested releasing one now; per Larrynator, forced-update support helps later retirements, not installed old releases.
- **F-18, added by the orchestrator.** Plan step 2 promises an error; step 3 removes servers a day later. Proposals to stop servers while watching attempted calls need something still able to answer and log. Where the response would be served from is unknown.

**Alternatives not adopted:** routing shim with translation and export job (unproven); immediate per-customer gate (conditional under G5); non-contracted shutoff on 31 August (needs a gate and an export answer that do not exist); gating retirement on export shipping with no date (unbounded unpatched service).

### 5. Finding dispositions and coverage

Basis is shown in section 2. "Source-Checked" covers the supplied-fact anchor, not the inferred consequence.

| ID | Aliases | Support | Adjudication and history | Disposition |
| --- | --- | --- | --- | --- |
| F-01 | L1, C-A, M-1 | Source-Checked | Accepted | Action planned |
| F-02 | L2, C-D, M-2 | Source-Checked | Accepted; remedy revised | Action planned |
| F-03 | L3, C-A, M-4 | Source-Checked | Revised: gap depends on no full waiver; runtime and v1 retirement separable | Action planned |
| F-04 | L4, C-E, M-3 part | Source-Checked | Accepted | Action planned |
| F-05 | L5, C-C | Source-Checked | Revised: forgone saving corrected | Action planned |
| F-06 | L6, C-F, M-5 | Source-Checked | Revised: risk to verify | Action planned |
| F-07 | L7, M-7, C-B | Source-Checked | Revised: compare gate with keeping v1 on for all | Action planned |
| F-08 | L8, C-G, M-3 part | Source-Checked | Accepted; P1 once disable is split from delete | Action planned |
| F-09 | L9, C-H, M-6 | Source-Checked | Accepted; gates gained dates and owners | Action planned |
| F-10 | L10 | Unreviewed | Pending | Action planned |
| F-11 | M-8 | Unreviewed | Pending | Action planned |
| F-12 | C-I, M-9 | Unreviewed | Pending | Action planned |
| F-13 | N-1 | Source-Checked | Accepted | Action planned |
| F-14 | M-10 (parent F-01) | Source-Checked | Accepted | Action planned |
| F-15 | C-J (parent F-08) | Source-Checked | Accepted | Action planned |
| F-16 | C-K | Unreviewed | Pending, gated | Action planned |
| F-17 | M-11 (parent F-02) | Source-Checked | Accepted as risk to manage; no named acceptance | Action planned |
| F-18 | Orchestrator | Source-Checked | Accepted on anchor re-read; not persona-reviewed | Action planned |

**Coverage.** Inspected: the three plan steps, the author's rationale and all supplied facts. Not inspected: contracts, code, runtime, API routes, app behaviour, usage data, terms of service (none supplied). Nothing was executed.

### 6. Unresolved disagreements and remaining blind spots

- Open choice: the default when the go/no-go is missed (section 4).
- Unknown and decision-relevant: clause wording and counting; overlap among the 19, the 57 and the 31; revenue of the 19 and the 57; upgrade effort and extended support; whether v2 covers every other v1 call; app authentication and failure behaviour; request-time caller identity; what stopped servers still bill and whether they restart reliably.
- Not examined: whether contract holders outside current v1 callers hold the same clause.
- Limits: possibly shared model family; phase 3 artifacts, synthesis rulings, G10 and cell A5 had no cross-review.
