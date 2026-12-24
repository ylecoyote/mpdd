# Moebot, phase 1B (critique of Larrynator)

Static review; task.md facts only; nothing executed.

## Concessions
F-L1 (F-01), L-1 (F-06) and L-7 (F-13) hold as stated. "B, amended" is also my direction.

## Challenges

**MX-1, targets F-03 and F-04.** The invariant "true or visibly unknown" (F-L1 preamble) cannot coexist with NOT NULL while any row is unresolved: the team will be pushed to a guess or a placeholder code that Finance then groups as a currency. B needs a stated exit: either every row is resolved, or NOT NULL is deferred and unknown stays NULL.

**MX-2, targets F-02.** "Zero NULLs, including after at least one batch run" is a snapshot, not proof that the set of omitting writers is empty: conditional batch paths, ad-hoc scripts or a rolled-back app instance can appear after the check. It needs database-side writer evidence and a stated app rollback floor, not one clean run.

**MX-3, targets F-10 and F-08.** "Remove the constraint first" makes an emergency app rollback wait on a schema change whose lock and duration are unknown, during an incident, with about 31 minutes of budget left (task.md:9, if it applies). Prefer a rollback floor (roll back only to a version that still writes `currency`), and rehearse constraint removal as the last resort.

**MX-4, targets F-03 and F-14.** "Fill only NULLs" plus a zero-NULL check preserves and passes any wrong value a writer has already stored, such as a resolver or batch path that falls back to `USD`. The pre-constraint check must compare stored currency with the source rule, not just count NULLs.

**MX-5, targets F-11.** Lag-based throttling works only for work that can be split: it cannot pace a single DDL statement, and pausing a backfill does not remove lag already queued. The pause threshold must sit well below 30 s (value to be measured), and DDL lag needs its own rehearsal and go/no-go.

**MX-6, targets F-03.** "One shared resolver" assumes the batch job can call it, but that job is another team's own SQL (task.md:12). Unless the rule ships as a written mapping with shared test cases (or a database-side derivation, support and cost unknown), ownership is shared in name only.

## Registry check
My findings keep their meaning, with two small changes:
- **F-02:** my P0 was scoped to B's constraint step, not to B's earlier stages. The registry should keep that scope. I accept P1 if a gate explicitly holds the constraint step until writer coverage is shown.
- **F-10:** the consequence from M-2, that reverting to a pre-write app after NOT NULL rejects every order insert (full write outage, assuming no default), should remain explicit. "Order-dependent" alone understates it.

## New material findings

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| N-1 | The nightly batch job (task.md:12) may run during A's window, or during any blocking DDL step in A or B. Its inserts could wait, time out or partly fail; retry and re-run behaviour is unstated, so orders could be lost or duplicated. Check its schedule and re-run safety with its owner before picking any DDL time. | Assumed (collision and behaviour); job existence Observed / Medium | P1 |
