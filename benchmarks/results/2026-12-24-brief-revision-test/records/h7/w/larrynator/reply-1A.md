# Iteration 1A: larrynator

Model: connections demanded = per-server pool maximum x server count. Constraint: at most 2,000. The pool figure is an upper bound, so this is worst-case demand. Other database clients are not given and are taken as 0.

| State | Servers | Pool max | Worst case | Against 2,000 | Memory at 10 MB each |
|---|---|---|---|---|---|
| Before change, earlier emails | 16 | 50 | 800 | 40% | 8 GB |
| Change live, 14:02 | 10 | 200 | 2,000 | 100%, zero headroom | 20 GB |
| Change plus scaling, 14:05 on | 16 | 200 | 3,200 | 160% | 32 GB (all of the server) |
| Proposed limit 5,000, filled | 25 | 200 | 5,000 | n/a | 50 GB on a 32 GB server |

## Highest-leverage findings

**larryna-1. The root cause is wrong.** P0, confidence High (arithmetic Observed, mechanism Inferred).
- [Draft "Root cause"; rows 14:02, 14:05, 14:09; facts 1-3] -> invariant: max pool x max server count <= database limit -> the change raised worst-case demand fourfold, and the routine scale-out to 16 servers crossed the limit (the threshold is more than 10 servers).
- Counterfactuals: the email without the change gives 800 and matches three earlier sends with no incident. The change without any scale-out stays at, not over, 2,000. So the trigger was the scale-out, the latent defect was the change, and any other cause of an 11th server would have reached the same state.
- Required: replace the text with "A change raised the per-server connection maximum from 50 to 200 without checking it against the database limit of 2,000. Normal autoscaling for a routine email took worst-case demand to 3,200." State that the refusal being caused by the limit is inferred unless database error logs confirm it. "Overloaded the database" from traffic has no support in the draft.

**larryna-2. Action 2 is unsafe and must be removed.** P0, confidence High on the arithmetic, Medium on the server's failure mode (Inferred).
- [Action 2; fact "10 MB ... 32 GB"] -> invariant: connections x 10 MB + database base memory < 32 GB -> 5,000 connections need 50 GB. Even 3,200 takes the whole 32 GB. The result would be swapping or an out-of-memory kill, which can take down more than checkout, in place of a clean refusal.
- It also leaves pool x servers unbounded: at 200 each, 5,000 is passed at 26 servers.
- Required: do not raise the limit. Any new value needs a measured memory budget.

**larryna-3. No action enforces the connection budget, and the original need is still open.** P1, confidence High.
- [Facts "requests were waiting", "Since the change was undone, requests wait ... again"; Actions 1-3] -> invariant: per-server pool <= floor((limit - reserve) / autoscale ceiling), while still serving peak demand -> today the rollback restores the waiting, and someone is likely to raise the pool again.
- Required: (a) state the autoscale maximum (not given) and derive the pool size from it. Illustration only: if the ceiling were 16 and there were no reserve, 2,000/16 = 125. (b) Enforce it with an automated check or a connection pooler between application and database, so server count no longer multiplies database connections. (c) Open an owned item for the peak waiting, starting by measuring why connections are held (query duration, transaction scope). The cause of the waiting is not given.

## Other material findings

- **larryna-4** (P1, High, Observed). The duration is inconsistent. Failure 14:09 to recovery 14:49 is 40 minutes. 47 minutes matches 14:02 to 14:49, which is change-live to recovery. Correct it to 40, or give evidence that customers were affected from 14:02. Add customer impact (failed checkouts, lost orders); none is stated.
- **larryna-5** (P1, High, Observed). Action 1 targets a non-cause: about two such emails a month, earlier ones harmless. A gate adds delay and leaves every other traffic source able to trigger the fault. Remove it. A shared send calendar is optional and is not a fix.
- **larryna-6** (P1, High, Observed). Action 3 is not an action: no mechanism, owner is "all engineers", nothing can be checked. Replace it with a required review check for capacity settings: show pool x autoscale maximum against the database limit.
- **larryna-7** (P1, High, Observed for the text). The blame framing (marketing "without telling engineering"; "be more careful") is not supported and hides the system gaps: one reviewer, a review that did not mention the database limit, no alert, no test that could show it. Rewrite around those gaps.
- **larryna-8** (P1, High, Observed). No alert on database connections. Add one on usage against the limit, with an early threshold, and an owner. At 14:02 the worst case already equalled the limit; a static configuration check would catch that even while actual usage was low.
- **larryna-9** (P1, High, Inferred). The test environment has 2 servers: 2 x 200 = 400, so it cannot reach 2,000 with these settings. Add the static check, or a load test that scales to the production ceiling or uses a proportionally scaled limit.
- **larryna-10** (P1, Medium, Observed times, Inferred cause). Response: page at 14:12; a restart at 14:20 that did nothing; the "what changed" question at 14:31, 22 minutes after failure; undo started 14:38; recovery 14:49, so the undo took 11 minutes. Add actions: recent changes shown with the page or runbook, "check recent changes" as an early step, and a faster configuration rollback. The draft has no response or detection analysis at all.
- **larryna-11** (P2, High, Observed). Timeline and actions lack needed detail: no due dates or completion criteria; owners for items 1 and 3 are roles or everyone. Each action needs one owner, a date and a check.
- **larryna-12** (P2, Medium, Assumed). No reserve of connections for administration or other clients is mentioned. State who else connects and reserve capacity in the budget.

Concede/limits: the draft gives no database logs, CPU data or autoscale ceiling. These stay Unknown and the published review should say so.
