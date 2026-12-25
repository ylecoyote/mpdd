## Anchors re-read by the orchestrator
task.md:7-10, 14, 16-26. Recomputed: 09:00 to 12:25 = 205 min; 09:30 to 12:00 = 150 min; 900/10 = 90 min (matches 09:30 to 11:00); 1,700/10 = 170; 30+170+60+25 = 285; (240-115)x10 = 1,250 GB; 1,700/125 = 13.6 GB/min; 08:52 to 09:00 = 8 min.

## Rulings on 1B challenges
1. CT line numbers wrong (L, M): Accepted. Correct anchors used.
2. CT-1 reachability too broad (L): Accepted (F-02 narrowed).
3. F-01 stays P0 (L): Accepted; CT concurs.
4. Drop 2,400 GB extrapolation (L): Accepted; two points do not give a growth rate.
5. Size alert at 1,250 GB is no remedy today (M): Accepted (F-03 revised).
6. 6 h window out of committee wording (M, CT): Accepted (F-06).
7. 585-order extrapolation (CT): Accepted; withdrawn by M.
8. Pre-staging omitted from M-5 (CT): Accepted (F-09).
9. Pre-staging assumes direct replay and a surviving restore host (L): Accepted as open conditions on the option.

## Principle assessment of the two options, then ruling
Required invariant: stop-to-first-request <= 240 min at the current backup size, worst point of the daily cycle.
- Faster copy: First Principles: contains, size still on the path. SRP: plan owner unchanged. DRY: no new rule; a size limit (rate x 125 min) must be recorded once. Debt: needs ceiling, owner, review condition.
- Pre-staging: First Principles: removes the size step. SRP: needs one owner of staged-copy validity (platform team, proposed). DRY: not assessable from the text. Adds state, host, failure mode; cost, plan allowance, host survival unknown.
Ruling: neither selected. The text cannot support a choice; require an owner and date, then a timed drill.

## Materiality lock
No Material Friction: the three workers agree on both verdicts; open points are unsupplied facts, not disputes. No Iteration 2. Iteration 3 runs because F-02 is a remaining P0 operational flaw.
