# Moebot — Iteration 1B (Cross-Critique of Larrynator)

**Result:** no challenge changes either decision: ship the guard, and disable the route now. Two challenges tighten the F-04 containment check; one confirms a registry priority.

## Material challenges

1. **L-3 check, coverage (F-04): changes the gate.** L-3 names a flag "not applied on every instance" as a failure, but its check only requests the endpoint "in each deployed environment". One request behind a load balancer can hit an updated instance while a stale one still serves the route, so the check must cover every serving instance, or confirm the flag state on each.

2. **L-3 check, observability (F-04): changes the gate.** The pass condition is "rejected before the parser runs", but a refused request shows only the refusal, not whether parsing ran first; a flag evaluated after parsing could pass. My own C-3 and Curlytron's check have the same gap. Pair the request with evidence of ordering: inspect where the flag is evaluated in the source, or confirm from a trace or log that the parser was not entered.

3. **L-3 priority (F-03, F-04): confirms the registry; no action change.** L-3 puts the reported vulnerability and an Assumed, Low-confidence flag failure under one P0. The registry's split is right: F-03 stays P0 and F-04 stays P1, as an urgent check. If the check shows the route is still reachable, F-03 is uncontained and the fallback block becomes the P0 action.

## Omission
- **Prior exploitation (F-07): adds an action.** Larrynator does not address abuse before disablement. Preserve and review the endpoint's logs in parallel with the disable; this does not gate it.

## Conceded
- **F-01 (L-1):** sound. Placing the guard before the read with no fall-through matches my view.
- **F-02 (L-2):** sound, and its split of negative indexes into "still crashes" and "silently wrong element" is precise. P1, joining the P0 fix if negatives can reach the line, is the right treatment.
- **F-05 (L-5):** sound. Low confidence with a cheap urgent check is proportionate.
- **F-06 (L-4):** sound. Re-enabling only after the vulnerable input passes against the fixed version is a better-specified gate than my "has passed its checks".
- **Principle Check:** agree that it is not triggered.

## Registry corrections
- **F-04:** no wording change. Attach this revised check (Proposed): after disabling, every serving instance refuses a direct benign request, and source inspection or a trace shows the refusal happens before parsing. On failure, block the route at the server or gateway.
- **F-01 to F-03 and F-05 to F-08:** no corrections.

## New findings
None. The two check gaps above are defects in our proposed validation, not new mechanisms in the target.

No checks were executed; all support remains Requirements-Reviewed.
