# Larrynator, phase 1B (critique of Curlytron)

Static review only; facts from task.md. I agree with Curlytron's direction (B modified, reject A as written) and with C-1's mechanism and priority.

## Challenges

- **LX-1 (F-03, C-3):** "One derivation rule, used by both the writers and the backfill" treats a new order's currency as something to derive from free-form `metadata` (task.md:11), which carries the ambiguity forward indefinitely. Writers should set the currency the order is actually transacted in from whatever determines it, and only the backfill of historic rows should parse `metadata`; whether writers have such a source is unknown (Inferred).
- **LX-2 (F-04, F-06, C-3):** A "complete and reconciled" signal is only as strong as its comparison source: reconciling the column against the same `metadata` rule that filled it proves copy consistency, not correctness. Release to Finance needs an independent check (pilot membership or currency from outside `metadata`), or the residual must be stated and accepted by Finance (Inferred).
- **LX-3 (F-02, C-2):** Zero NULLs "across at least one batch run" does not establish that the set of omitting writers is empty, since less frequent or manual writers, or an app rollback after the drain, can still insert NULL (task.md:12, 23). It is supporting evidence after a writer inventory, and the pre-write app version must be ruled out as a rollback target before the constraint.
- **LX-4 (F-02, C-2 priority):** The omission of the batch job from B is established, but the failure depends on unseen batch SQL and an assumed absence of a default. I would keep P1 with a gate holding the NOT NULL step, not P0 (evidence.md, gate-held findings).
- **LX-5 (F-07, C-4 priority):** "P0 for A, held by a measurement gate" mixes the two categories: an overrun is not established (task.md:25), so F-07 stays P1 and the gate holds the path. A is already blocked by F-01, so this changes no decision.
- **LX-6 (F-09, C-5):** "Revert the app first ... and keep the column" is incomplete for A: if the column keeps `DEFAULT 'USD'` (task.md:18), the reverted app omits it and pilot orders are stamped USD for as long as the column exists. Keeping the column safely also requires removing the default and marking or repairing those rows, with Finance held off it (Inferred).

## Registry check

- F-01, F-02, F-03, F-05, F-07, F-08, F-13 and F-14 keep my meaning.
- **One change:** my L-4 also said that dropping the column in a B rollback, after new code writes it, loses data unless `metadata` is still written, so dual-write should continue until the end. F-10's mechanism omits this, and F-09 records the loss only for A. Please extend F-10 to include it.

## New material finding

- **L-9 (suggested P1; Assumed, confidence Low, reachability Unknown):** It is unstated whether the batch job can insert pilot-currency orders, or whether its source data carries a currency at all (task.md:11-12). Updating it to "set currency explicitly" could be met by hardcoding 'USD', which satisfies NOT NULL and F-02's gate while recreating F-01. The writer gate should check where each writer gets the value, not only that it supplies one.
