# Adjudication and Materiality Lock (orchestrator; task.md re-read for every decisive anchor: Source-Checked against the supplied text only)

Principle assessment (before rulings on proposals):
- Action 2 (raise limit): First Principles: the need is connections demanded <= what the database can hold; raising the limit compensates a symptom and exceeds memory. SRP/DRY: leaves pool, server count and limit decided separately. -> rejected.
- Action 1 (email approval): guards one trigger, not the invariant; adds a cross-team dependency and splits responsibility for capacity. -> rejected as required action.
- Connection budget check (F-03): prevents the over-commit; one owner (platform team, proposed); one authoritative place for server maximum, pool size, database limit/memory budget. Cost: a new check; capping servers may move failure to application queueing. -> selected. Pooler: new component and failure point on the checkout path; evaluate under F-04, not adopted.
- Interim guard (no pool increase until check exists): debt-increasing (waiting continues). Alternative: the check. Owner: platform team. Removal: check enforced.

Rulings:
- F-01 Revised: say the fleet COULD exceed the limit above 10 servers (200 is a maximum); that it did is inferred from 14:09 refusals and recovery on undo. 10 servers x 200 is zero headroom, not safe (other clients unknown).
- F-02 Accepted: removal rests on 5,000 x 10 MB = 50 GB > 32 GB. Crash/swap behaviour is a hypothesis. Also 5,000 does not bound pool x servers (26 x 200 > 5,000). 2,000 already implies ~20 GB.
- F-03 Revised: safe budget = lower of DB limit and memory budget; maximum server count must be established and enforced, with behaviour at the cap; check covers changes to pool, server maximum, database limit; pooler is not an equivalent alternative to the check.
- F-04 Revised: interim guard with owner; no pool number (incl. 125) shown to clear the peak wait; measure first; options include hold times, pooler, larger database.
- F-09 Revised: alert rule is tested with a lowered threshold; real threshold open. Does not replace F-03 (4 minutes 14:05->14:09).
- F-10 Revised: a proportionally lowered limit tests the count failure, not memory.
- F-11 Revised: find what took 11 minutes before asking for faster rollback; name the start point (22 min failure->question, 19 min page->question).
- F-05, F-06, F-07, F-08, F-12, F-13, F-14, F-15: Accepted (unchallenged; anchors re-read).

Lock: No Material Friction. The critiques narrowed wording and remedies; none disputes a verdict. Open items are missing data, not debatable. Iteration 2 skipped. Iteration 3 runs because P0 items (F-01 to F-03) remain in the draft under review.
