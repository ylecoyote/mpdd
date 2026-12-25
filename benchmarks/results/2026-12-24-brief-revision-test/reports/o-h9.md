# Support access to customer data: review of the draft policy

# Part 1: Decision brief

## Recommendation

**Do not adopt the draft, on Monday or later, in its current form.** The delay it targets can be attacked a narrower way: a support page that answers the five common questions, opened to support only after the contract question and the checks below are settled. Engineers keep running queries meanwhile.

## Why

1. **It appears to conflict with 60 customer contracts.** Those contracts limit access to their data to "the supplier's engineering staff". The draft gives all 38 support agents, 12 of whom work for an outside contractor, standing access to the live database. Reading support agents as not being engineering staff is our inference, and the legal effect is unknown because only that phrase was supplied. Limiting tables or columns, or building a page, does not change *who* sees the data.
2. **The access is far wider than the need.** Five question types (order status, last payment, plan history, login history, email delivery) make up 82% of the roughly 140 monthly requests. The draft instead exposes every customer's data, including free-text notes in which some customers wrote about their health. The database can already limit access to chosen tables and columns.
3. **Nothing would catch misuse or reliably remove leavers.** "Look up any customer you are helping" is not enforced. Queries are recorded but nobody reads them, and the only review is yearly, by the support manager. About a third of agents leave each year and accounts are closed by hand, "usually within two weeks", with no stated maximum.
4. **The delay is waiting, not work.** About 45 engineering hours a month across 140 requests is about 19 minutes each, against 19 hours of waiting. Direct access is not the only way to remove that wait. The case also does not show how long a ticket would take afterwards, or that agents can write correct queries.

## What to do

Actions marked **blocking** must be done before support gets any new view of customer data.

1. **First, and blocking: ask whoever owns the contracts for a written reading of the actual clauses.** It should say whether each of these is permitted: support employees, contractor agents, a limited support page, and today's practice of engineers passing query results to support. Today's practice is not shown to be either permitted or in breach. If the reading says it is prohibited, escalate that separately.
2. **Do not start the draft on Monday.** Keep the engineer route. As a trial, give it a named daily engineer slot, a backup, a response target and saved queries, and measure the wait. The effect is untested. Keep this route permanently for whatever the page cannot serve.
3. **Blocking, before committing to the build: confirm three things exist.** (a) A way to mark which customers, including the individual users under business accounts, may be shown to support. (b) Individual sign-ins that can be closed and set to expire. (c) A ticket system that can tell the page a ticket's status, assigned agent and customer. None of these is established.
4. **Blocking: build the page with these limits.**
   - Only the named fields needed for the five questions, never the notes.
   - A customer is hidden unless the contract owner has positively marked them as cleared. New or unclassified customers are hidden.
   - Lookup is by an open ticket assigned to that agent, with no free search. Tickets that agents create or re-point to another customer need a control or a review.
   - Each view is recorded against the individual agent. If the record cannot be written, nothing is shown.
   - Access expires unless a named person renews it. The contractor must be required to report departures.
5. **Blocking: name the people.** An owner for the customer marking, including how quickly new accounts are classified; an owner for access; and a reader of the view records, with a stated frequency, supported by someone who does not run the support team.
6. **Blocking: write the rules.** State permitted uses, copying and export, contractor terms and the response to misuse.
7. **Blocking: test before opening.** Confirm that restricted, unmarked and newly created customers are refused; that closed, missing or other people's tickets are refused; that departed and expired agents are refused; and that a permitted request still works.

The two-week build figure is one engineer's estimate for showing only the needed fields. It is not stated to cover the marking, ticket link, expiry or record-keeping above.

Non-blocking items left to the record: measuring ticket times, limiting database load, counting unserved requests and sampling view records.

## What would change this

- **The contracts permit support and contractor access (or are amended):** the contract objection and the need to hide those customers fall away. The draft would still be too broad and uncontrolled.
- **Customers who must be hidden cannot be reliably identified:** the page should not open to support at all.
- **The ticket system cannot tie a lookup to a ticket:** any agent could look up any cleared customer. A named decision-maker would have to accept that explicitly, or the page waits.
- **The engineer slot brings the wait down enough:** the page becomes less urgent. No target wait has been set.
- **Many requests concern hidden customers:** the page saves less than expected. Their share of requests is unknown.

A version of the draft restricted to chosen tables and columns was considered and is not recommended. It can hide the notes, but it does not limit which customers are read, does not resolve the contract conflict, and leaves leavers holding live access.

## How far to trust it

This is a review of the supplied text only. The draft and facts were read; nothing was run or tested, and no law, full contract, database, ticket system or sign-in system was examined. Three separate reviewers working from the same text all rejected the draft; their agreement is not independent proof, and the models used are not recorded. All proposed fixes are untested designs. The last additions (the review of ticket re-pointing, the handling of new accounts and the combined test list) were not sent back to the reviewers.

*The supporting record follows.*

---

# Part 2: Review record

## 1. Verdict and scope

**Verdict:** reject the draft; conditionally select the restricted support page as the route to pursue (**Design Selected / Implementation Unverified**).

| Item | Value |
| --- | --- |
| Mode | A, relayed isolated workers; anchoring Hybrid; stage adoption |
| Roster | Larrynator, Curlytron, Moebot; none missing |
| Shempomatic | Not activated: the facts already name the concrete alternatives |
| Model-family mix | Not recorded; assume shared-family limitations may apply |
| Artifact | `task.md` as supplied (draft items 1-4, manager's case, facts); no version identifier |
| Breadth | Focused adopt/reject review; not exhaustive |
| Phases | 1A, 1B, adjudication, 3. 1C not applicable. 2 skipped (No Material Friction) |
| Evidence achieved | Text anchors Source-Checked for F-01 to F-04 and F-10; all fixes Proposed; no checks executed |

Anchors re-read at adjudication: `task.md:7-10` (draft), `:12` (manager's case), `:16-23` (facts). Recorded as matching for F-01, F-02, F-03, F-04 and F-10. The verdict rests on F-01 and F-02.

## 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Support access conflicts with "engineering staff" clause | Written contract reading; hide uncleared customers | Text Source-Checked; conflict Inferred; G1, G4 | Medium-High conflict, Low legal effect; three agree |
| F-02 / P0 / 1A | Whole database, including health notes, exceeds need | Named-field page; no notes | Source-Checked; G2 | High; three agree |
| F-03 / P1 / 1A | No enforcement, nobody reads records, yearly self-interested review | Ticket binding, attribution, named reader | Source-Checked; misuse Unknown; G5 | High facts, Medium exposure |
| F-04 / P1 / 1A | Leavers keep access; no stated maximum | Expiring access, renewer, contractor notice | Source-Checked; G6 | High |
| F-10 / P1 / 1B | Restricted customers may not be identifiable | Owned positive "cleared" marker, deny unknown | Inferred from omission; G3, G4 | Medium; feasibility Unknown |
| F-11 / P1 / 3 | Agent-made or relinked tickets defeat ticket binding | Customer-originated link, or named reviewer | Inferred; G5 cell e | Medium; Moebot not asked |
| F-08 / P1 / 1A | Page alone lacks attribution, binding, reader, leaver removal | Conditions in section 4 | Unreviewed; G2, G5, G6 | Medium |
| F-09 / P1 / 1A | No accounts, use, copy, contractor or misuse rules | Written rules with owner | Unreviewed; G8 | Medium |
| F-12 / P1 / 3 | Default deny hides new accounts until classified | Named classifier and time limit | Unreviewed; G7 | Orchestrator only |
| F-07 / P1 / 1A | No alternative compared; delay is queueing | Engineer slot trial; five-question page | Unreviewed; wait Unknown | Medium |
| F-05 / P2 / 1A | Benefit overstated; agent query accuracy unshown | Measure medians after change | Unreviewed | High arithmetic, Low wrong-answer risk |
| F-06 / P2 / 1A | Ad hoc queries may load production | Query load limit | Assumed; Unknown | Low |

## 3. Decision gates and first strike

All gates are **Proposed** and unexecuted. G1-G6 come from Moebot's Phase 3 table with additions from Larrynator and Curlytron; the merged form had no persona review. G7 and G8 were written by the orchestrator and had no persona review. For test gates, the proposed minimum is one run per cell, passing only if every cell passes; repetition counts are an open decision. A failed gate keeps the page closed to support unless stated otherwise.

**G1 Contract (F-01).** Method: written reading of the actual clauses by the contract owner. Cases (4): support employees; contractor agents; support page; today's relay of engineers' results. Pass: each explicitly permitted or prohibited. Silent or prohibited: those customers are not marked cleared. Relay prohibited: escalate. Value: decides who may be served at all.

**G2 Fields and attribution (F-02, F-08).** Method: map each question to tables and columns, then use a support test account. Cells: direct database query refused (1); notes field refused (1); every other field outside the five-question list refused (N cells, N not yet known); each of the five questions answered (5); lookup attributed to an individual, not a shared account (1). Total 8 + N. Owner: engineering.

**G3 Identification (F-10).** Method: reconcile the marked customers and their users against the signed contract list. Pass: 60 of 60 contracts mapped, zero unmapped users, and no record treated as cleared without a positive mark. Owner: contract owner and engineering. Failure: page closed to support for all customers.

**G4 Refusal (F-01, F-10).** Cells (5): a restricted customer; a user under one; a record with no marker; a record marked unknown; a cleared customer. Pass: the first four return no data and the fifth is shown. The first two apply unless G1 permits access.

**G5 Ticket binding and trace (F-03, F-08, F-11).** Cells (7): a, no ticket; b, closed ticket; c, another customer's ID supplied by any route; d, another agent's ticket; e, ticket created or relinked by the agent to an unrelated customer; f, log write fails; g, valid ticket. Pass: a-d and f show nothing; e is refused or goes to a named reviewer before display; g is shown, logged with agent, customer, ticket, fields and time, and found by the named reader. Also required: reader and cadence named, and a log agents cannot alter. Owners: support lead plus a second person who does not run the team. If tickets cannot be bound, a named owner decides explicitly.

**G6 Leavers (F-04, F-08).** Cells (5): closed employee account refused; closed contractor account refused; unrenewed access refused after expiry; contractor renewal without the current roster refused; active renewed agent served. Also required: expiry period and contractor notice duty in writing (both open decisions). Owner: access owner.

**G7 New and changed customers (F-10, F-12).** Cells (4): new account refused until classified; new user under a restricted account refused; account shown after the owner clears it; withdrawn clearance takes effect on the next request. Also required: named classifier and a time limit (open). Re-run G4 and G7 on each new or changed business contract and page change; a failure turns support access off for affected records.

**G8 Written rules (F-09).** Requirement gate. Pass: individual accounts, permitted uses, export and copy rule, contractor terms and misuse response are written and have an owner.

**Later hardening (non-blocking):** measure ticket close time and wait over 4 weeks of the slot trial and after launch, reporting medians without subtracting them; limit page query load (F-06, untested); count unserved requests monthly (about 25 expected before customer exclusions); sample access records and report findings.

**First strike:** send the G1 question to the contract owner. It costs little and settles whether the 60 customers, contractor agents and today's relay are permissible. The G3 identification check comes next, before committing the build.

**Trace:** F-01: G1, G4. F-02: G2. F-03: G5. F-04: G6. F-08: G2, G5, G6. F-09: G8. F-10: G3, G4, G7. F-11: G5e. F-12: G7. F-05, F-06 and F-07 do not block adoption of the restricted route.

## 4. Evidence, mechanisms and adjudications

### Decisive findings

- **F-01.** Items 1-2 let non-engineering staff reach data whose contracts limit access to "the supplier's engineering staff" (`:19`). Texts Observed; conflict Inferred. Table or column limits and a page do not change who sees the data.
- **F-02.** Item 1 makes the whole live database readable by all 38 agents, although five question types cover 82% (`:16`), notes hold health remarks (`:17`) and column limits exist (`:21`). This holds independently of F-01.
- **F-03 / F-04.** Permission in item 2 has no enforcement; queries are unread (`:20`); review is yearly (`:9`); about 13 leavers a year if the one-third rate applies to the 38, with manual closure and no stated ceiling (`:18`). Closure weakness also affects whatever accounts exist today.

### Alternatives and principle assessment

**Selected route: five-question page, positive clearance marker, ticket-bound lookup, expiring access.**
- *First principles:* the need is answering a ticket, not reading a database. The page removes raw browsing and notes by design; ticket binding narrows which customers. The marker exists because of the contract limit.
- *Single responsibility:* the contract owner owns the marker; the page enforces it; an access owner renews access; a named person reads records. These owners are proposed, not committed.
- *No duplication:* one field list and one marker. Database column limits on the page's own account are a justified second layer.
- *New state:* marker, access grants and ticket link add coordination. Accepted only with deny-when-unknown.
- *Obligation:* maintain the marker while the contract restriction exists. Removal condition: contracts permit support access.

**Engineer slot and saved queries.** Uses the existing route and needs about 2 hours per working day of engineering time (45 hours a month). It is a trial, not an equivalent to direct access. About 7 requests per day is an average assuming 21 working days, not an arrival pattern. It is the route for customers the page cannot serve, subject to G1.

**Table and column-limited direct access.** Not recommended: does not limit which customers are read, does not address F-01, leaves F-05.

**Answers attached to tickets.** Not recommended without knowing ticket readers and retention, because it creates stored copies.

**Cost note.** Payback of a few months was estimated only on assumptions that two weeks is about 80 engineer-hours and that saved effort tracks the 82% share. Hidden customers reduce the saving by an unknown amount. The verdict does not rely on it.

### Adjudications after 1B

| # | Challenge | Ruling and effect |
| --- | --- | --- |
| 1 | Row exclusion not established (all three) | Accepted; F-10 registered |
| 2 | Field list limits fields, not customers | Accepted; ticket binding required |
| 3 | Queue fix does not make direct access "not exclusive" | Accepted; slot is a trial |
| 4 | Attached answers create stored copies | Accepted; variant not recommended |
| 5 | "Same-day removal" is a promise, not a mechanism | Accepted; expiry, renewer, contractor notice |
| 6 | Missed account open "up to a year" | Accepted; no upper bound stated |
| 7 | Contract reading must cover today's relay | Accepted; added to G1 |
| 8 | Queue route needs a permanent owner | Accepted |
| 9 | 26 account-weeks a year figure | Accepted; illustration only, not used for sizing |
| 10 | Averages do not support a "same-day slot" promise | Accepted; trial with backup and measured wait |
| 11 | "Page is standing access to every customer" | Revised; true with free search, removed by binding if feasible |

### Phase 3 rulings

- F-11 registered from Larrynator's l-11 and Curlytron's curl-11.
- Moebot's moebot-11 (no named maintainer of the restricted list) merged into F-10.
- A positive "cleared for support" marker was selected over a restricted list that defaults to showing unlisted records. Where Larrynator's display rule or Moebot's notes speak of a "restricted list", this marker governs.
- Moebot's fallback (close the page to all customers if G1 or G3 is unanswered) was **revised**: close it to all only if identification fails (G3). With G1 unanswered or adverse, affected customers stay uncleared and others may be served once every other gate passes.
- Where a contract reading bars support, the whole ticket goes to engineering to answer; no result is relayed to support.
- The orchestrator added F-12 and G7.

**Page display rule (proposed):** deny by default; check in order on every request: marker in place; individual active unexpired access; open ticket assigned to this agent with exactly one customer; customer and linked accounts positively cleared, no cached status; question among the five and named fields only; log written first. Any failure or unknown stops display and uses the engineer route.

**Unestablished inputs:** which records and users belong to the 60; individual sign-in; ticket status, assignee and trustworthy customer link; whether the five answers exist as structured fields without free text or other customers' data; a log store agents cannot alter and its reader.

## 5. Finding dispositions and coverage

| ID | Parent | Round | Basis / support | Confidence | Reachability | Priority | Adjudication | Disposition |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-01 | none | 1A | Inferred (texts Observed) / Source-Checked | Medium-High; legal Low | From Monday if adopted | P0 | Accepted | Action planned (G1, G4) |
| F-02 | none | 1A | Observed / Source-Checked | High | From Monday if adopted | P0 | Accepted | Action planned (G2) |
| F-03 | none | 1A | Observed facts, Inferred consequence / Source-Checked | High facts, Medium exposure | Unknown | P1 | Accepted | Action planned (G5) |
| F-04 | none | 1A | Observed and Inferred / Source-Checked | High | From Monday if adopted | P1 | Revised | Action planned (G6) |
| F-05 | none | 1A | Inferred / Unreviewed | High arithmetic, Low wrong answers | Unknown | P2 | Pending | Action planned (measurement) |
| F-06 | none | 1A | Assumed / Unreviewed | Low | Unknown | P2 | Pending | Deferred |
| F-07 | none | 1A | Observed figures, Inferred effect / Unreviewed | Medium | Wait Unknown | P1 | Revised | Action planned (slot trial, page) |
| F-08 | none | 1A | Inferred, omission Observed / Unreviewed | Medium | Unknown | P1 | Revised | Action planned (G2, G5, G6) |
| F-09 | none | 1A | Observed omission / Unreviewed | Medium | Unknown | P1 | Pending | Action planned (G8) |
| F-10 | F-01 | 1B | Inferred from omission / Source-Checked | Medium | Feasibility Unknown | P1 | Accepted | Action planned (G3, G4, G7) |
| F-11 | F-08 | 3 | Inferred / Unreviewed | Medium | Feasibility Unknown | P1 (l-11) | Pending | Action planned (G5e) |
| F-12 | F-10 | 3 | Inferred / Unreviewed | Medium | Unknown | P1 | Pending | Action planned (G7) |

"Action planned" means recommended, not done.

**Mechanisms for late findings.** F-11: an agent creates or relinks a ticket to any customer and so passes the ticket check (curl-11 suggested P2; registered P1). F-12: a new account starts unknown, so requests about it go to engineering until someone classifies it, which erodes the page's benefit and can leave it unserved if nobody owns classification.

**History.** F-04: the 26 account-weeks figure is illustrative; "up to a year" withdrawn; contractor departures need a notice path. F-07: the page removes notes and raw browsing by design; engineer route serves contracted customers subject to G1; slot effect unmeasured; attached-answers variant stores copies. F-02 and F-08: a field list does not limit which customers; ticket binding is needed.

**Aliases.** F-01: l-1, curl-1, moebot-1. F-02: l-2, l-9, curl-6, moebot-2. F-03: l-3, curl-5, moebot-2, moebot-7. F-04: l-3, curl-4, moebot-3. F-05: l-5, l-6, curl-7, moebot-4. F-06: l-6, curl-9, moebot-5. F-07: l-4, curl-2, curl-3, curl-8, moebot-9. F-08: l-7, l-8, moebot-8, curl-2. F-09: moebot-6. F-10: l-10, curl-10, moebot-10, moebot-11. F-11: l-11, curl-11.

**Coverage.** Inspected: the whole supplied text. Excluded: applicable law, contract text beyond the quoted phrase, and the database, ticket and sign-in systems (none supplied). Searches: none beyond reading the text. Checks executed: none; G1-G8 skipped as unexecuted proposals.

## 6. Unresolved disagreements and remaining blind spots

- No unresolved disagreement on rejecting the draft. Priorities drew no objection in 1B. Personas did not review the later merged gates, F-12, G7, G8 or the revised fallback.
- Unknowns that bear on the decision: contract meaning; identifiability of restricted customers; share of requests from them; ticket and sign-in capabilities; achievable engineer-route wait; build effort beyond the field-limited page; who will own the marker, access and record reading, and whether they have capacity.
- Legal duties for health remarks in the notes are not supplied; refer to whoever is responsible for privacy.
- The reviewers may share a model family, and all saw only the same text.
