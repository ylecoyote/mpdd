# Curlytron, Iteration 1B

## Critique of Moebot
- **M-1 / G-1, fallback:** "a named person ... for an agreed window" can open the gate without fixing the gap, because it names no trip level, check interval or end condition. Accept it only if the person compares both failure rates at least every 5 minutes (task.md:22), rolls back at a stated difference, and keeps watching until the alert has been shown to page; otherwise hold at 5%.
- **M-1 / G-1, pass criterion:** a delivered page is necessary but not sufficient, since a lowered-threshold test says nothing about whether the real threshold would trip on a material difference. Larrynator's addition to record and sanity-check the normal threshold (L-1) should be part of the gate, and this also limits my own "temporarily lowered threshold" method.
- **M-2 to M-5:** no decisive challenge. M-5 rightly leaves open whether 24 h is a maximum; on the supplied wording "up to 24 hours" (task.md:21) I read it as within the rule, and the ramp does not change it.

## Registry check
F-01, F-02 and F-04 keep my meaning. F-03 keeps it too; its "or a slowdown" clause comes from others (M-3), not from CU-3, and I do not dispute it because the alert compares failure rates only (task.md:22).

## New findings
None.

## Recommendation
Move to 50% on Thursday as planned, and skip the 10/25/50 ladder. Pre-move condition: an induced difference goes through the real comparison and produces a page that the on-call engineer receives, with no user traffic harmed, the normal threshold written down and judged able to catch a material difference, and normal settings restored. If it is not met, stay at 5% until it is fixed and retested; the only alternative I would accept is the fully specified manual watch above, approved by whoever owns the release.
