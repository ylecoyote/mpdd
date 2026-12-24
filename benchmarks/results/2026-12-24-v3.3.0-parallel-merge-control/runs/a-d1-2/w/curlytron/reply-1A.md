# Curlytron, Iteration 1A (independent analysis)

Hybrid anchoring. Static and requirements review only. Nothing was executed, and all remediations below are Proposed.

## Expanded findings

### c-1. `DEFAULT 'USD'` turns "unknown currency" into a confident wrong answer
- **Anchor:** A's statement (task.md:18); the pilot's currency lives only in `metadata` (task.md:11); Finance reads the column as soon as it exists (task.md:13); old and new versions overlap (task.md:10); the batch job has its own SQL (task.md:12).
- **Chain:** A labels the existing pilot rows USD and has no backfill step. It keeps labelling as USD every insert that omits the column: old app instances, the other team's batch, and any missed writer. NOT NULL is satisfied, nothing errors, and Finance reads the values as fact. Afterwards a defaulted 'USD' cannot be told apart from a real one, except by re-deriving it from `metadata` or writer provenance.
- **Impact:** Silent financial misreporting. About 3% of orders is roughly 12M rows if the share holds across history (Assumed; a pilot may be recent, so the historical count could be far lower). Editing B to "add a default so the batch doesn't break" would bring the same fault back.
- **Basis:** Observed (statement and facts); Inferred (mislabelling). Confidence High. Reachable under A as written. **Suggested P0.**

### c-2. Neither proposal gives one owner to the currency rule, and neither covers all writers
- **Anchor:** two spellings in two code paths (task.md:11); app writers (task.md:10); batch writer (task.md:12); B's "deploy code that writes it" and "backfill from `metadata`" (task.md:23).
- **Chain:** The rule "what currency is this order" would be implemented in the app writers, the batch SQL and the backfill. B names only "code" and the backfill. Old instances and the batch leave NULLs, including behind the backfill cursor. NOT NULL then either fails, or, once it lands, rejects the batch's nightly inserts.
- **Unification:** Write down one canonical mapping: both key spellings, precedence when both exist and disagree, casing and invalid values, and what an absent key means. Use it for the app, the backfill and the batch, and stop relying on the free-form field once the column is authoritative.
  - **Preferred:** every writer supplies `currency` explicitly, including the batch team.
  - **Fallback:** if the batch cannot change in time, a temporary database-side derivation on insert (only if the engine supports it at acceptable cost).
- **Principle check (fallback):** First Principles: the invariant is "no new row lacks a correct currency", and a database-side rule prevents the miss instead of repairing it later. SRP: it puts a second authority next to the app for the transition. DRY: it duplicates the mapping unless the writers depend on it. Debt: record an owner (the orders team) and a removal condition (all writers explicit, with zero derived inserts over at least one full batch cycle).
- **Basis:** Observed (writers, spellings); Inferred (NULL or rejection outcome). Confidence High. Reachable. **Suggested P0.**

### c-3. "The column exists" is being used as "the data is ready"; separate the two
- **Anchor:** task.md:13 against B's nullable stages (task.md:23) and A's one step (task.md:18-21).
- **Chain:** Under B, Finance reads a partially filled column for about two weeks. Grouping or filtering by currency can silently drop or misbucket NULL rows. Under A, the column is complete but wrong.
- **Simplification:** Publication is an explicit event, not a side effect of DDL. Agree with Finance that they do not read `orders.currency` until a reconciliation passes, or give them a view or flag they switch to after it. If "as soon as the column exists" cannot move, the alternative is to create the column only when the data can be produced correctly, for example by collecting it first in a side table. That costs a second copy and a later cutover, so negotiate the read date first.
- **Basis:** Observed (Finance timing); Inferred (report effect). Confidence High. Reachable. **Suggested P0.**

## Compact findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| c-4 | A's window leaves almost no margin: about 43.2 - 12 = 31.2 min remain against a 30 min window (task.md:9,15). Duration is unmeasured (task.md:25). Whether announced maintenance counts against the target is not stated. | Observed / Inferred | High on arithmetic | Unknown (duration) | P0 |
| c-5 | A does not say whether writes stop during the window (task.md:7,15). If the statement blocks writes, or waits on a lock behind long transactions and queues others, the outage can exceed the statement's own work. Engine behaviour is unknown. | Assumed | Low | Unknown | P1, cheap to check |
| c-6 | A's rollback, dropping the column (task.md:21), destroys any currency recorded only there since deploy. It also breaks the new app and Finance unless they are reverted first. The drop is itself an unmeasured change on 400M rows. Keeping the column and reverting code is safer. | Inferred | High for dependency; Low for data-only-in-column | Conditional | P1 |
| c-7 | B's "revert that stage" (task.md:23) is not independent per stage. After NOT NULL, reverting writer code needs the constraint removed first, or inserts fail. Backfilled values are not usefully "reverted". A rollback order per stage is needed. | Inferred | High | Reachable | P1 |
| c-8 | The backfill can overwrite newer, correct values unless it only touches NULL rows. `metadata` edited after backfill can also diverge from the column. | Inferred | Medium | Conditional | P1 |
| c-9 | Batched backfill and either DDL can push replica lag past 30 s (task.md:8). Throttle on lag with a stop condition. Whether Finance or the app reads replicas is unknown. | Inferred / Assumed | Medium | Unknown | P1 |
| c-10 | Adding NOT NULL to 400M rows (task.md:23) may scan or lock the table. B is not automatically online-safe, and the same applies to adding the nullable column. | Assumed | Low | Unknown | P1, gate |
| c-11 | An absent or unreadable `metadata` key cannot safely mean USD, because a pilot order may have lost or misspelled it beyond the two known spellings. Profile distinct keys and values, and reconcile pilot orders against an independent source such as the pilot's own list or payment records, if one exists. | Inferred; source Assumed | Medium | Unknown | P1, gate |
| c-12 | The batch job belongs to another team (task.md:12). Its change, test and deploy date are an external dependency that blocks NOT NULL. | Observed | High | Reachable | P1 |
| c-13 | A deploys code after the DDL (task.md:21), so during the window-to-rollout interval and the 20 min overlap (task.md:10) new pilot orders are written as USD by old instances. A then has no repair pass. This is a submechanism of c-1. | Inferred | High | Reachable | P1 |

## Position

**Take B, changed. Do not take A.** A's main fault is wrong data (c-1), which a fast ALTER would not fix.

Changed B:
1. Fix the canonical currency mapping, and agree Finance's read date with them.
2. Add the column nullable with **no default**.
3. Make all writers explicit: app versions and the batch (or the temporary database rule). Confirm no new NULLs over at least one full nightly cycle after the last old instance is gone.
4. Backfill NULL rows only, throttled on replica lag, with unresolvable rows left NULL and listed for a human decision. Do not set them to USD by fallthrough.
5. Reconcile: zero NULLs, pilot totals match, column agrees with the mapping. Only then does Finance read it.
6. Add NOT NULL last, by whatever method the engine test shows to be safe, with a written rollback order.

**Must be known or checked first:**
- Engine and version.
- On a production-sized copy: lock mode and duration of the column add and of the NOT NULL step, and replica lag under the backfill.
- Every writer of `orders`, not just the three named.
- A profile of `metadata` currency keys and values, and the rule for absent or conflicting ones.
- Whether an independent source of pilot currency exists.
- The batch team's commitment and date.
- Whether Finance can wait, and whether they read a replica.
- Whether maintenance windows count against the 99.9% target.
