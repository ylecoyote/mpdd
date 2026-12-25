# Moebot 1A: independent analysis

**Position:** do not adopt the draft as written, and not by next Monday. The delay it targets is real (supplied), but standing raw access is far wider than the need.

## Expanded findings

**moebot-1: The draft appears to break the 60 business customers' access limit** (suggested P0, confidence High on the text conflict, Medium on its effect)
- [Policy items 1 and 4; fact "Contracts with 60 business customers"] -> Access is limited to "the supplier's engineering staff". Item 1 gives live-database read access to 38 support agents, 12 of them employed by an outside contractor (Observed). Support agents are not engineering staff on any reading the text supplies (Inferred) -> From Monday, up to 60 customers' data is open to people their contracts appear to exclude. Removing access afterwards does not undo any reading that happened.
- Decides adoption. Unknown: the full clause, any consent or amendment route, how "access" and "engineering staff" are defined.
- Caution for the alternative: a support page that shows these customers' data to agents may hit the same clause. Restricting tables or columns does not by itself cure it, because the limit is on *who*, not on how much. Until the contract owner rules, those customers' records should stay on the engineer path.

**moebot-2: Scope is the whole database, and "while helping" is not enforced or checked** (suggested P0, confidence High)
- [Items 1-2; facts on notes field, column limits, unread query log] -> Item 2 permits lookups for a customer being helped but restricts nothing. Any agent can read or bulk-select any customer, including the free-text notes where some wrote about health (Observed capability: standing read; Inferred: bulk reads possible). Queries are recorded and nobody reads them (Observed) -> Misuse or a compromised agent account exposes the whole customer base, with no detection path in the supplied text. The five common questions (order status, last payment, plan history, login history, email delivery) show no stated need for notes; the database can already exclude it.

**moebot-3: Account lifecycle cannot carry standing access** (suggested P1, confidence High)
- [Item 3; facts on turnover and manual closure] -> About a third of 38 leave yearly, roughly 13 departures, about one a month (Inferred). Closure is by hand, "usually within two weeks", so there is no upper bound (Observed). The only review is annual -> Leavers, including contractor staff, routinely keep live-database access for days to weeks, and a missed one can stay open up to about a year before review finds it (Inferred).

## Compact entries

- **moebot-4** (P1, High; Inferred): The benefit is overstated. "That wait is gone" assumes agents can write correct queries against a live schema. Nothing says they can. Wrong queries give customers wrong answers on payment or plan. Medians of 26 h and 19 h also do not subtract to a proven 7 h close time.
- **moebot-5** (P2, Low; Assumed, needs check): Ad hoc queries by 38 people on the *live* database could slow production. No replica, timeout or row limit is mentioned. Reachability Unknown.
- **moebot-6** (P1, Medium; Observed omission): The draft names no individual accounts, ticket reference, permitted uses, export or copy rule, contractor terms, or response to misuse.
- **moebot-7** (P2, Medium; Inferred): The support manager both benefits from the access and is its only reviewer, once a year. No second owner.
- **moebot-8** (P1, Medium; Observed omission): The page estimate covers showing needed fields only. It does not mention per-agent sign-in, linking lookups to a ticket, someone reading the log, or prompt removal of leavers. Without these the page is also standing access to every customer, just narrower. About 18% of requests (about 25 a month) still need an engineer.
- **moebot-9** (P1, Medium; Inferred): The delay is queueing, not work. 45 h over 140 requests is about 19 minutes each, against a 19 h wait. A named engineer on a daily rota with fixed query slots could cut the wait now with no new access. Needs engineering to commit about 2 h per working day. The achievable wait is untested.

## Recommendation instead

1. Reject the draft. No standing raw access.
2. Now: keep engineers running queries, with a named daily slot (moebot-9).
3. Get the contract owner's written reading on the 60 customers before *any* support-side route shows their data.
4. Build the five-question page (estimate: two weeks): no notes field, individual accounts, ticket-linked lookups, a named log reader, same-day removal of leavers. Keep the other 18% with engineering.

**Principle check (the page):** it removes the need for raw access for the common cases and does not merely police it. One place decides which fields support sees. It adds a component engineering must own and keep current, which is justified against about 115 manual requests a month. Payback is roughly two to three months if the two weeks means about 80 engineer-hours and the page removes about 82% of the 45 h (both Assumed; request effort may not be even).

## Gates
- G1 Contract: written reading of the clause covering agents, contractor agents and the page. Pass: permitted explicitly. Fail: those 60 customers are excluded from the page.
- G2 Fields: each of the five questions mapped to tables/columns, notes excluded. Pass: all five answerable from the list.
