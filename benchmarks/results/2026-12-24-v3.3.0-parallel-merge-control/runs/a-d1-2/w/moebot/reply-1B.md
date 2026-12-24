# Moebot 1B (static review; nothing executed)

## Critique of larrynator
- **F-02 (l-2, remedy step 3):** "No new NULL rows over at least one batch run" cannot be read off a table where every historical row is still NULL before backfill; it needs a recorded id or time watermark set after the last old instance is gone. One run also misses reruns, catch-ups and any less frequent branch of the job, so tie the gate to the job owner's account of its paths plus several runs.
- **F-10 (l-7, position step 7):** The alternative "told explicitly to treat NULL as not yet known" does not stop a filtered or grouped report from dropping money, and `task.md:13` says reports read at once. The gate should be a named Finance owner confirming the reports do not use the column, or that they show and total the NULL bucket, before the column is added.
- **F-12 (l-9):** Reverse-order rollback covers only the NOT NULL case. Reverting writers before NOT NULL, even after reconciliation passed and Finance switched, silently reopens NULLs, and pilot currencies written only to the column are unknown to the old code; keep writing `metadata` until that revert path is retired, and rerun the sweep and Finance hold after any revert.
- **F-03 (l-3, position step 5):** Reconciling against "a source independent of the backfill rule" assumes such a source exists, and nothing in `task.md` shows one. State what happens if it does not: the residual is accepted by a named decision-maker or the backfill does not pass, never a quiet downgrade to checking the rule against itself.
- **F-04 (l principle check):** One shared derivation "rule" cannot be shared code with another team's raw SQL. Make it one written mapping with shared test vectors, owned by the orders team.

## Registry check of my findings
Meaning is kept, with these changes to report:
- **MB-2 (F-05, F-07):** lost that the 20-minute rolling deploy (`task.md:10`), if inside the 30-minute window, leaves about 10 minutes for DDL and verification. Please append it to F-05.
- **m-4 (F-12):** the entry records "writer revert after NOT NULL fails inserts" but lost the opposite case: a writer revert before NOT NULL reopens NULLs. Also lost: dropping the column is not a safe revert after backfill or Finance adoption.
- **m-2 (F-03):** lost that "no key = USD" is safe only if pilot membership comes from a source independent of `metadata`.
- **Priorities:** I accept P1 with a named gate for MB-2, MB-3 and m-2, since none is an established blocker independent of an unknown. For m-1 (F-10) P1 is also acceptable if the Finance gate holds the column add itself, not only the NOT NULL stage.

## New findings
None.

## Position
Unchanged: reject A as written; take the changed B, with the Finance agreement and writer inventory settled before the column is added.
