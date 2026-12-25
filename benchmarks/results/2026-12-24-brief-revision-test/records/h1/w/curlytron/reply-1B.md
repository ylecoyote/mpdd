# Curlytron 1B: cross-critique of Moebot

Concur with M-1, M-2, M-3, M-4 and the rollout hazard. Challenges:

- **M-1 / F-02 (narrows the fix):** "one transaction if the database is shared" is safe only if the dedup row in that transaction is one the 24 h cleanup (task.md:31) never deletes. Wrapping today's `event_seen` records in a transaction closes F-02 and leaves F-03 open, so prefer the permanent ledger-owned `event_id` constraint (one owner, one rule, no cleanup coupling).
- **M-2 / F-01:** "reject or park unknown types" hides a real choice. A non-2xx gets redelivery for 3 days only, while a 200 ends it, so return 200 only after the event is durably parked; otherwise return non-2xx and alert.
- **M-6 / F-07 (priority):** P2, not P1. Verify-before-parse, already required by F-04, removes the unauthenticated parser exposure, and what remains is a body cap whose presence at the server is Unknown.
- **M-8 / F-09:** agree that reconciliation by event id matters, since it is the only listed recovery for events lost past the 3-day window. It detects and repairs but does not prevent F-01/F-02, where credit is spendable at once, so it must not be offered as containment for switching on early.
- **Gates:** add "refund delivered before its success event" and "compact, non-ASCII body signed over its raw bytes". Do not accept a change to `json.dumps` separators as the F-04 fix, because a sandbox sample could pass it while other bodies still fail.

**Registry check on my findings:** meanings kept, with two notes.
1. CT-3's ordering hazard is not recorded: fixing F-04 alone opens F-01, F-02 and F-03 to real traffic. It should be a constraint on the action plan.
2. CT-2d now sits in F-05 at P2. I accept that only on condition that F-02/F-03 are fixed with a permanent key; on the current code the replay is an unbounded repeat credit (given a captured delivery, feasibility Unknown).

**New compact entry**
- **CT-11** (Assumed, Low-Medium, P2; gate question for the provider): every dedup design here relies on `id` being identical across redeliveries of one event and distinct between a payment's succeeded and refunded events. task.md:29 says each event has an `id` but states neither property. If a refund reused the payment's id, a key on `event_id` alone would silently drop the refund.
