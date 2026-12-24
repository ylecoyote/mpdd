# Larrynator, phase 1B

## Critiques of Curlytron
- **c2 / P-1, unstated invariant:** a rule that derives from `metadata` assumes every insert carries currency evidence there; the facts place only pilot currency there (task.md:11) and say nothing about the batch job's content (task.md:12). Where the key is absent the trigger must leave NULL, which closes nothing, or assume `'USD'`, which recreates F-01.
- **c2 "one component", formal validity:** a trigger beside live application code and a backfill is not one authority unless all three share one implementation, which a database rule and application code may not be able to do (engine unstated). It also needs defined precedence on insert and update, or it can overwrite an explicit writer value.
- **c2 unification, live writes:** deriving live values from `metadata` makes the free-form field the permanent source of truth. The new writer should set the column from the order's currency at creation; `metadata` parsing should serve only historical and legacy-writer rows.
- **c9 / P-2, hidden state:** writers that populate a differently named column must later be moved to `orders.currency`, adding a second cut-over with its own mixed-version period and batch-job change (task.md:10, :12).
- **c3 / P-3, formal validity:** "rollback = stop reading the column" holds only for application reads and only if every order taken meanwhile also has currency recoverable from `metadata`. Finance still reads the column (task.md:13), and the batch job's rows may carry neither.

## Proposals
| id | position | First Principles | SRP | DRY |
|---|---|---|---|---|
| P-1 trigger | Do not adopt by default; keep as a fallback only if the batch owner cannot change in time and the batch SQL shows the needed input exists | Contains omitted writes; does not create missing information | Splits value ownership between writer and database | Likely a second or third copy of the derivation rule |
| P-2 shadow name | Oppose. Prefer a Finance gate on a reconciliation result | The invariant is "Finance does not consume incomplete data", which a gate states directly | Moves a consumer-readiness concern into the schema | No rule duplication, but two column identities for one fact |
| P-3 keep writing metadata | Support, conditionally | Keeps a recovery source while the column is unproven; recovers, does not prevent | One writer function must set both from one value; column is authoritative | Intentional temporary redundancy; needs a removal condition (column accepted, no reader or rollback path depends on the key) and a mismatch check |

The P-2 opposition assumes Finance will accept a gate. task.md:13 states they read the column as soon as it exists, so that agreement has to be obtained (F-05).

## Registry check (my aliases)
- l1 to F-01, l2 to F-02, l3 to F-03/F-04, l4 to F-05, l5 to F-06, l7 to F-08, l8 to F-09, l9 to F-10, l10 to F-11, l11 to F-12: meaning kept.
- l2 also carried a required order (all writers confirmed, then backfill, then zero NULLs through a nightly run, then constraint). F-02 says only that B names none; please retain the order as its proposed remediation.
- l6 to F-07: broadened with drift (m14), which I accept. My principle note should travel with it: the authority is the writer's explicit value, not a database default.
- Priorities: no changes proposed. F-03 and F-08 should each have a Decision Gate that holds adoption while unanswered.

## New material finding
- **n1** (Assumed; confidence Medium; reachability Unknown; suggest P1): the batch job may have no currency information for the orders it inserts, in the column or in `metadata`. Then neither a code change nor a trigger is mechanical; its owner and Finance must first state the rule for those rows. Check: read the batch SQL and its source data.
