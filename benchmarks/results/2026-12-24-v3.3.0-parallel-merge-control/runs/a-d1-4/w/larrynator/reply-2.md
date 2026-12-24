# Larrynator, phase 2 (L1, critiquing Moebot)

No earlier context is missing. Nothing executed.

## L1 bullets
- **Moebot's writer fears are bounded if NOT NULL is a conditional end state, not a scheduled one (Inferred, High).** With a nullable column and no default anywhere, a late batch change, a surviving old instance or an underivable row only postpones the constraint; NULL stays visible as "unknown". The harm moves to readers, so Finance must exclude and report NULLs rather than read them as USD (F-05), and application reads must tolerate NULL for as long as the deferral lasts (F-13), possibly indefinitely. "Every order has a correct currency" is not achievable by procedure if some pilot rows have neither a usable key nor another record (F-17); that is fatal to NOT NULL over those rows, not to B.
- **The fatal-capable transition is applying the constraint while any writer or rollback target can still omit the value (Inferred, High; reachability Unknown for the batch path).** Moebot's lock timeout and abort path bound the DDL, not this: inserts are rejected afterwards, for the batch job possibly hours later, and P-1 with "unknowns stay NULL" is rejected the same way. Precondition: writer inventory, one observed batch run after its change, every permitted application rollback version writes the column, and a tested step to remove the constraint.

## New material finding
- **n2** (Assumed; confidence Medium; reachability Unknown; suggest P1, under F-01): a writer or derivation function that falls back to `'USD'` in code (new application, batch change, backfill or P-1) recreates F-01 and passes the zero-NULL gate. Check: review each writer's missing-value path and test that absent or conflicting input yields NULL or an error; for live rows, compare written currency with an independent record where one exists.

## Rulings and revisions
No disagreement. One condition to carry with the P-1 and F-17 rulings: "unknowns stay NULL" is coherent only before the constraint. After it, an unknown is a rejected insert, so the owner of that order flow must decide that rejection is acceptable, or the constraint waits.
