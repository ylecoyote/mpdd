# Moebot: Iteration 3 (checks and rollout)

All checks are **Proposed**, none executed. No gate delays the flag flip.

## New bullets
- **Containment can regress after it passes (F-03):** rerun G2 after every deploy, rollback or scale-out while the flag is off, including the deploy of the parser fix.
- **Crash rollout:** release to a small share first and watch crashes, rejections and internal errors. Rolling back restores the P0 crash, so decide the fix-forward or rollback trigger beforehand (threshold: open).
- **Re-enable rollout:** turn the flag on for one beta cohort first; flag-off is the rollback, rechecked with G2.

## Decision Gates

| Gate (holds) | Findings | Method and acceptance | Value / if it fails |
|---|---|---|---|
| **G1** Crash patch release | F-01, F-02, F-07a, F-07b | Matrix K plus inspection. All cells pass, 1 deterministic trial each. Index origin recorded; an internal origin yields an internal error seen by alerting, not a validation error. Rejected cells leave zero state writes. If `items` is shared, mutate it between check and access (cell K8): check and access use one consistent copy. If not shared, record the evidence. | Stops silent wrong results / hold patch |
| **G2** "Contained now" | F-03, F-04 | Matrix P. Every cell refuses with zero parser-side invocations; a non-production flag-on control shows the signal firing. No export job queued or running. | Proves closure / gateway block or route removal |
| **G3** "Containment durable" | F-03 | Matrix D, by non-production drill, or configuration evidence per cell. | Stops silent reopening / apply fallback |
| **G4** "All paths closed" | F-04 | Inventory of parser callers: all shipping services and packages, dynamic dispatch, older running deployments. Each is gated, contained or shown unable to pass the vulnerable input. | Finds bypasses / contain each |
| **G5** Incident closure | F-05, F-10 | Preserve logs, then record: abuse found, none found in stated window, or undeterminable. Decide whether the flaw affects output contents or access; if so, affected files and links are inaccessible. | Bounds exposure / escalate, stay open |
| **G6** Re-enable | F-06, F-04 | Matrix R. Named owner approves. All cells pass; temporary fallback rules removed before the final run. | Prevents reopening / flag stays off |

**Matrix K (7 cells, plus K8):** (length, index → outcome): K1 (3,-1 → reject), K2 (3,0 → `items[0]`), K3 (3,2 → `items[2]`), K4 (3,3 → reject), K5 (3,4 → reject), K6 (0,-1 → reject), K7 (0,0 → reject). If the type excludes negatives, type evidence replaces K1 and K6.

**Matrix P:** serving instances × entry points from G4 (route, aliases, versions, internal callers) × {beta-enrolled, not enrolled}; cell ID P(instance, entry, identity); count = instances × entries × 2; 1 benign request each, sent to that instance.

**Matrix D (3 cells):** D1 restart; D2 flag source unreachable at startup; D3 unreachable after cached value expires. Each: refused, parser not invoked, 3 trials, all pass (provisional).

**Matrix R:** every entry point × {original exploit, each variant class of the failure, valid export}; count = entries × (2 + variant classes). Hostile inputs handled safely; valid export succeeds. Variant classes and any fuzz budget are open decisions that block G6.

## Later Hardening
- Search sibling unchecked accesses (F-08); do not hold the patch.
- Beta user messaging (F-09).

## New material findings
None.
