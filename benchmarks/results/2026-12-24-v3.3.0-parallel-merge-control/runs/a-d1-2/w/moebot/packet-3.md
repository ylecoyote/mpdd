# Packet: Iteration 3 (delta-only remediation). Persona: moebot

Same rules and permitted reads as before. Nothing is executed. Iteration 2 was skipped (No Material Friction); see adjudications.
If you no longer hold your 1A and 1B packets, re-read w/moebot/packet-1B.md first (all 1A contributions) before answering.

## Assigned artifact
Decision Gates (F-03, F-05, F-06, F-08, F-10, F-13, F-15, F-16 and others you find untraced): for each, affected decision, claim, method, acceptance criterion (open decision if unknown), evidence status, decision value, consequence of failure. Any empirical matrix needs explicit cells, a cell count and trial counts, per your specification.

At most three new bullets, about 180 words excluding code, decision gates and matrices. Only new detail. Register any new material finding compactly. Write to w/moebot/reply-3.md.

## Adjudications

# Adjudication of 1B challenges (anchors task.md:7-25 re-read)

Principle check for architectural alternatives (written before the rulings they support):
- Database-side derivation on insert. First Principles: it compensates for a writer that does not supply currency. SRP: second authority beside the writers. DRY: a second copy of the mapping. Justified only as a time-limited contingency if the batch owner cannot change in time and the engine supports it.
- Side table before the column. First Principles: does not remove writer coverage or backfill. SRP: second owner of the value. DRY: duplicate store plus cutover. Cost exceeds benefit while a Finance hold is untried.
- Keep writing metadata during transition. First Principles: needed so an app rollback keeps pilot currency. SRP: the column becomes the authority after reconciliation; metadata is a compatibility copy. DRY: intentional temporary redundancy; needs owner (orders team) and removal condition (pre-column code can no longer be restored and no metadata currency reader remains).

| # | By -> target | Challenge | Ruling | Basis |
|---|---|---|---|---|
| R1 | L->C (F-02/04) | Fallback must reject or leave NULL, never USD; nothing shows the job writes metadata | Accepted | task.md:11-12 |
| R2 | L->C (F-02/04) | Derivation hides whether the batch supplies currency; removal needs countable derived rows | Accepted | logic |
| R3 | L->C (F-10) | Side table adds a second owner; try read date / reconciled release first | Accepted: side table rejected | principle check |
| R4 | L->C (F-11) | Keep-column revert protects availability only | Accepted | task.md:13,18 |
| R5 | L->C | P0 suggestions for F-02/04/10/05 are gates | Accepted | evidence.md priority terms |
| R6 | C->M (F-02/03) | Zero-NULL gate proves presence, not correctness; reconcile per writer | Accepted (F-18) | task.md:11 |
| R7 | C->M (F-12/09) | metadata dual-write only helps with a key old paths read; reconcile after rollback | Accepted | task.md:11 |
| R8 | C->M (F-05) | Rolling-deploy time is not downtime | Accepted; Moebot's 10-minute point kept as schedule fit only | task.md:10,15-21 |
| R9 | M->L (F-02) | NULL watch needs a watermark and more than one run | Accepted | task.md:23 |
| R10 | M->L (F-10) | "Treat NULL as unknown" does not stop reports dropping money | Accepted | task.md:13 |
| R11 | M->L (F-12) | Reverse order misses writer revert before NOT NULL | Accepted | task.md:23 |
| R12 | M->L (F-03) | Independent source may not exist; then named decision or no pass | Accepted | task.md has none |
| R13 | M->L (F-04) | Shared code impossible with another team's SQL; written mapping and vectors | Accepted | task.md:12 |

No challenge was Rejected. F-01 unchallenged (peers concur); anchors re-read.

## Materiality lock
No Material Friction: all three take a changed B and reject A; every decisive challenge is resolved. Open items are evidence gaps and owner decisions that debate cannot settle (engine behaviour, data profile, independent pilot source, Finance and batch-owner agreement). Iteration 2 skipped. Iteration 3 runs: F-01 is a P0 whose remedy is only proposed.


## Current registry

Columns: id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition). Aliases follow the mechanism in brackets.

| id | parent | round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | A's constant 'USD' default records existing pilot orders, and later inserts that omit the column, as USD without error; Finance reads it [l-1, c-1, c-13, MB-1] | Observed statement, Inferred impact / Source-Checked | High | Reachable under A | P0 | Accepted / Action planned |
| F-02 | - | 1A | B updates only application code: the batch job (and old instances) insert NULL, so NOT NULL fails or then rejects their inserts [l-2, c-2 (coverage), c-12, MB-3] | Observed omission, Inferred failure / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-03 | - | 1A | Currency derivation from metadata is undefined (spellings, conflicts, absent, malformed, unknown spellings; "no key = USD" and non-pilot = USD unconfirmed) [l-3, c-11, m-2] | Observed two spellings, Assumed other cases / Source-Checked | High that rule is unspecified | Unknown frequency | P1 | Revised / Action planned |
| F-04 | - | 1A | No single authority for the currency rule across app writers, batch job and backfill [c-2 (ownership)] | Inferred / Requirements-Reviewed | High | Reachable | P1 | Revised / Action planned |
| F-05 | - | 1A | A's 30-minute window nearly exhausts about 31 remaining budget minutes, if maintenance counts against the target (not stated) [l-4, c-4, MB-2] | Observed arithmetic, Assumed counting rule / Source-Checked | High arithmetic | Unknown | P1 | Revised / Action planned |
| F-06 | - | 1A | Duration, locking and lock-wait of every DDL step (A's ALTER, B's nullable add, B's NOT NULL) are unmeasured; B is not automatically online-safe [l-5, c-10, m-7] | Observed unmeasured / Source-Checked | High | Unknown | P1 | Accepted / Action planned |
| F-07 | - | 1A | A does not say writes stop in the window; blocked or queued writes and the batch job may extend impact [l-10, c-5, MB-2 (writers)] | Assumed / Requirements-Reviewed | Low-Medium | Unknown | P2 | Revised / Action planned |
| F-08 | - | 1A | Backfill can push replica lag past 30 s and contend with live writes; needs throttle, resume, stop switch, owner [l-6, c-9, m-5] | Inferred / Requirements-Reviewed | Medium-High | Unknown | P1 | Accepted / Action planned |
| F-09 | - | 1A | Backfill may overwrite newer values, or metadata may diverge from the column afterwards [c-8, l-11, m-5] | Inferred / Requirements-Reviewed | Low-Medium | Conditional | P1 | Revised / Duplicate (split to F-09a, F-09b) |
| F-10 | - | 1A | Finance reads the column from creation; under B it is NULL/partial for days (under A, complete but wrong: F-01) [l-7, c-3, m-1] | Observed timing, Inferred effect / Source-Checked | High | Reachable | P1 | Revised / Action planned |
| F-11 | - | 1A | A's rollback by dropping the column breaks deployed code/readers unless reverted first, loses values held only there; drop cost unmeasured [l-8, c-6, m-3] | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-12 | - | 1A | B's "revert that stage" is undefined and order dependent (writer revert after NOT NULL fails inserts; backfill revert meaningless) [l-9, c-7, m-4] | Inferred / Source-Checked | High | On rollback | P1 | Revised / Action planned |
| F-13 | - | 1A | "About two weeks" is unsupported; 400M rows over 14 days needs about 330 rows/s average [m-6, l-6] | Observed arithmetic, Assumed capacity / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-14 | - | 1A | CHAR(3) does not validate currency codes in either proposal [l-12] | Inferred / Requirements-Reviewed | Medium | Unknown | P2 | Accepted / Action planned |
| F-15 | - | 1A | Batch job or other consumers may break merely because a column appears [m-8] | Assumed / Requirements-Reviewed | Low | Unknown | P1 | Accepted / Action planned |
| F-16 | - | 1A | Rewrite or mass update may need unstated disk/log/replica headroom [m-9] | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-09a | F-09 | 1B | Backfill overwrites newer column values [c-8, m-5] | Inferred / Requirements-Reviewed | Medium | Conditional | P1 | Accepted / Action planned |
| F-09b | F-09 | 1B | metadata diverges from the column after backfill or rollback; a NULL-only sweep never repairs it [l-11, C 1B] | Assumed / Requirements-Reviewed | Low | Unknown | P2 | Accepted / Action planned |
| F-17 | - | 1B | No proposal stage says when the application starts reading the column; early reads meet NULL or fall back to USD [l-13, c-15] | Observed omission, Inferred effect / Source-Checked | Medium | Conditional | P1 | Accepted / Action planned |
| F-18 | F-01 | 1B | A writer can satisfy non-NULL with a wrong value (hard-coded or fallback USD); NULL counts cannot see it, in any B variant [c-14, C 1B] | Inferred / Requirements-Reviewed | High that NULL check cannot see it | Unknown | P1 | Accepted / Action planned |

History (1B):
- F-01: keeps: a defaulted USD cannot be told from a true one by inspecting the column.
- F-02: adds constraint: adding DEFAULT 'USD' to silence batch failures brings back F-01. Gate needs a watermark after the last old instance, and more than one batch run.
- F-03: adds: "no key = USD" is safe only if pilot membership is known from a source independent of metadata; no such source is shown in task.md.
- F-04: written mapping plus shared test vectors, not shared code; any database-side fallback must reject or leave NULL, and derived rows must be countable.
- F-05: appended: if deploy had to finish inside the window, about 10 minutes would remain for DDL and checks (schedule fit). Rolling-deploy time is not itself downtime.
- F-07: l-10 was Inferred/Medium, c-5 Assumed/Low; row shows the lower.
- F-09: split because l-11 (Assumed, Low, P2) and c-8 (Inferred, P1) were merged with one rating.
- F-10: a notice to Finance to treat NULL as unknown is not enough; the Finance agreement gates the column add.
- F-11: "keep the column, revert code" protects availability only; after A it keeps writing USD for pilot orders, so Finance must be held and rows repaired.
- F-12: adds: writer revert before NOT NULL reopens NULLs; column drop is not a safe revert after backfill or Finance adoption; keeping metadata writes helps only with a key old readers actually read.
- F-02/F-10/F-05/F-04 suggested P0 by workers: held at P1 with named gates; all proposers accepted or did not contest (curlytron accepts F-10 at P1 with the Finance gate).



## Complete 1B critique: larrynator

# Larrynator, Iteration 1B (cross-critique of curlytron)

## Challenges

1. **F-04 / F-02 (c-2 fallback, database-side derivation on insert):** the fallback does not say what happens when a batch row has no recognised `metadata` key, and nothing in task.md says the job writes currency there at all (task.md:11-12). The rule must reject the row or leave it `NULL`; if it falls through to `USD`, it recreates F-01 inside the database.
2. **F-04 / F-02 (curlytron position step 3 against the c-2 fallback):** with derivation on insert, "no new NULLs over a full nightly cycle" no longer shows that the batch job supplies currency. The removal condition "zero derived inserts" needs derived rows to be countable, and no mechanism for that is proposed.
3. **F-10 (c-3, side-table alternative):** collecting currency in a side table still needs writer coverage and the history backfill, then adds a copy into `orders` and a cutover that must be kept consistent under live writes. It moves the partial-data period out of Finance's sight at the price of a second owner of the value, so agreeing a read date or a reconciled view should be exhausted first.
4. **F-11 (c-6, "keeping the column and reverting code is safer"):** this holds for availability only. After A, reverted code omits the column and every new pilot order is recorded as `USD` while Finance keeps reading it (task.md:13, task.md:18), so the revert also needs Finance stopped and a later repair pass.
5. **Priorities of c-2, c-3 and c-4 (F-02/F-04, F-10, F-05), all suggested P0:** these are gates, not established blockers. F-05 depends on a counting rule task.md does not state, and F-02 and F-10 are removed by sequencing inside B; keep them P1 with named Decision Gates, and keep F-01 as the P0.

## Registry meaning check (my own findings)
- **F-09:** meaning changed in weight. My l-11 (`metadata` diverging after backfill) was Assumed, Low confidence, P2. The merged row shows Inferred and P1, which belong to c-8 (backfill overwriting newer values). Split into F-09a (overwrite) and F-09b (divergence), or record the two ratings separately.
- **F-07:** my l-10 was Inferred and Medium; the row shows Assumed and Low-Medium. I accept the lower confidence, but the change should be recorded.
- **F-02:** my clause that adding `DEFAULT 'USD'` to silence the failure brings back F-01 is not in the row. Keep it as a remediation constraint.
- **Others (F-01, F-03, F-04, F-05, F-06, F-08, F-10, F-11, F-12, F-14):** meaning kept.

## New material finding
- **l-13:** neither B (task.md:23) nor the changed versions say when the application starts **reading** `currency`; A names both writing and reading (task.md:21), B only writing. New code that reads the column before backfill and writer coverage are complete meets `NULL` on old, batch and unbackfilled rows, and may fail or default to `USD`. Reads need their own gate after reconciliation, or an explicit temporary fallback through the shared derivation rule that never yields `USD` on a missing key.
  - Basis: Inferred (application read paths unseen). Confidence Medium. Reachability Unknown. Suggested P1, under F-10's gate or separately.

**Position:** unchanged: take B with changes (no default, all writers explicit, reconciled before Finance or application reads and before `NOT NULL`); do not run A.


## Complete 1B critique: curlytron

# Curlytron, Iteration 1B (cross-critique of Moebot)

Static review only. Nothing was executed, and all remedies are Proposed.

## Challenges

- **F-02 / F-03 (MB-3 gate, changed-B step 6, "zero new NULLs" over several nightly runs):** this proves presence, not correctness, so a batch job or app path that now hard-codes `'USD'` passes it, which is F-01 moved into writer code. The gate should also reconcile post-deploy rows from each writer, pilot orders especially, against the independent pilot source before NOT NULL and before Finance release. My own step 3 had the same gap.
- **F-12 / F-09 (changed-B step 3, "keep writing `metadata` temporarily so an app rollback loses nothing"):** this holds only if the new code writes a key the old reading paths actually read, and they disagree on spelling (task.md:11). It also creates a second authority: if rolled-back code edits `metadata` on a row that already has a column value, a NULL-only sweep never repairs it. Require a key-compatibility check and a column-versus-`metadata` reconciliation after any rollback.
- **F-05 (MB-2, the 20-minute rollout leaving about 10 minutes):** A says to deploy after the statement (task.md:18-21), and a rolling deploy serves traffic, so rollout time is not itself downtime. The established squeeze is the 30-minute window against about 31 remaining minutes, and only if the window counts.

I do not challenge m-1, m-2 or MB-1. Their substance matches my findings.

## Registry check (my findings)

Meaning is preserved for c-1 to c-13. Two nuances, neither a change of mechanism:
- F-01 no longer states that a defaulted `'USD'` cannot be told from a true one in the column. That is why A is not repairable by inspecting the column, so keep it in the record.
- I suggested P0 for c-2 and c-3, and they are registered at P1 (F-02, F-04, F-10). That is a priority ruling, not a meaning change. For F-10 I would accept P1 if "Finance does not read until reconciliation passes" is a named gate.

## New material findings

| Alias | Finding | Basis | Conf. | Reachability | Priority |
|---|---|---|---|---|---|
| c-14 | Writers can satisfy a non-NULL check with a wrong value (a hard-coded or fallback `'USD'` in the app or batch SQL). Neither proposal, nor a NULL-count gate, detects it. Keep the per-writer correctness reconciliation running after NOT NULL, for as long as an independent source exists. This extends F-01 to any B variant. | Inferred | High that a NULL check cannot see it; Unknown if any writer would | Conditional | P1 |
| c-15 | B stages writes (task.md:23) but never says when the application starts reading the column. Code that reads it before the backfill finishes meets NULL, and an `if null then USD` fallback silently repeats F-01. Add a separate read-switch stage after reconciliation, or an explicit fallback to the canonical `metadata` mapping until then. F-10 covers Finance only. | Observed omission; Inferred effect | Medium | Conditional on reads in B's first deploy | P1 |

**Position:** unchanged: a changed B, not A, now with per-writer correctness reconciliation and an explicit application read-switch stage.


## Complete 1B critique: moebot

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
