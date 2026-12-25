# Support access to customer data: review of the draft policy

## Decision Brief

### Recommendation

**Do not adopt the draft, on Monday or later.** Instead, keep engineers running queries for now, and build a narrow support page that opens to support only after the checks below pass.

### What decides it

| Rank | Problem | What it causes | How it is known |
|---|---|---|---|
| 1 | Contracts with 60 business customers limit access to "the supplier's engineering staff". The draft gives all 38 support agents access, 12 of them from an outside contractor. | From Monday, people the wording appears to exclude could read those customers' data. Showing fewer fields does not change who sees it. | The wording is given. The conflict is reasoned from it. Its legal effect is unknown. |
| 2 | Access covers the whole live database, including free-text notes where some customers wrote about their health. | Far more is open than the need: five question types make up 82% of about 140 monthly requests, and the database can limit tables and columns. | Given in the task. |
| 3 | "Customers they are helping" is not enforced. Queries are recorded but nobody reads them. Review is yearly, by the support manager, who also benefits. | Misuse could go unnoticed. | The facts are given; the consequence is reasoned. How likely misuse is remains unknown. |
| 4 | About a third of agents leave each year (about 13, if that rate applies to these 38). Accounts are closed by hand, "usually within two weeks". | Former staff, including contractor staff, can keep live access, with no stated upper limit. | Given and calculated. |

The delay is real: a ticket needing data takes a median 26 hours, 19 of them waiting for an engineer. But engineering spends about 45 hours a month on about 140 requests, roughly 19 minutes each (calculated), so most of the delay is queueing. "That wait is gone" is not shown: it assumes agents can query correctly, and 26 minus 19 is not a new median.

Limiting the draft's direct access to certain tables and columns would not be enough. It could hide the notes, but would not limit which customers are read, settle the contracts or fix leaver accounts.

### What to do

None of the fixes or checks below has been tried.

**Now**
1. Tell the support manager that no access will be granted on Monday.
2. Ask the contract owner for a written reading of the actual clauses. It must say "permitted" or "prohibited" for each of: employed agents, contractor agents, a support page, and today's practice of engineers passing query results to support.
3. Name an engineer, with a backup, to take support queries in a daily slot (45 hours a month is about 2 hours per working day). Treat this as a trial, not a same-day promise.
4. Measure the wait and ticket close time under that slot for 4 weeks.

**Before committing to the two-week build**

5. Confirm that records belonging to the 60 customers, including their individual users, can be reliably identified.
6. Confirm that the ticket system can give the page each ticket's state, assigned agent and a trustworthy customer link.
7. Revise the two-week estimate to include customer clearance, ticket binding and expiring access. It is one engineer's estimate and is not stated to cover them.

**Name the owners**

8. Name the person who marks each customer account as cleared for support (the contract owner's function).
9. Name an engineering owner for the page and its field list.
10. Name an owner for page access.
11. Name a person to read the lookup records.
12. Set how often that person reads them. The support lead and a second person who does not run the team decide this.
13. Set how long page access lasts before it expires unless renewed. No period is given; the access owner decides.
14. Require the contractor, in writing, to give notice when an agent leaves.
15. Set how quickly a new customer account must be classified. The clearance owner decides.

**Build the page**

16. Give each agent an individual sign-in, with no direct database accounts.
17. Show only the named fields needed for order status, last payment, plan history, login history and email delivery. Never show notes or other free text, or another customer's data.
18. Limit the page's own database account to those tables and columns.
19. Show nothing unless the customer, and every linked account, is positively marked "cleared for support". New, unknown, conflicting or failed lookups go to engineering. Check the mark on every request.
20. Accept only an open ticket assigned to that agent and belonging to exactly one customer, with no customer search.
21. Accept a ticket's customer link only if it comes from the customer's own contact. Send links made by agents to a named reviewer.
22. Record agent, customer, ticket, fields and time before showing data, in a store agents cannot alter. If recording fails, show nothing.
23. Make page access expire unless a named person renews it, using the contractor's current roster for contractor agents.
24. Close page access when an agent leaves.

**Check before opening to support**

25. With a support test account, try direct database queries, the notes field and every field outside the list. All must be refused, the five questions must still be answered, and each lookup must be traced to one person.
26. Match the marked customers and users against the signed contracts. All 60 must be mapped, with no unmapped users.
27. Try a restricted customer, a user under one, a record with no mark, one marked unknown and a cleared one. Only the cleared one may show data. If the written reading permits support access to restricted customers, the first two may show data too.
28. Try no ticket, a closed ticket, another agent's ticket, another customer's ID, a ticket an agent created or relinked, and a failed record write. Each must show nothing, or for the agent-made link, go to the reviewer first.
29. Make one valid lookup. The named reader must find it in the records.
30. With an employee and a contractor test account, close one on notice and let one expire. Both must be refused.
31. Create a new customer account. It must be hidden, go to engineering, reach the clearance owner, and be classified within the set time.

| Stage | What must be true first | How to undo |
|---|---|---|
| Daily engineer slot | Nothing blocks it from starting. Whether passing results to support is allowed for the 60 customers is still open (step 2). | Stop the slot |
| Build | Steps 5 and 6 answered | No customer access has been opened yet |
| Open page to support | Steps 2 and 8–15 done; steps 25–31 pass | Turn off support access to the page |

| Result | What to do |
|---|---|
| Contract reading permits support and contractor access | Those customers may be marked cleared, for the agent groups permitted |
| Reading prohibits it, is silent or has not arrived | Keep those customers hidden; engineering handles their whole ticket |
| Reading prohibits today's passing of results | Escalate; the engineer slot is then not a safe route for those customers |
| Restricted records cannot be identified | Do not open the page to support for any customer |
| Tickets cannot be bound to customers | Do not open the page unless a named owner explicitly decides otherwise |

**Can follow later**
- Set a load limit on page queries.
- Count requests the page cannot serve each month (about 25 expected, more while customers are hidden).
- Measure the wait after launch and compare medians directly.

After launch, repeat steps 27 and 30 on every new or changed business contract and every page change. If either fails, turn off support access to the affected records.

### What would change this

- Contracts that permit or are amended to permit support access would remove the main conflict and the need to hide those customers. The draft would still be too broad and poorly controlled.
- A short measured wait under the daily slot would reduce what the page adds.

### What this rests on

This rests only on reading the supplied draft, the manager's statement and the listed facts. No contract, law, database, ticket system or sign-in system was examined, and nothing was run.

The full findings, evidence and test cases are in the Review Record below, including lower-priority detail on each.

## Review Record

### 1. Verdict and scope

- **Verdict:** reject the draft as written; conditional replacement (engineer route now, gated five-question page).
- **Mode:** A, relayed isolated workers. **Roster:** Larrynator, Curlytron, Moebot. No required contribution missing. Shempomatic not activated: the facts already named concrete alternatives.
- **Model-family mix:** not recorded; do not treat agreement as cross-family corroboration.
- **Artifact:** `task.md` as supplied (no version identifier). **Anchoring:** Hybrid. **Stage:** adoption. **Breadth:** focused policy review.
- **Phases:** 1A, 1B, adjudication, Phase 3. 1C not applicable; Phase 2 skipped (No Material Friction).
- **Achieved scope:** Source-Checked for the texts behind F-01 to F-04 and F-10 only. All remedies and checks are Proposed; none executed.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
|---|---|---|---|---|
| F-01 / P0 / 1A | Support access conflicts with engineering-only clause | Written reading; hide by default | Conflict Inferred; G1, G4 | Medium-High conflict, Low legal effect |
| F-02 / P0 / 1A | Whole-database standing read exceeds need | Page with named fields | Observed; G2 | High |
| F-03 / P1 / 1A | Permission without control or detection | Ticket binding, named reader | Facts Observed; G5 | High facts, Medium exposure |
| F-04 / P1 / 1A | Leavers keep access, no upper bound | Expiry, closure, contractor notice | Observed/Inferred; G6 | High |
| F-05 / P2 / 1A | Benefit overstated | Measure wait and close time | Inferred; later hardening | High arithmetic, Low wrong answers |
| F-06 / P2 / 1A | Queries may load production | Load limit | Assumed; later hardening | Low |
| F-07 / P1 / 1A | No alternative compared; delay is queueing | Engineer slot trial; page | Inferred; 4-week measure | Medium |
| F-08 / P1 / 1A | Page unsafe without controls | Display rule | Inferred; G2, G5, G6 | Medium |
| F-09 / P1 / 1A | No accounts, use, export, contractor, misuse rules | Individual accounts; terms still to write | Observed omission; partly G2, G6 | Medium |
| F-10 / P1 / 1B | Restricted customers may not be identifiable | Positive clearance mark, owner | Inferred; G3, G4 | Medium; feasibility Unknown |
| F-11 / P1 / 3 | Agent-made ticket links bypass binding | Customer-originated link or review | Inferred; G5(f) | Medium; feasibility Unknown |
| F-12 / P2 / 3 | Default deny hides new accounts | Owner classifies within set time | Inferred; G7 | Not rated; no persona review |

**F-09 residual:** the page removes export of raw data only to the extent it offers none; written permitted uses, export/copy rule, contractor terms and misuse response are not covered by any gate or brief step other than the departure notice. They matter most if raw access is reconsidered. Whether they must precede the page is an open owner decision.

**Dissent:** no open disagreement recorded on the verdict. Refinements and their rulings are in section 4. Later-added wording (F-11, F-12, the consolidated gates) was not returned to the personas, so no "consensus" label is applied.

### 3. Decision gates and First Strike

**First Strike:** the contract owner's written reading (G1). It decides whether 60 customers can appear on any support route, and whether today's relay is acceptable.

All gates block opening the page to support. G1 to G6 come from Moebot's Phase 3, with cases merged from Curlytron and Larrynator. G7, G5(f) and the G2 free-text check were consolidated or added by the orchestrator; G7 had no persona review. All are Proposed.

| Gate | Finding | Method | Pass criterion | Decides | If it fails |
|---|---|---|---|---|---|
| G1 Contract | F-01 | Written reading of actual clauses | Employees, contractor agents, page, relay: each explicitly permitted or prohibited | Contract owner | Prohibited or silent: no support view; relay prohibited: escalate |
| G2 Scope | F-02, F-08 | Support test account probes database and fields | Cases below | Engineering owner | No launch |
| G3 Identification | F-10 | Reconcile marks against signed contracts | 60 of 60 mapped; zero unmapped users | Contract owner and engineering | Page closed to support |
| G4 Refusal | F-10, F-01 | Customer record cases | Cases below | Engineering owner | No launch |
| G5 Binding and trace | F-03, F-08, F-11 | Ticket and log cases | Cases below; reader and cadence named | Support lead and a second person not running the team | No launch; unbindable tickets need an explicit owner decision |
| G6 Leaver | F-04, F-08 | Employee and contractor test accounts | Closed and unrenewed both refused; expiry period and notice duty written | Access owner | No launch |
| G7 New accounts | F-12 | Create a new account | Hidden, routed to engineering, reaches owner, classified within set limit | Clearance owner | No launch |

- **G2 cases:** direct database query, notes field, every non-listed field (all fields outside the five-question list) refused; the five answers contain no free text or other customers' data; all five questions still answered; each lookup attributed to an individual, not a shared account.
- **G4 cases:** (a) restricted customer, (b) user under one, (c) marker missing, (d) marker unknown, (e) permitted customer. (a) to (d) return no data; (e) is shown. (a) and (b) apply unless G1 permits.
- **G5 cases:** (a) no ticket, (b) closed ticket, (c) another agent's or customer's ticket, or another customer ID by any route, (d) valid ticket, logged with agent, customer, ticket, time and found by the reader, (e) failed log write, (f) agent-created or relinked ticket. (a), (b), (c), (e) show nothing; (f) is refused or held for the named reviewer.
- **G6 control:** a grant with expiry set in the past is refused.

**Display rule** (default deny, evaluated on every request; first failure or unknown stops):

```
0 RELEASE   owned clearance marking exists and records are classifiable  else page closed to support
1 AGENT     individual sign-in, active, unexpired                        else deny
2 TICKET    open, assigned to this agent, exactly one customer           else deny
3 CUSTOMER  positively PERMITTED, record and every linked account        else engineer route
4 FIELDS    one of five questions; named fields; never notes             else engineer route
5 LOG       agent, ticket, customer, fields, time written first          write fails: show nothing
```

**Later Hardening:** 4-week measures of wait and close time on the slot and after launch (medians, not subtracted); page load limit (F-06); monthly count of unserved requests; reporting of sampled log findings.

**Rerun:** G4 and G6 on every new or changed business contract and every page change; failure turns off support access to affected records.

### 4. Evidence, mechanisms and adjudications

**Anchors re-read at adjudication:** `task.md:7-10` (draft), `:12` (manager's case), `:16-23` (facts). Text behind F-01, F-02, F-03, F-04 and F-10 matched.

**Decisive mechanisms**
- F-01: items 1-2 (`task.md:7-8`) against `:19` and `:18`. A limit on who may see is not met by narrowing what is seen.
- F-02: `:7` against `:16`, `:17`, `:21`.
- F-03: `:8`, `:9`, `:20`.
- F-04: `:9`, `:18`.

**Principle check** (page, customer clearance and ticket binding). First Principles: the need is to answer a ticket, not read a database; the page removes raw browsing and notes, binding narrows customers, and the clearance mark exists because of the contracts. SRP: the contract owner sets clearance, the page enforces it, one named person reads records. DRY: one clearance mark, one field list; database limits on the page's account are a justified second layer. New state is accepted only with deny-when-unknown.

**Rulings after 1B**

| # | Challenge | Ruling |
|---|---|---|
| 1 | Excluding customers by row is not established (all three) | Accepted; F-10 added |
| 2 | A field list limits fields, not customers | Accepted; ticket binding required, feasibility Unknown |
| 3 | Engineer slot is not equivalent to direct access | Accepted; trial only |
| 4 | Answers attached to tickets create stored copies | Accepted; variant not recommended without knowing readers and retention |
| 5 | "Same-day removal" is a promise, not a mechanism | Accepted; expiry, named renewer, contractor notice |
| 6 | "Open up to about a year" overstates the bound | Accepted; no upper bound stated |
| 7 | Contract reading must cover today's relay | Accepted; relay shown neither clean nor in breach |
| 8 | Engineer route needs a permanent owner | Accepted |
| 9 | 26 account-weeks a year is only illustrative | Accepted |
| 10 | Averages are not arrival patterns | Accepted |
| 11 | Page is standing access to every customer | Revised; true with free search, removed by binding if the ticket system allows |

**Phase 3 rulings:** Larrynator's l-11 and Curlytron's curl-11 registered together as F-11. Moebot's moebot-11 (restricted list needs a named maintainer) merged into F-10. A positive "cleared for support" mark was selected over an exclusion list, so unknown records are hidden. Moebot's fallback (close the page to all if G1 or G3 cannot be answered) was revised: an unidentifiable set (G3) still closes it to all, but with identification working, an unanswered G1 keeps only the restricted customers hidden. The trace records that this fallback was revised but not the revised wording; the wording here is reconstructed at synthesis from the G1 failure action and the deny-by-default mark. F-12 and G7 were added; the trace does not record G7's criterion, which was written at synthesis.

**Alternative not recommended:** direct access limited to tables and columns. It can drop notes, but does not limit which customers are read, does not address F-01 and leaves F-05.

**Payback:** a worker's estimate assumed about 80 engineer-hours for the build and proportional time savings. Neither premise is supplied, so it does not support this decision.

### 5. Finding dispositions and coverage

| ID | Parent / aliases | Support; adjudication | Disposition | History |
|---|---|---|---|---|
| F-01 | l-1, curl-1, moebot-1 | Source-Checked; Accepted | Unresolved, gate G1 | Remedy extended to every support route |
| F-02 | l-2, l-9, curl-6, moebot-2 (scope) | Source-Checked; Accepted | Action planned | Field list limits fields, not customers |
| F-03 | l-3 part, curl-5, moebot-2 part, moebot-7 | Source-Checked; Accepted | Action planned | Misuse reachability Unknown |
| F-04 | l-3 part, curl-4, moebot-3 | Source-Checked; Revised | Action planned | Unbounded tail; 26 account-weeks illustrative; closure already applies to today's accounts |
| F-05 | l-5, l-6 part, curl-7, moebot-4 | Unreviewed; Pending | Action planned | Post-change time unknown |
| F-06 | l-6 part, curl-9, moebot-5 | Unreviewed; Pending | Deferred to later hardening | Replica and limits unknown |
| F-07 | l-4, curl-2, curl-3, curl-8, moebot-9 | Unreviewed; Revised | Action planned | Page removes notes by design; engineer route serves contracted customers subject to G1; slot is a trial; ticket-attachment variant creates copies |
| F-08 | l-7, l-8, moebot-8, curl-2 conditions | Unreviewed; Revised | Action planned | Needs ticket binding; about 25 requests a month remain |
| F-09 | moebot-6 | Unreviewed; Pending | Unresolved (written terms) | See residual in section 2 |
| F-10 | parent F-01; l-10, curl-10, moebot-10, moebot-11 | Source-Checked; Accepted | Unresolved, gate G3 | Maintainer requirement merged |
| F-11 | parent F-08; l-11, curl-11 | Unreviewed; Pending | Action planned | Registered after Phase 3 |
| F-12 | parent F-10; orchestrator | Unreviewed; Pending | Action planned | Registered after Phase 3 |

F-11 and F-12 parent links, and the F-12 priority, were set at synthesis. No finding was rejected. No risk has been accepted by anyone.

**Coverage.** Inspected: all of `task.md`. Not assessed: law, contract text beyond the quoted words, database product, replica, ticketing and sign-in systems. No searches outside the supplied text, no checks executed.

### 6. Unresolved items and blind spots

- Legal effect of the clause, and any duties attached to health remarks: not supplied. A privacy owner should be told that notes contain health information, and whether agents already see notes elsewhere is unknown.
- Share of the 140 requests that concern the 60 customers: unknown, so the page's saving is unknown.
- Feasibility of customer identification, ticket binding and expiring sign-in: unknown.
- Whether agents can query correctly, and time to close after any change: unknown.
- Model-family independence is not recorded.
