# Curlytron, Iteration 1A (independent)

## Recommended direction
Take B, but not as written. Reject A. Make three changes to B:
1. One authoritative rule derives currency for every writer while old and new writers coexist.
2. A missing or ambiguous value stays unknown. It never becomes USD by default.
3. Finance cannot read the column until a reconciliation gate has passed.

This is Requirements-Reviewed only. Implementation is unverified.

## Premises (First Principles / SRP / DRY)
- **Requirement:** every order carries its *true* currency, on a table that stays available. A non-null value is only a proxy for that. `NOT NULL DEFAULT 'USD'` meets the proxy and can break the requirement.
- **Owner:** today no single component owns "what currency is this order". The writers are old app code, new app code, the other team's batch SQL, and the backfill (task.md:10, :11, :12, :23).
- **DRY:** the rule would exist in up to four places, over a metadata key that two code paths already spell differently (task.md:11). Unify it in one mapping, preferably at the database write boundary if the engine allows. Keeping `metadata` as temporary source evidence is justified redundancy.

## Expanded findings

### CT-1: The column becomes a financial publication the moment it exists (suggest P0 against A; P1 with a gate for B)
- **Anchor:** task.md:11, :13, :18, :21, :23.
- **Chain:** A labels every existing row USD, including the roughly 3% from the pilot (about 12M if the 3% also applies to the stored 400M, which is Assumed). Finance reads this at once. The values are well-formed, so no NULL or constraint check can detect them. Dropping the column does not recall reports already produced. B as written has the mirror problem: Finance reads NULLs and partial backfill for about two weeks, and reports may silently drop or mis-bucket those rows.
- **Impact:** wrong financial output, with a rollback that cannot undo it.
- **Change:** separate "column exists" from "column is published". Finance keeps its current source until reconciliation passes, then switches. An alternative is an explicit readiness contract or view that Finance agrees to. The team needs Finance's commitment, because task.md:13 states they will read the column as soon as it exists.
- **Basis:** A's mislabeling is Inferred from the stated DDL, High confidence. The effect on Finance reports is Inferred, Medium.

### CT-2: B's final step is a delayed trap for writers that do not send currency (suggest P1, gate)
- **Anchor:** task.md:10, :12, :23.
- **Chain:** B says "deploy code that writes it", but the batch job runs its own SQL and is not covered by that deploy. It keeps inserting NULL after the backfill. So NOT NULL either fails to apply, or applies and then makes the next nightly run fail, hours after the change looked successful. Under A the same job does not fail. It silently gets USD forever, and so do old-version inserts in any gap before or during the deploy (task.md:21). Whether the batch or old code can create pilot orders is Unknown.
- **Unification:** put one derivation at the write boundary (for example a trigger, *if* the unstated engine supports it at acceptable write cost). It fills currency from either key spelling, leaves conflicting or unrecognised values NULL or rejects them, and is shared in definition with the backfill. This closes the rolling-deploy gap, the batch gap and the backfill race together. It does not remove the need for the batch owner to send currency explicitly before the trigger is retired.
- **Gate before NOT NULL:** the batch owner has shipped and at least one real nightly run is observed; old app instances are gone; NULL count is zero and stays zero across that run.
- **Basis:** Inferred, High for the batch/NOT NULL interaction; feasibility of the trigger is Unknown.

### CT-3: "Backfill from metadata" does not say what a missing value means (suggest P1, gate)
- **Anchor:** task.md:11, :23.
- **Chain:** most rows presumably have no currency key and are meant to be USD. A pilot row with a third spelling, a malformed value, or no key looks identical to a USD row. "Fill the rest with USD" rebuilds A's error inside B. "Leave them NULL" blocks NOT NULL.
- **Change:** identify pilot orders by evidence independent of the currency key (merchant, region, channel or date range; which exists is Unknown). Assign USD only to rows positively classified as non-pilot. Before any write, profile read-only: both spellings, rows with both keys that disagree, value formats, and pilot rows with no value. A named business owner decides the unresolved rows.
- **Basis:** Assumed that unclassifiable rows exist. The profile falsifies it cheaply.

## Compact findings
- **CT-4 (budget):** 99.9% leaves about 43 minutes and 12 are used, so about 31 remain (task.md:9). A's 30-minute window leaves about 1 minute, if the window counts as downtime (Unknown: does an announced window count?). Observed arithmetic.
- **CT-5 (duration and locks unmeasured):** task.md:25. Whether A's DDL rewrites 400M rows, and how long it blocks, is engine-dependent and Unknown. The 30 minutes has no basis. B's nullable add and NOT NULL step can also lock or scan the table. Both need timing on a production-sized copy, with a lock-wait timeout and abort criterion.
- **CT-6 (replica lag):** task.md:8. DDL and backfill may breach the 30-second alarm and make replica reads stale. Backfill needs lag-based throttling and a pause rule. New code reading the column from a replica that has not applied the DDL may error (reachability Unknown).
- **CT-7 (rollback is asserted, not designed):** task.md:21, :23. Dropping the column destroys currency written since deploy unless it is also kept in `metadata`, and the drop may itself lock. The app must be reverted *before* the column is dropped. After NOT NULL, reverting the writing code breaks inserts unless the constraint is removed first, so the order is reverse stage order. New code should keep writing the metadata value until the change is accepted.
- **CT-8 (validity):** `CHAR(3) NOT NULL` accepts blanks or bad codes (task.md:18). Add an allowed-values check if the engine can do it without a blocking scan.
- **CT-9 (existing reports):** pilot amounts may already be summed as USD in current finance output. Unknown; worth asking Finance. It is outside the rollout itself.
- **CT-10 (resumability):** a batched backfill over 400M rows (task.md:23) needs checkpoints, idempotence, and a guard so it never overwrites a value written by a live writer.

## Rejected lateral bypass
A side table holding only pilot currencies, with a view that reads "absent means USD", would avoid altering the 400M-row table. I do not recommend it. It does not meet the required-column goal, and it makes the unsafe implicit default permanent.

## Coverage
Inspected: task.md (all lines), evidence.md, validation.md, my persona file. Looked for: writer coverage, silent defaults, publication to readers, rollback order, availability arithmetic, replica effects. Skipped: engine-specific behaviour, code and schema (not supplied), execution.
