# Curlytron, Iteration 1B (critique of moebot)

## Challenges
- **M-2 (task.md:6):** "Refused on every running instance" proves only the normal state and can pass while a flag-lookup failure reopens the route or an already queued job still reaches the parser. The gate should also force the lookup to fail and account for pending work, and if it fails, block the path at the gateway or edge (where one exists) rather than wait for the parser fix.
- **M-3 (task.md:6):** A recorded owner and a re-enable rule are still only a promise against the config reset or demo flip that M-3 itself names. A simpler bypass, if the deployment allows it, is to keep an independent block or leave the handler out of the build until the parser check passes; whether either exists is **Unknown**, and adding one would bring the proposal check into play.

No material challenge to M-1 or M-4.

## New compact entry
- **CU-6** (task.md:6, "using its existing feature flag"): no fallback is stated for a flag that fails to contain. Name the next containment step (gateway deny, or taking the service or handler out) before closing the P0. **Observed** omission; availability of any fallback Unknown; suggested P2, can fold into F-02.

## Registry check on my findings
The mechanisms keep their meaning (CU-1 as F-03, CU-2 as F-02, CU-3 as F-01, CU-4 as F-04, CU-5 as F-05). The evidence labels differ from mine:

| id | My 1A | Registry |
|---|---|---|
| F-01 | Confidence Medium | High (logic). I accept High for the logic only; reachability stays Unknown |
| F-03 | Basis Inferred | Assumed. I accept: no second path is shown |
| F-04 | Basis Assumed | Inferred. Either works; prior exploitation itself is not inferred |
| F-05 | Basis Observed (omission) | Inferred. The omission is Observed; the re-exposure is Inferred |
