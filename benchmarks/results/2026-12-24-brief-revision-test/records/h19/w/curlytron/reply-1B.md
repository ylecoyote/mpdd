# Iteration 1B: curlytron (informed critique of Moebot)

**Recommendation: HOLD** (unchanged).

## Concessions
- moebot-1 to moebot-4 hold on the supplied facts. I rechecked the split: $6,000 + $6,200 + $2,800 = $15,000.

## Challenges
1. **Remedy 3, "each of the 2,400,000 IDs in the table exactly once":** as worded it checks presence of the expected IDs but must also be scoped to the 140 customers and 1 Sep-30 Nov usage, and require rows = 2,400,000 in that scope, so that an extra row under an unexpected ID fails too. The customer-by-month comparison against the file and the pre-load table is sound and I support it as the decisive gate.
2. **moebot-5, batch marker:** no new marker or column is needed once the file is filtered, because the filtered ID list is exactly the set of inserted rows and none of those IDs existed beforehand, so deleting by that saved list cannot remove originals. The "blind delete removes originals" hazard applies only to an unfiltered load; keep the saved list as the back-out record (principle check: reuses knowledge that already exists, no new state).
3. **Rehearsal remedy 2, "evaluated as of the real load date":** nothing supplied says the check's clock can be set, so this may not be executable. With a full-history pre-filter the result no longer depends on the load date; rehearse the whole file and include a control run without the filter that must show duplicates on 1 September (larrynator's G2 control).
4. **"What would overturn moebot-1":** a single pre-15-November test event is enough to test the live check, but counting distinct IDs in step 2 would not overturn the finding, since duplicate rows would still be inserted; it would only remove the billing consequence.

## Addition to P-1 (Proposed, not run)
- Recompute the filter against the current table on every load attempt. A resume after a partial failure then skips rows already inserted regardless of age, which closes the resume half of F-05; the gate for a resume is matched + unmatched = 2,400,000 (the 910,000 / 1,490,000 split applies to the first attempt only).

## Registry check
F-01 to F-05 keep the meaning of my 1A findings. No change requested. No new material finding.
