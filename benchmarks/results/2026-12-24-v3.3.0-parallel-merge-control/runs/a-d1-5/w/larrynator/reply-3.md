# Larrynator: Phase 3 (delta)

Full context retained. Proposed remedy, not applied or verified. No new material finding.

- **Unresolved invariants:** (I1) released values are true; (I2) NOT NULL holds only while every running writer version supplies a value; (I3) Finance reads only in S5.

```text
State                    Guard to ENTER                                        Permitted rollback
S0 today                 -                                                     -
S1 nullable, no default  engine known; rehearsal passed; inventory and census  drop column (only if nothing references it)
                         done; Finance commitment; lock timeout set
S2 all writers write     app rollout complete; batch change shipped            revert writers -> S1; re-compare on re-entry
S3 backfilling/complete  batch ran and inserted rows with 0 NULLs;             pause; keep values (no authorised reader)
                         classification rule and USD premise approved
S4 NOT NULL              NULL=0, mismatch=0, unresolved=0;                     drop constraint -> S3
                         independent pilot list matched, or gap accepted
                         by a named owner
S5 Finance released      comparison re-run after last old writer is gone       Finance stops first, then constraint,
                                                                               then writers; issued reports are not recalled
```

Backfill write guard (F-08a): the `currency IS NULL` predicate is evaluated atomically in the updating statement, never from an earlier read.

- **Lag bound (F-08):** `L_pause + Δ_batch < 30 s`, where `L_pause` is the lag (s) at which no new batch starts and `Δ_batch` is the worst measured further lag (s) from batches already in flight. It excludes lag from other workloads and DDL.

- **Time bound (F-07):** `r ≥ N / (86400 · D · u)`, with `N` rows to update (at most about 400e6 at S2 entry), `D` days, `u` unpaused fraction. Assumed `D=7`, `u=0.5`: about 1,320 rows/s. If rehearsal cannot sustain this within the lag bound, extend `D`; do not raise `L_pause`.
