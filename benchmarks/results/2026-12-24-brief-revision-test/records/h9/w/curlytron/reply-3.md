# curlytron, Phase 3 (all Proposed; nothing executed)

- **One positive marker instead of an exclusion list.** Each account, including users under a business account, carries "cleared for support", set only by the contract owner. The page shows nothing without it, so a new or unclassified customer is hidden by default. If the reading bars support, the *whole ticket* moves to the engineering slot and engineering answers it; no query result is relayed back to support.
- **Look up by ticket, not customer.** The page accepts an open ticket ID and the server derives the customer; there is no search box or customer field. Refuse closed, unassigned or unmatched tickets. This needs a ticket-system link (feasibility Unknown).
- **Access expires by default.** The page holds `{agent, expires_at, renewed_by}` and refuses after expiry. A named person renews at a chosen short interval; contractor renewals require the contractor's current roster. A missed closure then lasts at most one interval, if renewal is checked honestly. Interval is a decision, not supplied.

Gates:

| Test | Pass |
|---|---|
| Unmarked account, known contracted account and one of its users | all refused |
| Another customer's ID supplied by any route | not accepted |
| Grant expiry set in the past | refused |

Compact entry **curl-11** (P2, Medium, Assumed): if agents can create tickets or change a ticket's customer, ticket binding can be walked around. Restrict that or record it in the lookup log. The two-week estimate is not stated to cover any of these three mechanisms.
