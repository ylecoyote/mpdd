# Larrynator — Iteration 1B (Critique of Curlytron)

**Overall:** No challenge changes the decision on either response, or any priority. Two challenges tighten a check or the action order; one corrects a label. Nothing was executed; support remains Requirements-Reviewed.

## Material challenges

1. **F-04 (C-2 check): a refused request does not show that refusal came before parsing.** An error response looks the same from outside whether the flag stopped the request or the parser ran first, so the proposed check can pass while the parser is still reachable. Pair the direct request with evidence of ordering: read where the flag is evaluated in the handler, or confirm from server logs or traces that the parser was not entered.
   - **Changes:** the containment check (gate wording), not the decision or priority. My own L-3 check and Moebot's C-3 have the same gap.

2. **F-05 (C-2, recommended order step 3): the caller search is placed after shipping the guard, with no dependency to justify that.** An untrusted second caller would mean the P0 vulnerability is still exposed, so the search should start as soon as the route is disabled, in parallel with the guard.
   - **Changes:** action order only. Priority stays P1 because no such caller has been shown.

3. **F-04/F-05 (C-2 basis): the bypass paths should be Assumed, not Inferred.** `task.md:6` states that the flag disables the route and mentions no other parser caller, so the text supplies no premise from which a bypass follows. Curlytron's "Low that a bypass actually exists" already fits that label.
   - **Changes:** registry label only. Keep Curlytron's original label in the provenance note.

## Conceded

- **F-02 (C-1):** sound, and it matches my L-2. The disclosure consequence is correctly marked as not established and should not raise the priority.
- **F-04 priority:** P1 is right for the unproven enforcement gap. I raised it inside a P0 finding; the P0 belongs to the disable action (F-03), not to this hypothesis. If the check shows the endpoint is still reachable, F-03 is not contained and its P0 action remains open.
- **F-06 (C-4):** the re-enable gate is sound. The regression check must run on the version being re-enabled.
- **F-07 (C-5):** valid, and I missed it. Preserving logs is time-sensitive because they can expire, but neither preservation nor review should delay the disable.
- **F-08 (C-3):** valid at P2 and Low confidence. It is a check on the guard, not a reason to hold it.
- **Lateral alternatives:** rejecting a shared helper for one reported site is right, and removing the endpoint is properly left as a question for the owner.

## Registry corrections

- **F-04, F-05:** keep basis Assumed, confidence Low, P1.
- **F-01, F-03, F-06, F-07, F-08, and the F-04/F-05 split:** no correction needed.
- **F-02:** wording is accurate. Record its action as a completion condition on the F-01 fix unless `index` is shown to be non-negative or negative indexing is intended.

**New material findings:** none.
