# Curlytron: Phase 1B (critique of Moebot)

## Challenges
1. **M-1/M-2 "suggest P0" (F-03, F-04):** both rest on Assumed gaps, so keep them P1 with a gate that holds the "contained" claim. A P0 label would treat a hypothesis as an established blocker.
2. **M-1 verification on every instance, restart and flag-source outage:** split it by what it decides: a direct request per deployed environment gates "contained now", while restart and outage behaviour can follow immediately from flag configuration or a non-production drill. Do not induce a flag-service outage in production to prove the default.
3. **M-2 caller enumeration (F-04):** if there are several callers, denying the vulnerable input at the shared parser may close them all in one place, instead of one containment per route. It changes parser behaviour and needs its own tests, so it is a fallback and must not delay the flag flip.
4. **M-3 "internal error with a counter" (F-02):** the essential point is not to report an internal defect as a caller's validation error; the existing internal-error and logging path is enough, and a new counter should not be part of the hotfix.
5. **M-3 "same lock or same snapshot" (F-07):** nothing shows that `items` is shared. If it is, prefer reading from one local immutable snapshot (a real copy where the container is mutable, not just a second reference) over adding a lock.
6. **M-4 (F-08):** "search before closing the crash class" is right only if it does not hold the one-line P0 patch. Do not introduce a shared accessor unless the search finds real duplicates.
7. **M-6 (F-09):** adding an explicit unavailable response to the disabled route may require new code and a deploy. Use whatever the existing flag-off path returns for containment, and handle messaging separately.

## Registry check on my findings
- **F-01, F-03, F-04, F-05, F-06:** meaning kept.
- **F-01:** I labelled the negative-index consequence Inferred, conditional on an Assumed language; the registry records only "Assumed (language)". I accept P1 as a standalone finding, provided the lower bound ships inside the P0 crash patch.
- **F-02:** my next action 1 also raised tracing an upstream off-by-one that a validation error would mask. Add that alias if provenance is tracked at that level.

## New compact finding
- **CU-6 (suggest P2; Assumed; confidence Low; reachability Unknown):** if the export route produces stored files or download links, flag-off may leave earlier outputs retrievable through a separate path (task.md:6). This matters only if the vulnerability affects output contents or access; check which before acting.
