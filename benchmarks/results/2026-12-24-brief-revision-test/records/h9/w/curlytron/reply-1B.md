# curlytron, Phase 1B (cross-critique)

## Challenges to Moebot
- **moebot-9 / recommendation step 2 (extend):** a rota is not only a stopgap. It is the only option on the table that stays available for the 60 contracted customers if the G1 gate fails, so it needs a permanent owner and response target, not just cover until the page ships.
- **moebot-3 / step 4, "same-day removal of leavers" (revise):** this states a promise, not a mechanism, and nothing says the company even learns the same day that a contractor agent has left. Bypass: page access expires on a short interval unless renewed by a named person, with sign-off removal as the fast path, so a missed closure fails closed (Proposed; feasibility with sign-in Unknown).
- **moebot-3, "a missed one can stay open up to about a year" (revise):** nothing says the annual review finds or closes leaver accounts, so a year is not an upper bound. The exposure is unbounded as stated.
- **G1 and step 4 (incomplete):** "exclude those 60 customers from the page" assumes the page can tell which records are theirs. See curl-10.
- **G1 (extend):** the written reading should also cover today's practice of engineers passing query results to support. The rota route keeps that practice, so it is not shown to be clean either.
- **moebot-8, "the page is also standing access to every customer, just narrower" (partly disagree):** true if it has free search. Bypass: open a record only from an open ticket for that customer, or attach the five answers to the ticket (curl-8), which removes browsing instead of logging it; whether the ticket system allows either is Unknown.

## New compact entry
- **curl-10** (suggested P1, gating with F-01; Observed omission, Inferred consequence; confidence Medium): No fact says that the database or any system identifies which customers fall under the 60 contracts, including their individual users. Exclusion needs one authoritative flag, owned by whoever owns the contracts, that the page reads and that denies when the status is unknown. Without it the "exclude them" remedy cannot be carried out.

## Registry meaning check
- F-01, F-02, F-03, F-04, F-05, F-06: meaning kept.
- F-07: two points of curl-2/curl-3 were dropped. (a) The page removes notes and ad hoc browsing by design instead of policing them (for the fields; record scope still depends on F-08). (b) The queue fix is the route that works for the contracted customers, where neither the draft nor the page does, subject to the G1 reading of the current relay. Please append both.
- F-08: curl-2's conditions are kept.

## Priorities
No change requested. F-02 as P0 is supportable on the text (whole database including health remarks against five narrow needs) independently of F-01.
