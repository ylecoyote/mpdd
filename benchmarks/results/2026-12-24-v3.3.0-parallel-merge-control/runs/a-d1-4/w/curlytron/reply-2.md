# Curlytron, phase 2 (L1: critique of Larrynator)

Context: my 1A and 1B replies, all 1A contributions, the registry, the adjudications and all 1B critiques are available.

## On L1

- **The order "all writers confirmed, backfill, zero-NULL, constraint" (F-02) joins two goals that can be separated.** Correct data for Finance needs complete and reconciled rows, not NOT NULL, so release Finance on that gate and apply the constraint last, when its own conditions hold. After the constraint, a reverted app or a batch row with no known currency stops being a data gap and becomes a rejected order, so the business must first say which it prefers. Old-instance NULLs need no trigger: rerun the idempotent backfill once the rolling deploy has finished (task.md:10), provided those rows carry derivable metadata. That leaves the batch job (task.md:12) as the only known writer for which P-1 might matter. If its owner and Finance can show its orders have one known currency, an explicit literal in its own SQL closes F-16 without derivation or trigger; this is not a schema default and is not assumed to be USD.
- **"The new writer sets the column from the order's currency" may have no independent source.** The only recorded source in the facts is the pilot's `metadata` key, spelled two ways (task.md:11). Before relying on an explicit writer value, trace both code paths to where currency originates. If it is only that key, one parsing function at the write boundary is the real authority for now. P-3 then has a second-order hazard (c15): writing only a "canonical" spelling can blind old instances or other readers that expect the other one, both during the rolling deploy and after a revert.

## New finding

| Alias | Finding | Basis | Confidence | Reachability | Suggested |
|---|---|---|---|---|---|
| c15 | P-3's single canonical `metadata` spelling may not be read by every existing consumer of the key (task.md:10, :11). Until readers are inventoried and accept both, the mirror should write what each existing reader expects. This amends my own P-3 wording. | Inferred (two spellings observed; which code reads which is not stated) | Medium | Unknown | P1, attach to F-07 |

## Rulings and revisions

No disagreement. P-1 as a conditional fallback and the F-10 condition are stated correctly. F-17's choice of resolving every unknown or deferring the constraint should be a Decision Gate with a named owner.
