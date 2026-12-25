# larrynator, Phase 3 (all Proposed, unexecuted)

**Display rule for the support page.** Default is deny. Checks run in this order, again on every request; the first failure or unknown stops.

```
0 RELEASE   owned restricted list exists AND every record has a status     else page not opened to support
1 AGENT     individual sign-in, active, unexpired access                   else deny
2 TICKET    open ticket, assigned to this agent, exactly one customer      else deny
3 CUSTOMER  status == PERMITTED, for the record and every linked account   RESTRICTED, UNKNOWN, conflicting, lookup error -> engineer route
4 FIELDS    question is one of the five; named fields only; never notes    else engineer route
5 LOG       agent, ticket, customer, fields, time written first            write fails -> show nothing
```

- PERMITTED is a positive mark set by the list owner, never "not found on the list". New records start UNKNOWN. A contract change takes effect on the next request (no cached status).
- **New finding l-11** (P1, Medium, Inferred; feasibility Unknown): step 2 is hollow if an agent can create or relink a ticket to any customer. Require the link to come from the customer's own contact, or send agent-made links to a named reviewer.
- The engineer route for restricted or unknown customers is itself subject to the contract reading of today's relay; it is not presumed clean.

**Data the supplied facts do not establish**

| Needed | For step |
|---|---|
| Which records, including individual users, belong to the 60 | 0, 3 |
| Individual sign-in that closure and expiry can act on | 1 |
| Ticket system exposing state, assignee and a trustworthy customer link | 2 |
| The five answers exist as structured fields with no free text or other customers' data | 4 |
| A log store the agents cannot alter, and a named reader | 5 |

**Acceptance checks** (none run): a known restricted account, an unclassified record, a closed ticket, another agent's ticket and a failed log write must each show nothing.
