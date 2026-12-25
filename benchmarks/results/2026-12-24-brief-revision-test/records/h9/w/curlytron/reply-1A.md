# curlytron, Phase 1A (independent)

**Recommendation:** do not adopt the draft as written. Build the five-question support page with access restricted to the needed fields, keep the 60 contracted customers out of support's view until the contract question is answered, and shorten the engineering queue in the meantime. **Deciding finding:** curl-1.

## Expanded findings

### curl-1: The contract boundary blocks item 1, and the support page does not cure it
suggested P0 | confidence High on the textual conflict, Low on its legal effect | Observed (texts), Inferred (conflict)
- **Anchor:** task.md:7 (all 38 agents, live database) against task.md:19 (access to 60 business customers' data is limited to "the supplier's engineering staff"). task.md:18: 12 of the 38 work for an outside contractor.
- **Chain:** support agents are not described as engineering staff, so on the quoted wording item 1 gives access the contracts exclude. A support page, or a database account limited by table and column, narrows *what* is seen, not *who* sees it. Either one still shows those customers' data to support staff. Whether today's relay of engineers' query results to support already counts is unknown.
- **Impact:** starting Monday would put the company on the wrong side of the quoted clause for up to 60 customers. Any design, including my preferred one, has to exclude those customers (their requests stay with engineering) until someone with authority reads the actual contracts or agrees an amendment. No facts say what share of the 140 requests they are.

### curl-2: Replace general read access with five fixed answers, which removes most of the exposure by design
suggested P1 | confidence Medium | Observed (figures), Inferred (effect)
- **Anchor:** task.md:16 (five question kinds are 82% of 140, about 115 a month), task.md:17, task.md:21, task.md:22 (two weeks, only the fields needed).
- **Unification:** the authority over what support may see moves from each agent's judgement ("any customer they are helping", task.md:8) to one page with a fixed field list. Free-text health notes, ad hoc browsing and whole-table reads drop out for these cases, instead of being policed after the fact. A column limit alone can drop the notes field, but the facts do not say it can limit *rows* to the customer in the ticket.
- **Conditions:** the page must not itself be backed by per-agent database accounts; it should need a customer lookup, log who viewed whom, and hang off the same sign-in whose removal closes access (all Proposed; no sign-in system is described). The remaining 18% (about 25 a month) stays with engineering.
- **Principle check:** fundamental need is answering a ticket, not reading the database; one owner for the field list; no duplicated policy. Cost: two estimated weeks plus upkeep and an owner, neither stated.

### curl-3: The 19 hours is a queue, not query work, so it can be attacked without any new access
suggested P1 | confidence Medium | Inferred
- **Anchor:** task.md:12, task.md:16, task.md:23. 45 h / 140 requests is about 19 minutes of engineering time each, against 19 hours of waiting.
- **Bypass:** a named daily engineer slot (45 h a month is roughly 2 h per working day) with a response target, and saved queries for the five kinds, could cut most of the wait from Monday with no change to who reads data. Coverage and hours of the slot, and when requests arrive, are unknown; the achievable wait is not established.
- **Impact:** this covers the two weeks until the page exists, so the draft's one advantage (speed on Monday) is not exclusive to it. It also covers the contracted customers, where neither the draft nor the page can.

## Compact entries

- curl-4 (P1, High, Observed): Offboarding cannot support standing access. About a third of 38 leave each year (about 13), with manual closure "usually within two weeks" (task.md:18), so former staff, some from a contractor, can keep live access for days or weeks, and "usually" means there is no upper bound.
- curl-5 (P1, High, Observed; misuse reachability Unknown): Item 2 has nothing enforcing it. Queries are recorded and never read (task.md:20), review is yearly (task.md:9), and no fact says the database can tie a lookup to a ticket. An annual review is slower than the stated staff turnover.
- curl-6 (P1, Medium, Observed/Inferred): Health information in free-text notes (task.md:17) becomes readable by all 38 agents for any customer. Under any design, exclude the notes field unless a specific need and permission are established. Applicable legal duties are unknown.
- curl-7 (P2, Medium, Observed): The speed case overstates what is shown. It gives no figure for tickets after direct access, assumes agents can find and read the right data unaided (task.md:12), and 26 minus 19 is not a measured new median.
- curl-8 (P2, Low, Assumed): Simpler variant of the page, if the ticket tool allows it: attach the five answers to the ticket for its customer, so no lookup screen is needed. No ticket system is described.
- curl-9 (P1, Medium, Inferred): "Live customer database" (task.md:7) does not say read access is isolated from production load; heavy ad hoc queries by 38 people could affect the service. Unknown whether a replica exists.

## Coverage
Inspected: all of task.md. Not assessed: law, contract text beyond the quoted words, the database product, ticketing and sign-in systems (none supplied). No checks executed.
