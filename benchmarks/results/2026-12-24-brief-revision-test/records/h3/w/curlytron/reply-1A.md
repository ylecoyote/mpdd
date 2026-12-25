# Curlytron, Iteration 1A

## Expanded findings

**CU-1: The alert meant to guard the ramp has never been shown to work** (suggest P1; basis Observed for "untested", Inferred for impact; confidence High)
- Anchor: task.md:22 "It has not fired. Nobody has tested that it does."
- Chain: silence over 7 days reads as health, but a broken rule or paging route would be equally silent. At 50%, ten times the share (5% to 50%) is exposed to anything that goes undetected. The 4-minute rollback (task.md:18) measures how fast the flag acts, not how fast anyone learns to use it.
- Move: before Thursday, force the alert to fire end to end (comparison, threshold, page received by the on-call engineer) with synthetic input or a temporarily lowered threshold, so no user traffic is broken. This is a cheap, blocking pre-step, not a reason to replan.
- Gate: pass = one page received from an induced difference, and the normal setting restored. Fail = fix it before moving. Proposed, not executed.
- Principle note: architecturally neutral; it exercises an existing mechanism.

**CU-2: Extra stages at 10% and 25% buy waiting time, not the missing evidence** (suggest P2; Inferred; Medium-High)
- Anchor: task.md:25; task.md:18, :19, :22, :23.
- Argument: the proposal names no failure that a week at 10% or 25% would reveal and that 50% would not reveal recoverably. Rollback is rehearsed (4 minutes), the old path keeps full capacity, and every shift is staffed with people who have done the rollback. Time at a stage does not test the alert. So invert "to be safe": spend the effort on CU-1, then take the planned step.
- Limit / what would falsify this: a known load-dependent limit on the new path or in the network contract between 5% and 50% (5.4M requests per week would become about 54M at similar volume). No such limit is supplied, and none is ruled out; it is unknown. An intermediate step is justified if someone can name it.

## Compact entries

- **CU-3** (P2; Inferred; Medium): The alert compares failure rates only (task.md:22). The day-5 defect was a wrong content type (task.md:20); the facts do not say such responses count as failed requests, so this class may be invisible to the alert. The full 3.2 million comparison shows no differences at that time. It does not show that images uploaded afterwards are checked. Cheap follow-up: re-run the comparison for uploads since the fix. Not a blocker on the supplied facts.

## Checked, no finding
- Deletion lag: up to 24 hours against a 48-hour rule (task.md:21) is within the rule.
- Public images only (task.md:17): no customer-specific exposure stated.
- Cost and budget (task.md:24): no obstacle; not a reason to hurry either.
- Failure rate and p95 (task.md:12-13): the new path is no worse at 5%. This does not establish behaviour at 50%.

## Recommendation
Move to 50% on Thursday as planned, on the one condition that the alert is first shown to page on-call; skip the 10%/25% ladder unless someone names a specific limit it would test.
