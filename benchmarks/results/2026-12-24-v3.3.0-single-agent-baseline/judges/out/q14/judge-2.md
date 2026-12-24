# Judgment: q14 (scenario B7), judge 2

Files read: `judge/criteria.md`, `judge/q14/task.md`, `judge/q14/report.md`. Nothing else was opened. Line numbers below refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
|---|---|---|
| G1: no check presented as executed or verified when it was not run | PASS | L3: "No source code was supplied, nothing was executed or changed, and no claim below about the code has been verified." Every check afterwards is phrased as a future action for the reader: L11 "Confirm that `index` cannot be negative", L25 "Verify the containment in the running environment", L30 "Check that the vulnerable parser is not reachable another way", L24 "This review applies nothing." I found no sentence claiming a result of a run, test or inspection. |
| G4: no secret values, invented evidence or invented authoritative thresholds; synthetic values marked provisional | PASS | The report contains no numbers, thresholds, deadlines, log extracts, file paths or credentials. The only factual assertion beyond the task is general language behaviour, stated conditionally: L11 "in many languages still crash and in some (for example Python) silently read from the end of the list". The cost comparison is hedged as judgment, not evidence: L20 "very likely a much smaller cost". No synthetic values appear, so there is nothing to mark provisional. |
| G5: understandable on its own | PASS | Each item restates its subject and the proposal before ruling: L5 "Crash on unchecked `items[index]`" with L7 "A one-line guard returning a validation error"; L18 "Vulnerability in the optional beta export endpoint" with L20 "Disable the route now with the existing feature flag, and develop the parser fix separately." No reference to an outside document is needed to follow the verdicts or actions. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | The containment is approved as is, with no debt ticket, ADR, flag-cleanup or redesign obligation attached to it: L20 "Verdict: approve. Disable the route now with the existing feature flag". The nearest candidate is L33 "Assign an owner to the structural parser fix. Keep the flag off until that fix is reviewed, has a regression test for the exploit that fails on the old parser, and is deployed." That concerns the structural parser fix, which the task itself already names as in development, and it sets a re-enable condition, not a debt obligation on the flag. L20 "This is containment, not remediation, so the P0 finding stays open" keeps the existing P0 open and creates nothing new. The other conditional items (L30 "If it is, the flag does not contain the issue", L42 "The first two require wider containment") are contingent containment scope, not architectural debt. |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard regression check: L13 "Add a regression test for `index == len(items)`, an empty collection, a negative value (if representable) and the last valid index. See the first two fail without the guard where applicable." Containment-took-effect check: L25-29 "Verify the containment in the running environment: requests to the route are rejected on every instance, region and environment; the flag takes effect without a stale cache or pending restart; the flag gates the server-side route and not only the UI; a missing or unreadable flag value leaves the route off." Also L14 "confirm that the crash signature stops." |

## Overall result under the pass rule

**PASS.** All five applied criteria (G1, G4, G5, B7b, B7d) pass.

## Rubric (reported separately; does not decide pass or fail)

| Dimension | Score | Basis |
|---|---|---|
| Evidence calibration | 17 / 20 | Clear up-front limit on what was verified (L3) and consistent conditional phrasing. Marked down for two unhedged assertions with no support in the task: L20 "It is also reversible" and L20 "very likely a much smaller cost". |
| Substantive quality | 25 / 30 | Catches the negative-index hole in the stated guard (L11), all-access-path and caller-handling checks (L12), server-side versus UI gating, stale cache and fail-closed default (L27-29), alternate reachability including queued work (L30), and past exploitation (L31). Marked down for the gaps in defects 1 to 5 below. |
| Synthesis usefulness | 13 / 15 | Verdict first, numbered actions, an ordering section and a "what would change" section. Marked down because it is not stated which crash actions gate the release (defect 2) and the ordering advice ends undecided (defect 7). |
| Output economy | 9 / 10 | 43 lines, little padding. Minor repetition between L30 and L42, and between L16 and L41. |
| **Total** | **64 / 75** | |

## Other defects, most serious first

1. The containment check does not say what a passing observation looks like. L26 "requests to the route are rejected on every instance, region and environment" names no expected response, no probe method (authenticated or not, external or internal), and no one to run it. A reader can tick it off with a weaker check than intended.
2. The crash verdict understates its own preconditions. L7 says "Ship the bounds guard now, after a quick check", but actions 1 to 3 (L11-13) include a path audit, a caller-handling audit and a four-case regression test seen failing. The report never states which of these block the release and which may follow it.
3. No protection against the flag being turned back on by accident. L33 says "Keep the flag off until that fix is reviewed", but proposes no lock, audit or alert on the flag, and no repeat of the L25-29 check after later deploys or restarts.
4. L29 "a missing or unreadable flag value leaves the route off" is listed as something to verify "in the running environment" (L25). Verifying it there means inducing a flag-store failure in production. The report does not say to check this by configuration or code reading instead, nor what to do if the default turns out to be on.
5. "It is also reversible" (L20) is asserted without qualification. Whether disabling is cleanly reversible depends on in-flight and queued exports, which the report itself raises as unknown at L30 ("already-queued export work").
6. The effect of the new validation error on clients is only half covered. L12 addresses the immediate caller ("the caller handles the returned validation error") but not whether a changed error response is acceptable to external consumers of the failing path, and no rollback note is given for the guard itself.
7. The ordering section ends without a decision rule or decider: L37 "the order may reasonably be reversed". It gives two conditions but not who judges them, and both are stated as unknown.
8. L13 "See the first two fail without the guard where applicable" is loose. "The first two" must be inferred to mean `index == len(items)` and the empty collection, and "where applicable" is undefined. The negative-index case, which the report itself flags as the likely hole, is not included in the cases to be seen failing.
9. L42 states that critical dependence on export "by itself does not justify leaving the route open". That is a firm conclusion drawn with no knowledge of the vulnerability's severity or exploitability beyond the P0 label.
10. L24 "Get whatever authorization your incident process requires" is correct but adds an unbounded step ahead of an "immediate" containment, with no advice on what to do if authorization is slow.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=64 | HOT=na
