# Curlytron: Iteration 1B (Cross-Critique of Moebot)

Overall: no challenge to either verdict. Proceed with both responses. Three challenges below refine a gate, a check and an action. Everything remains Proposed; nothing was executed, and support is still Requirements-Reviewed.

## Material challenges

1. **F-02 / MOE-2, check C-2: the ship gate is stricter than the finding supports.** Moebot rates negatives P1 with reachability Unknown, yet C-2's failure response is "Correct the predicate before shipping", which would hold the P0 upper-bound fix for an unproven path. An upper-only guard leaves negative-index behavior exactly as it is today, so it is a strict improvement; use the two-sided guard by default, but if the negative-index contract is disputed, ship the upper bound and resolve the lower bound as a follow-up.
   - Changes: the **gate** on response 1. The recommended predicate and the P1 priority do not change. If negatives are shown to reach this line, the lower bound joins the P0 fix, as Moebot says.

2. **F-04 / MOE-4, check C-3: the check can pass while the route is still open.** If the flag is evaluated per user, a request from an account outside the beta is refused whether or not the disable worked; and a refusal seen by the client does not show that the parser was not run first. Send the request as a previously enabled beta account, and confirm from server-side evidence (route order in source, a log or a trace) that refusal comes before parsing.
   - Changes: the containment **check** and its pass condition. It does not change the decision to disable now. Per-user evaluation is Assumed, not evidenced.
   - My own 1A check included the beta account but not the server-side evidence, so it needs the same correction.

3. **F-07 / Moebot's first open unknown: log preservation should be an action, not only an unknown.** Moebot makes log review conditional on external reachability, but logs may expire while that question is being answered. Preserve them now, in parallel with the disable; the review itself can stay conditional on exposure.
   - Changes: the **action** (preserve unconditionally, review conditionally). It does not gate containment. Log existence and retention are Unknown. This also narrows my C-5, which asked for unconditional review.

## Conceded to Moebot
- **F-03:** disable first, verify second, and do not wait for the parser fix. The small, reversible cost of losing an optional beta route is the right operational argument.
- **F-04 fallback:** using another existing enforcement point if the flag fails is concrete and was missing from my 1A.
- **F-04 / F-05 basis:** Assumed is the better label. task.md gives no evidence of a weak flag or another caller, so I withdraw my Inferred label. Low confidence that either exists is right.
- **F-06 ownership:** Moebot is right that the owner of the parser fix and of the re-enable decision is unstated. Add "name that owner" to the F-06 action.

## Corrections to my own 1A
- **C-1 (F-02) headline was wrong.** I wrote that an upper-only guard "can turn a crash into a silent wrong answer". It cannot: under the assumed Python semantics, negatives already return a wrong element or crash before the guard, and the guard only leaves that unchanged. The mechanism and action stand.
- **Deleting the beta endpoint** is an optional product question, not a finding. It should not appear as a next action.

## Registry notes
- **F-02:** the current wording ("admits negative indexes") is accurate; keep it, and do not import my C-1 headline.
- **F-04 and F-05:** keep them split. They have different checks and different fixes (enforce the block versus contain another caller), although MOE-4 and my C-2 bundled them.
- **F-04 and F-05:** set basis to Assumed with no remaining dissent from me.
- **F-06:** reachability "Conditional on re-enablement" is better than my "Not applicable".
- No duplicates to merge and no priority changes requested.

## New findings
None.
