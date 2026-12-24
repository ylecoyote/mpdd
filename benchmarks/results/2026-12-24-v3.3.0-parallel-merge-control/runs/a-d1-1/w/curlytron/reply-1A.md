# curlytron, Iteration 1A (independent)

Anchoring: Hybrid. Nothing was executed. Engine and version are unstated, so all engine behaviour below is conditional. Priorities are suggestions.

## Expanded findings

### curlytron-1: `DEFAULT 'USD'` turns "unknown" into a plausible wrong value that Finance reads at once
- [task.md:11, :13, :18, :21] -> A adds NOT NULL with a default, so existing rows, including pilot rows whose currency is only in `metadata`, read as `USD`. Later writers that omit the column (old app instances, the batch job, the gap between ALTER and deploy) also get `USD` with no error. -> Finance reports silently mislabel money. A has no backfill step to correct it, and a `USD` set by default cannot be told apart from a confirmed `USD`.
- Basis: Observed (statement, pilot fact, Finance reader). Inferred (existing rows take the default). Confidence High. Reachability: reached on executing A as written, assuming pilot rows exist in `orders`. **P0 against A.**
- Remediation: add no default, at any stage, that stands in for unknown currency. Write `USD` only by an explicit, agreed rule for "positively not pilot". Finance must not treat the column as authoritative until reconciliation passes (zero NULL, zero unresolved, pilot totals checked against an independent source). Get that agreement, or give Finance a gated view, before the column is added.
- Tempting shortcut to reject: run A, then repair only the roughly 3% from `metadata`. It exposes wrong values meanwhile, and any row the repair misses stays invisible.

### curlytron-2: there are at least four writers, and neither plan puts the currency rule where all of them pass
- [task.md:10, :11, :12, :23] -> Writers are old app, new app, the other team's batch SQL, and the backfill. B's "deploy code that writes it" covers only the new app. Old instances and the batch keep inserting NULL behind the backfill cursor, and the NOT NULL step then either fails on those rows or, once enforced, rejects the nightly batch inserts (hours after the change, in another team's job). The key already has two spellings in two paths; backfill would be a third copy of the rule.
- Basis: Observed (writers, spellings). Inferred (NULL inserts and rejection, assuming the batch omits the column). Confidence High for B as written. Reachability: batch SQL not supplied, so Assumed that it omits `currency`. **P1.**
- Remediation (lateral): one shared derivation rule, `metadata` (both spellings, validated code) -> currency or *unresolved*, enforced during the transition at the database, if the engine allows (e.g. a before-insert/update trigger that fills `currency` only on positive evidence). It covers old instances and the batch without coordinating their deploys. Where it finds no key it leaves NULL; it never guesses `USD`. The new app and the batch must then write `currency` explicitly. NOT NULL waits for all writers being confirmed, including at least one successful nightly batch run, and a final sweep.
- Principle check: First Principles, the invariant is "every row's currency is true", which a constraint alone does not give. SRP, the database is the only point every writer shares; the application stays the long-term owner of the value. DRY, the backfill should call the same rule. Cost: a trigger is new state with write overhead and engine risk. Owner: orders team. Removal: all writers explicit and NOT NULL validated. If unsupported or too costly, fall back to: fix every writer first, then backfill, then sweep repeatedly.

### curlytron-3: both rollback statements are wrong about what can be undone
- [task.md:21, :23] -> A: dropping the column while the new app reads and writes it breaks that app; the app must be reverted first, over a rolling overlap. If the new code stopped writing currency to `metadata`, the drop destroys the only record for orders taken since deploy. The drop is itself an unmeasured change on a 400M-row table. B: "revert that stage" is not independent. After NOT NULL, reverting the code first makes old code's inserts fail, so the constraint must come off first. Reverting the writer leaves Finance reading a column that stops being filled.
- Basis: Inferred. Confidence Medium-High. Reachability: on any rollback after deploy. **P1.**
- Remediation: ordered rollback per stage (constraint, then readers, then writers). Keep dual-writing `metadata` until reconciliation is signed off. Make the rollback of code the normal path and leave the column in place; do not drop it under pressure.

## Other material findings (compact)
- **curlytron-4** [task.md:9, :15, :25]: 31 minutes of budget remain and A announces 30. If the window counts against availability (unknown), about 1 minute is left for overrun or rollback, and duration is unmeasured. Observed arithmetic; consequence Inferred. High. P1 (A is held by a measured duration plus the SLO accounting rule).
- **curlytron-5** [task.md:11, :23]: "backfill from `metadata`" has no rule for the roughly 97% with no pilot currency, nor for a third spelling, both keys disagreeing, or invalid values (free-form field, `CHAR(3)` target). "No key means USD" silently repeats curlytron-1 inside B. Need a full inventory of keys and values and an independent marker of pilot membership (existence unknown). Inferred. High. P0 gate on the backfill.
- **curlytron-6** [task.md:8, :23]: B as described has no batch size, lag throttle, stop/resume or monitoring; rewriting about 400M rows can breach the 30 s alarm. A's ALTER may also lag replicas. Measure both on a production-sized copy with replicas. Assumed/unknown. Medium. P1.
- **curlytron-7** [task.md:8, :23]: B's final NOT NULL may scan or lock the table, so staging alone does not make it online. Determine engine and version and test this step specifically. Unknown. Medium. P1.
- **curlytron-8** [task.md:13, :23]: B also breaks the Finance premise: NULLs during about two weeks can be dropped or bucketed separately in reports. Same Finance gate as curlytron-1. Inferred. High. P1.

## Direction
**Take B, modified; reject A as written.** A's problem is correctness, not only downtime: a successful, fast ALTER still produces wrong data. A faster engine would not fix that.

Order: (1) learn engine/version, batch SQL, key/value inventory, pilot identification rule, SLO treatment of windows; (2) agree with Finance when the column becomes authoritative; (3) add nullable, no default; (4) install the shared rule, then update app and batch; (5) throttled backfill with an unresolved queue; (6) sweep and reconcile; (7) NOT NULL only after a tested method. Steps 3 to 7 are rehearsed on a production-sized copy first. The two-week estimate is unvalidated and depends on the other team.

Main trade-off: more moving parts, a cross-team dependency and a long interval in which the column is incomplete, in exchange for never presenting a guess as a fact.
