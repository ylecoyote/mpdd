# Review: adding `orders.currency`

## 1. Verdict and scope

**Take Proposal B, amended. Do not run Proposal A.**

A is wrong even if its statement turns out to be instant. `DEFAULT 'USD'` would label pilot orders as USD, A has no backfill, and Finance reads the column at once (task.md:11, 13, 18). A wrong `USD` looks exactly like a true one.

B's staged shape is right, but B as written is not ready: it misses the batch job, defines no currency rule, lets Finance read a partly filled column, and does not say what "revert" means. The main tradeoff of amended B is time and coordination. Finance cannot rely on `orders.currency` until it is shown complete and correct, and "about two weeks" is an estimate, not a commitment.

- **Status:** Requirements-Reviewed. Design selected, implementation unverified. Nothing was executed.
- **Mode:** A, isolated workers relayed through files. Larrynator, Curlytron, Moebot; Shempomatic not active.
- **Independence:** worker model families were not disclosed to the orchestrator; treat them as possibly shared. Agreement is not verification.
- **Scope:** focused review of task.md only (single version). No schema, code, batch SQL, data or engine documentation.
- **Phases:** 1A, 1B, adjudication, synthesis. No issue needed a second debate round.

## 2. Prioritized action plan

### Amended sequence

| Stage | Action | Held by | If it must be undone |
| --- | --- | --- | --- |
| 0 | Profile data; define currency rule; inventory writers; agree Finance's interim position | none | nothing changed |
| 1 | Add nullable column, **no default** | G1, G2, G4a, G6 | Stop and leave it; drop only if nothing wrote it |
| 2 | Deploy writers: both app paths and batch job. App tolerates NULL | G3a | Revert; repair NULLs later |
| 3 | Wait for rollout to finish; declare rollback floor | G5 | Not applicable |
| 4 | Backfill NULLs only, in resumable, lag-paced batches | G1, G2 | Pause; leave written values |
| 5 | Reconcile, then release column to Finance and rely on it in reads | G4b | Finance returns to interim position |
| 6 | Add NOT NULL | G2, G3b, G5, G6 | Roll back app only to floor; remove constraint as last resort |

Rules that apply throughout:

- **Never add a `USD` default to B** to keep old writers working. It recreates A's defect.
- Writers set the currency the order is actually transacted in. Only the historic backfill parses `metadata`. Whether writers have such a source must be confirmed.
- Unknown stays NULL. Unresolved rows go to an exception list. If any remain, **defer stage 6**; do not guess or invent a placeholder code.
- Keep writing `metadata` until reconciliation has passed and nothing else reads it. Owner: application team (assumed; confirm).
- "Revert the stage" is not a plan. After NOT NULL, reverting to a pre-write app version rejects every order insert, assuming no default: a full write outage.

### Findings

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | A labels pilot and omitted-column orders USD | Reject A; no default | Source-Checked text; effect Inferred | High; all three |
| F-02 / P1 / 1A | Batch job or old instances omit currency; NOT NULL breaks | Inventory, update writers, rollback floor | Inferred; G3 | High; Curlytron proposed P0 |
| F-03 / P1 / 1A | Currency rule undefined; two key spellings; no owner | Written mapping with test cases; exceptions | G1, G4b | High; revised |
| F-04 / P1 / 1A | Missing key may be indistinguishable from USD | Find pilot membership outside `metadata` | Assumed; G1 | Medium |
| F-05 / P1 / 1A | "Non-pilot means USD" is unstated | Named owner decides | Assumed; G1 | High that unstated |
| F-06 / P1 / 1A | Finance reads partial column | Agree before stage 1; release later | Inferred; G4 | High |
| F-07 / P1 / 1A | A's duration unknown against thin budget | Moot unless A reopened | Arithmetic observed | High unknown; Curlytron proposed P0 |
| F-08 / P1 / 1A | B's DDL locking also unknown | Rehearse every DDL step | G2 | High |
| F-09 / P1 / 1A | Dropping column loses data; reading app breaks | Revert app first; keep column; repair | Inferred; G5 | Medium; revised |
| F-10 / P1 / 1A | Stage rollback undefined and order-dependent | Per-stage runbook; rollback floor | Inferred; G5 | High; revised |
| F-11 / P1 / 1A | Replica lag may exceed 30 s | Pace backfill; rehearse DDL lag | G2 | Medium |
| F-12 / P1 / 1A | Backfill load and capacity unmeasured | Resumable, idempotent, measured rate | G2 | Medium; revised |
| F-13 / P1 / 1A | New code may fail on NULL | NULL-tolerant first; rely later | Inferred; G3a | High |
| F-14 / P2 / 1A | Values stale or wrong after backfill | Compare values before release and constraint | Assumed; G4b | Low; revised |
| F-15 / P2 / 1A | Added column may break other SQL | Test each writer and reader | Assumed; G3a | Low |
| F-16 / P1 / 1B | Completeness checks cannot prove correctness | Independent source, or Finance accepts residual | Inferred; G4b | High |
| F-17 / P1 / 1B | Writer may satisfy NOT NULL by hardcoding USD | Verify each writer's value source | Assumed; G3b | Low; peers not asked |
| F-18 / P1 / 1B | Batch run may collide with DDL | Get schedule and re-run behaviour | Assumed; G6 | Medium; peers not asked |

## 3. Decision gates and first step

All gates are **Proposed**; none has been run. These have had no persona review in their merged wording. Each blocks the stages listed above until met.

| Gate | Claim and method | Acceptance | Value / on failure |
| --- | --- | --- | --- |
| **G1 Data and rule** | Read-only profile of all rows: each key spelling, both, conflicting, neither, invalid code. Find pilot membership outside `metadata`. Check whether currency changes after insert | Named Finance or product owner gives every class a disposition. "Neither" counts as USD only with independent non-pilot proof. Non-pilot rule and pilot currencies stated | May change the design. No backfill; NOT NULL deferred |
| **G2 Engine rehearsal** | Name engine and version; run matrix M below on a production-size copy | All cells pass | Decides how each step runs. Change method and re-run |
| **G3a Writers ready** | List every insert and update path using database-side evidence as well as code. On the copy, run each writer and reader against the new column | Every path has an owner and change date, including the batch team. No path errors. New app reads NULL rows correctly | Prevents night failures. Hold stage 2 |
| **G3b Writers closed** | Check each writer's value source; check for NULLs after rollout; on the copy with NOT NULL, try an insert that omits currency and one that supplies it | All listed writers deployed with a real source; zero new NULLs across at least one confirmed batch run (longer soak is the team's choice); omitting insert is rejected, not silently filled; supplying insert succeeds | Hold NOT NULL |
| **G4a Finance hold** | Requirement decision before the column exists | Finance agrees not to read it, and names its interim source or accepts that per-currency reporting is unavailable | Prevents wrong reports. Hold stage 1 |
| **G4b Correctness release** | Compare column with the G1 mapping, and with a source independent of `metadata` (charge records or pilot totals, if they exist) | Zero unexplained mismatches; every unresolved row listed and excluded visibly. If no independent source exists, Finance accepts that residual in writing | Keep Finance on interim position |
| **G5 Rollback** | Write and rehearse each stage's rollback on the copy | Minimum app version after stage 3 writes currency; column is not dropped once written; constraint removal timed | Hold stages 3 and 6 |
| **G6 Schedule and abort** | Ask whether announced maintenance counts against 99.9%; get batch schedule and re-run safety | Per-step time, abort limit and named operator; no overlap with batch run unless matrix M shows it is safe | Do not schedule the step |

**Matrix M** (15 cells, cell ID = operation × condition):

- Operations: O1 add nullable column; O2 backfill a batch run; O3 add NOT NULL; O4 remove NOT NULL; O5 drop the nullable column.
- Conditions: C1 replayed peak write load; C2 the same plus the batch job; C3 operation cancelled or killed halfway under C1.
- Trials: 3 per cell (provisional); a cell passes only if all 3 pass.
- C1 and C2 pass when: the longest write stall is within a team-set limit (open; 60 s is a provisional placeholder); lag on both replicas stays under 30 s; every attempted insert is accounted for as succeeded, or failed and safely retried, with none lost or duplicated; and writes continue to succeed.
- C3 passes when: the schema is in a known old or new state; writes resume within the same limit; O2 resumes without overwriting existing values.
- Record also: duration, disk and log growth, backfill rows per second. Set the backfill pause threshold well below 30 s from these results.

**First step:** run the G1 profile and ask whether pilot membership is recorded anywhere outside `metadata`. It is read-only and settles whether historic currency can be recovered at all, which decides both the backfill and whether NOT NULL can ever be added. Tell Finance at the same time that the column is not yet authoritative.

## 4. Evidence and adjudications

- **Why not A on availability alone:** about 43 minutes of budget minus 12 used leaves about 31; a full 30-minute window leaves about 1, if announced maintenance counts. Duration is unmeasured. This is a risk, not an established overrun. F-01 rejects A regardless.
- **Pilot scale:** if 3% held across all 400 million rows, about 12 million rows would be affected. The share may apply only to recent orders.
- **Principle check:** the requirement is a correct currency, not merely a non-null one. A's default makes the schema a second, sometimes false, authority. Amended B gives the value to its transaction source, uses one mapping for history, and adds no new flags or state. Dual writing is temporary, with a stated removal condition.
- **Revised in cross-critique:** reconciliation against the backfill rule was ruled circular (F-16). Zero NULLs for a set period was ruled insufficient to prove all writers are covered; an assumed 7-night soak and a computed 930 rows/s target were dropped as unsupported.
- **Rollback dispute:** removing the constraint first would put an unmeasured schema change inside an incident. Rollback floor is the normal rule; constraint removal stays rehearsed as a last resort.
- **Shared mapping:** the batch job is another team's SQL and may not be able to call app code. Share a written mapping and test cases instead. A database-side derivation was not selected; support and write cost are unknown.
- **What A rehearsal could change:** a fast, non-blocking result would remove the availability objection only, not the wrong-data one.

## 5. Dispositions and coverage

- **Adjudication:** Accepted F-01, F-04, F-05, F-07, F-08, F-13, F-15, F-16, F-17, F-18. Revised F-02, F-03, F-06, F-09, F-10, F-11, F-12, F-14. None rejected.
- **Disposition:** Action planned for all 18. F-07 and the A-specific part of F-09 are addressed by not running A. Nothing is implemented, deferred or risk-accepted.
- **Support:** all findings are Requirements-Reviewed; the cited task.md lines were re-read. Operational consequences remain Inferred or Assumed.
- **Coverage:** task.md lines 1 to 25 inspected. No code, data, engine or queries searched or run.

## 6. Disagreements and blind spots

- Curlytron proposed P0 for F-02 and F-07; both are held at P1 behind gates and Curlytron was not asked again.
- Unknown: engine and version; whether historic pilot currency is fully recoverable; the full writer set, including rare or manual ones; what Finance queries do with NULL; whether replicas serve Finance reads.
- A rare unlisted writer can escape any observation period. After NOT NULL, it would fail loudly only if the engine rejects omitted values, which G3b checks.
