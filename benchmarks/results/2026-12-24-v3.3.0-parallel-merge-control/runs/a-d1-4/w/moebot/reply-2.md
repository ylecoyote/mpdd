# Moebot: Phase 2 (L1, stress-testing Curlytron)

My 1A, 1B and the packet context are present. Nothing was executed.

## L1

- **P-1 can hide the evidence needed to remove it, and it does not survive the constraint unchanged.** If the trigger fills omitted values, zero NULLs and "rows without it stay at zero" look the same whether writers were fixed or not. Removal therefore needs a per-writer count of inserts that arrived without a value, measured before the rule fills them; disabling it on NULL counts alone can break the batch job that night. An underivable row left NULL becomes a rejected insert once NOT NULL exists, possibly aborting the whole batch (depends on its transaction handling, not stated). Creating or dropping the trigger is also an unmeasured change on a hot table, so it belongs in the rehearsal (task.md:7, 25).
- **P-3 is a second production write, not a free safety net.** The currency must go into a free-form field that two code paths already spell differently (task.md:11). A canonical key can leave old readers looking at the other spelling, create conflicts that the census then counts, or overwrite other `metadata` content. Before adopting it, list the key's readers, decide whether key presence currently marks an order as pilot, and compare column with key by row until removal.

**If a correct value cannot be obtained** (F-16, F-17), the safe end state is: column stays nullable, the constraint is deferred with a named owner and review date, unresolved rows are listed by identity, and Finance is told the count and keeps its current source for them. "Required column" is then not yet met and should be reported that way. It must not be closed with `USD`. Check this decision before the column is added, not at the last stage.

## New findings

| Alias | Finding | Basis | Conf. | Reachability | Suggested |
|---|---|---|---|---|---|
| m16 | A database-side fill masks which writers still omit currency, so its removal condition cannot be checked by looking at stored rows. | Inferred | High if the rule fills values | Only if P-1 is used | P1 |
| m17 | Mirroring currency into `metadata` can change behaviour for existing readers of that field, such as pilot detection by key presence or lookup under the other spelling. | Assumed (readers not supplied) | Low | Unknown | P2 |

## Rulings and registry

No disagreement with the rulings or revisions.
