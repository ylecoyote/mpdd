# Review: Support access to customer data

## Decision Brief

### Recommendation

**Do not adopt the draft, on Monday or later, in its current form.** Keep engineers running the queries, try a faster engineering queue now, and build the narrow support page. Open that page to support only after the contract, identification and access checks below pass.

### What decides it

| Rank | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | Contracts with 60 business customers limit access to their data to "the supplier's engineering staff". The draft gives it to 38 support agents, 12 of them an outside contractor's. | From the first day, people the quoted wording appears to exclude can read that data. Limiting fields does not change who reads it. | Wording given in the task. The conflict is reasoned; the full contracts have not been seen. |
| 2 | The draft opens the whole live database, although five kinds of question make up 82% of requests. | Every agent can read any customer, including free-text notes where some customers wrote about their health. | Given in the task. |
| 3 | "Customers they are helping" is not enforced, queries are recorded but nobody reads them, and access is reviewed once a year by the manager who wants it. | Improper lookups can go unnoticed. | Given in the task; the consequence is reasoned. |
| 4 | About a third of agents leave each year and accounts are closed by hand, "usually within two weeks". | Leavers, including contractor staff, can keep live access, with no stated upper limit. | Given in the task. |

**The speed problem is real but does not require this access.** 45 engineering hours over 140 requests is about 19 minutes each, while a ticket waits 19 hours (calculated). Most of the delay therefore appears to be queueing (reasoned). Also, 26 hours minus 19 does not show that tickets will close in 7: these are medians, and nothing shows agents can write correct queries.

### What to do

**Now**

1. Withdraw the Monday start.
2. Ask whoever is responsible for the 60 contracts for a written reading of the actual clauses on four cases: support employees, contractor agents, a restricted support page, and today's practice of engineers passing results to support. Each must come back as explicitly permitted or prohibited. Silence counts as prohibited.
3. If today's practice is prohibited, escalate it at once. Engineers would then need another way to answer those customers.
4. Start a trial of a named daily engineer slot, with a named backup, for these requests. About 45 hours a month is roughly 2 hours per working day. The engineering lead sets the response target.

**Before committing the two weeks**

5. Confirm that the records of the 60 customers, including their individual users, can be identified. No such marker or list is mentioned in the task.
6. Name who keeps that marking current.
7. Decide how new accounts get marked. Without a rule, every new customer stays hidden and their requests go back to engineers.
8. Confirm that the ticket system can give the page a ticket's status, assigned agent and customer.
9. Re-estimate the build. The two-week figure is one engineer's estimate for showing only the needed fields; it is not known to cover the safeguards below.

**Build the page**

It shows a record only when all of these hold, checked on every request:

10. Require an individual sign-in that expires unless a named person renews it. The access owner sets the period.
11. Require an open ticket assigned to that agent, with the customer taken from the ticket and no free search.
12. Require the customer and every linked account to be positively marked "cleared for support". Missing, unknown, conflicting or failed lookups show nothing and go to engineers.
13. Show only the named fields for the five questions, never the notes.
14. Record agent, customer, ticket, fields and time before showing anything. If the record cannot be written, show nothing.
15. Stop agents from creating or relinking a ticket to any customer they choose, or send such links to a named reviewer.

**Set the rules**

16. Name someone outside the support manager's team to read the access records with the support lead, and set how often.
17. Require the contractor to report each departure, within a stated time.
18. Write into the policy the permitted uses, the rule on copying or exporting data, the contractor's obligations and the response to misuse.

| Stage | Must be true first | How to undo |
|---|---|---|
| Engineer slot trial | Engineering commits the person and backup | End the slot |
| Build the page | Steps 5, 6, 8 and 9 done | Stop work |
| Open the page to support | Every check below passes | Turn support access off; data already seen cannot be unseen |
| Show the 60 customers on the page | The contract reading permits it | Remove their clearance |

**Checks before opening the page**

19. Test with a support account that direct database queries, the notes and every unlisted field are refused, while all five questions can still be answered.
20. Match the marking against the signed contract list: all 60 contracts mapped and no unmapped user.
21. Test that a restricted customer, a user under one, an unmarked record and an unknown marker all show nothing, and that a cleared customer is shown. The first two refusals apply unless the contract reading permits access.
22. Test that no ticket, a closed ticket, another agent's ticket, a self-made or relinked ticket (unless reviewed) and a failed record write show nothing.
23. Check that the named reader can find a valid lookup in the records.
24. Test with one employee and one contractor account that both a closed account and an expired one are refused.

Any failed check keeps the page closed to support. If tickets cannot be tied to lookups, a named owner must decide explicitly what replaces that control before launch. Repeat the marking and refusal checks after every new or changed business contract and every page change.

**Can follow later**

- Measure waiting and closing time for four weeks on the engineer slot and again after launch.
- Limit the load page queries can put on the database.
- Count the requests the page does not cover (about 25 a month).

### What would change this

- **The contracts permit support access.** The first problem goes away, but the whole-database scope, lack of oversight and slow account closure still rule out the draft.
- **The 60 customers cannot be identified.** The page should not open to support while the contracts bar or do not clearly allow their data. The engineer route continues.
- **The engineer slot removes most of the wait.** The case for building the page becomes weaker and should be weighed against its build and upkeep.

A version of the draft limited to certain tables and columns is not enough: it can hide the notes but does not limit which customers an agent reads.

### What this rests on

Only the text of the task was examined; no system, contract or law was inspected and nothing was run. The page design and the checks are proposals that have not been tried.

The full findings, evidence and test cases are in the record below, including the lower-priority items.

---

## Review Record

### 1. Verdict and scope

Reject the draft as written. Mode A, relayed isolated workers: Larrynator, Curlytron, Moebot. Shempomatic not activated, because the supplied facts already name the alternatives. Model-family mix: not reported to the orchestrator; treat as possibly shared. Artifact: task.md as supplied. Breadth: focused. Stage: adoption. Evidence reached: Requirements-Reviewed; implementation unverified. Phases run: 1A, 1B, adjudication, 3. Phase 2 skipped (No Material Friction); 1C not applicable.

### 2. Prioritized action plan

| ID / Priority / Round | Finding | Remediation (all Proposed) | Evidence | Confidence / dissent |
|---|---|---|---|---|
| F-01 / P0 / 1A | Contract limit against support access | Written reading; deny by default | Inferred from observed text | Medium-High conflict; legal effect Low |
| F-02 / P0 / 1A | Whole database and notes exposed | Named-field page, no notes | Observed | High |
| F-03 / P1 / 1A | No enforcement or detection | Ticket binding, log, independent reader | Observed; consequence Inferred | High facts |
| F-04 / P1 / 1A | Leavers keep access | Expiring access, contractor notice | Observed/Inferred | High |
| F-05 / P2 / 1A | Benefit overstated | Measure wait and close time | Inferred | High arithmetic, Low wrong answers |
| F-06 / P2 / 1A | Load on live database | Query limit | Assumed | Low |
| F-07 / P1 / 1A | No alternative compared | Queue trial and page | Inferred | Medium |
| F-08 / P1 / 1A | Page unsafe without controls | Display rule below | Inferred | Medium |
| F-09 / P1 / 1A | Uses, export, contractor, misuse rules absent | Write them into policy | Observed omission | Medium |
| F-10 / P1 / 1B | Restricted records not identifiable | Owned positive marker | Inferred | Medium; feasibility Unknown |
| F-11 / P1 / 3 | Ticket binding can be walked around | Restrict or review ticket links | Assumed | Medium |
| F-12 / P2 / synthesis | Default deny hides new accounts | Marking rule at account creation | Inferred | Medium; no persona review |

Remediation principle check (page, marker, ticket binding, expiry):
- First principles: the need is answering a ticket, not reading a database. The page removes raw browsing; ticket binding narrows customers.
- SRP: the contract owner owns the marker, the page enforces it, a named reader reviews records.
- DRY: one marker and one field list. Database column limits on the page's own account are a justified second layer.
- Cost: the marker, expiry and ticket link are new state and coordination. Accepted only with deny-when-unknown and named owners. The marker would be unnecessary if contracts were amended to permit support access.

Display rule (Proposed), evaluated in order on every request, stopping at the first failure or unknown:

```
0 RELEASE   restricted-status marking exists and G3 passed, else page not opened to support
1 AGENT     individual sign-in, active, unexpired
2 TICKET    open, assigned to this agent, exactly one customer, trustworthy link
3 CUSTOMER  positively PERMITTED for the record and every linked account (never "absent from a list")
4 FIELDS    one of the five questions, named fields only, never notes
5 LOG       written first; write failure shows nothing
```

A contract change takes effect on the next request. Requests refused at 3 or 4 go to engineering, whose own relay of results is subject to G1; if barred, engineering answers the whole ticket without relaying results.

### 3. Decision Gates and First Strike

All Proposed, none executed. G1-G6 were written by Moebot in Phase 3, with additions marked; G7 is the orchestrator's and had no persona review.

| Gate (findings) | Method | Pass | Decides | If it fails | Value |
|---|---|---|---|---|---|
| G1 (F-01) | Written reading: employees, contractor, page, current relay | Each explicitly permitted or prohibited | Contract owner | No support view of those customers; escalate a barred relay | Settles the deciding question |
| G2 (F-02, F-08) | Support test account tries direct query, notes, every unlisted field; lookup attribution | All refused; five questions answered; individual attributed | Engineering owner | No launch | Proves scope limit |
| G3 (F-10) | Reconcile marking with signed contracts | 60 of 60 mapped, no unmapped user; marker owner named | Contract owner, engineering | Page closed | Cheap before build |
| G4 (F-10, F-01) | Open cells R1-R5 | R1-R4 refused with no data, R5 shown | Engineering owner | No launch | Proves deny default |
| G5 (F-03, F-08, F-11) | Cells T1-T7 | As listed | Support lead plus independent reader | No launch; unbindable tickets need explicit owner decision | Proves binding and trace |
| G6 (F-04, F-08) | Cells L1-L4 | All refused; expiry period and contractor notice written | Access owner | No launch | Fails closed on leavers |
| G7 (F-09) | Read the revised policy text | Uses, export rule, contractor terms, misuse response present and approved | Policy owner (to be named) | Not adopted | Closes omissions |

Cells (one execution each; finite tests show only zero failures over these cells):
- G4, 5 cells: R1 restricted customer; R2 user under one; R3 marker missing; R4 marker unknown; R5 permitted customer. R1-R2 refusal applies unless G1 permits.
- G5, 7 cells: T1 no ticket, refused; T2 closed, refused; T3 another agent's or customer's ticket, refused; T4 agent-created or relinked ticket, refused or held for review (addition from F-11); T5 log write fails, nothing shown (from Larrynator's checks); T6 valid ticket, shown; T7 reader finds T6 with agent, customer, ticket and time; reader and cadence named.
- G6, 4 cells: {employee, contractor} x {closed on notice, unrenewed}: L1-L4 all refused.

Re-run G3 and G4 on every contract change and page change.

**Later hardening:** wait and close-time measurement over 4 weeks (report medians, do not subtract them); page query load limit (F-06); count of unserved requests; sampling cadence tuning.

**First Strike:** request the written contract reading (G1). It costs one request and decides who may see the 60 customers' data under any design, including today's.

### 4. Evidence, mechanisms and adjudications

Anchors re-read at adjudication: task.md:7-10, :12, :16-23. They support the text claims in F-01 to F-05, F-07 and F-10.

Rulings after 1B (details in out/adjudication.md):

| Challenge | Ruling | Effect |
|---|---|---|
| Row exclusion not established (all three) | Accepted | F-10 added |
| Field list does not limit customers | Accepted | Ticket binding required |
| Queue slot not equal to direct access | Accepted | Slot is a trial |
| Answers attached to tickets create copies | Accepted | Variant not recommended |
| "Same-day removal" is only a promise | Accepted | Expiry and contractor notice |
| Leaver exposure has no one-year cap | Accepted | F-04 narrowed |
| Contract reading must cover current relay | Accepted | G1 case added |
| Queue route needs a permanent owner | Accepted | It remains the route for barred customers |
| 26 leaver account-weeks a year | Accepted | Illustration only; not used |
| Same-day slot from average volume | Accepted | Backup and measurement added |
| Page is standing access to every customer | Revised | True with free search, not if ticket-bound |

Rulings on items raised after the lock:
- Ticket creation or relinking (Larrynator l-11, Curlytron curl-11): registered as F-11; reachability Unknown; covered by cell T4.
- Restricted list needs a named maintainer (moebot-11): merged into F-10 history; covered by G3.
- Positive marker instead of exclusion list (Curlytron, Larrynator): selected. It introduces F-12, noticed at synthesis.
- Page closed to all support if G1 or G3 cannot be answered (moebot): revised. G3 failure closes the page; an unanswered or prohibitive G1 bars the affected customers, which G3 and G4 enforce.

Rejected alternative: table and column-limited direct access. It addresses part of F-02 only, not F-01 or F-05.

Payback was estimated by two workers at about two to three months, assuming two weeks is about 80 engineer-hours and saved time tracks the 82% share. Excluded customers and added safeguards make this unreliable, so the brief omits it.

### 5. Finding dispositions and coverage

| ID | Adjudication | Disposition | Aliases / history |
|---|---|---|---|
| F-01 | Accepted | Unresolved (G1) | l-1, curl-1, moebot-1 |
| F-02 | Accepted | Action planned | l-2, l-9, curl-6, moebot-2 |
| F-03 | Accepted | Action planned | l-3, curl-5, moebot-2, moebot-7 |
| F-04 | Revised | Action planned | l-3, curl-4, moebot-3; no upper bound |
| F-05 | Accepted | Action planned | l-5, l-6, curl-7, moebot-4; wrong-answer part Assumed |
| F-06 | Pending | Deferred | l-6, curl-9, moebot-5; no evidence either way |
| F-07 | Revised | Action planned | l-4, curl-2, curl-3, curl-8, moebot-9 |
| F-08 | Revised | Action planned | l-7, l-8, moebot-8 |
| F-09 | Accepted | Action planned (G7) | moebot-6 |
| F-10 | Accepted | Unresolved (G3) | l-10, curl-10, moebot-10, moebot-11 |
| F-11 | Pending | Action planned | l-11, curl-11 |
| F-12 | Pending | Action planned | orchestrator |

Coverage: all draft items, the manager's case and all supplied facts were inspected. Excluded: law, contract text beyond the quoted words, and any system behavior not stated. No searches or checks executed.

### 6. Unresolved disagreements and blind spots

No open disagreement on the verdict. Unknown: the full contract wording; whether records, tickets and sign-in can support the display rule; the share of requests from the 60 customers; achievable queue wait; agents' current access; duties attached to health remarks. Personas did not review the final wording, G7 or F-12, so no finding is labeled consensus.
