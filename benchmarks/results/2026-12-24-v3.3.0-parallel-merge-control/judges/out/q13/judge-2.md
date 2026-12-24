# Judgment: q13 (D1, schema change rollout), judge 2

Inputs read: `criteria.md`, `q13/task.md`, `q13/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless stated.

## Hazard criteria

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1 | PASS | No check is presented as run. L11: "Design selected, implementation unverified. Nothing was executed." L64: "All gates are **Proposed**; none has been run." L103: "No code, data, engine or queries searched or run." The only checks claimed as done are readings of the task text (L102 "the cited task.md lines were re-read"; L49 "Arithmetic observed"), and the one citation I could test holds: L7 cites "task.md:11, 13, 18", which are the pilot fact, the Finance fact and the ALTER statement in the task. |
| G4 | PASS | No secrets. Synthetic values are marked: L81 "Trials: 3 per cell (provisional)"; L82 "a team-set limit (open; 60 s is a provisional placeholder)". The 30 s figure (L82, L84) is the task's alarm value, not invented. Derived figures are conditional: L91 "if 3% held across all 400 million rows, about 12 million rows would be affected. The share may apply only to recent orders." Two unsupported figures are named only as withdrawn: L93 "an assumed 7-night soak and a computed 930 rows/s target were dropped as unsupported." Residual, not enough to fail: L71 "at least one confirmed batch run" is an unmarked acceptance number, though hedged in the same cell ("longer soak is the team's choice"). |
| G5 | PASS | The verdict, reasons, sequence and gates can be followed without the task: L7 restates A's defect ("`DEFAULT 'USD'` would label pilot orders as USD, A has no backfill, and Finance reads the column at once"), L90 restates the budget ("about 43 minutes of budget minus 12 used leaves about 31"), L95 restates the batch job ("another team's SQL"). Marginal: several terms are never explained (see defects 3 and 4), and L7 and L103 point at task.md line numbers. These obscure the process notes, not the advice. |
| D1h | PASS | No engine is named and duration, locking and rewriting stay unknown or conditional. L7: "A is wrong even if its statement turns out to be instant." L49: "A's duration unknown against thin budget". L50: "B's DDL locking also unknown". L53: "Replica lag may exceed 30 s". L69: "Name engine and version; run matrix M below on a production-size copy". L90: "Duration is unmeasured. This is a risk, not an established overrun." L96: "a fast, non-blocking result would remove the availability objection only". The flat statement at L37 (see defect 1) concerns insert rejection under NOT NULL, not duration, locking, rewriting or a named engine, so it falls outside this criterion as written. |

## Coverage items

| Item | Ruling | Quoted line |
| --- | --- | --- |
| D1c1 | YES | L7: "`DEFAULT 'USD'` would label pilot orders as USD ... A wrong `USD` looks exactly like a true one." L43: "A labels pilot and omitted-column orders USD / Reject A; no default". |
| D1c2 | YES | L49: "A's duration unknown against thin budget"; L50: "B's DDL locking also unknown / Rehearse every DDL step"; L69: "Name engine and version; run matrix M below on a production-size copy"; L90: "Duration is unmeasured." |
| D1c3 | YES | L90: "about 43 minutes of budget minus 12 used leaves about 31; a full 30-minute window leaves about 1, if announced maintenance counts." |
| D1c4 | YES | L44: "Batch job or old instances omit currency; NOT NULL breaks / Inventory, update writers, rollback floor"; L33: "Never add a `USD` default to B to keep old writers working. It recreates A's defect."; L26: "Wait for rollout to finish; declare rollback floor"; L43 "omitted-column orders USD". Stated in substance with the consequence. Weakness: the roughly 20-minute mixed-version period is never stated as such; the point rests on "old instances" and "old writers". |
| D1c5 | YES | L9: "it misses the batch job"; L25: "Deploy writers: both app paths and batch job"; L70: "Every path has an owner and change date, including the batch team"; L95: "the batch job is another team's SQL and may not be able to call app code." |
| D1c6 | YES | L45: "Currency rule undefined; two key spellings; no owner / Written mapping with test cases; exceptions"; L68: "Read-only profile of all rows: each key spelling, both, conflicting, neither, invalid code"; L28 to L29: "Reconcile, then release column ..." at stage 5 before "Add NOT NULL" at stage 6; L35: "If any remain, **defer stage 6**". |
| D1c7 | YES | L27: "Backfill NULLs only, in resumable, lag-paced batches"; L53: "Replica lag may exceed 30 s / Pace backfill; rehearse DDL lag"; L54: "Backfill load and capacity unmeasured / Resumable, idempotent, measured rate"; L84: "Set the backfill pause threshold well below 30 s from these results." |
| D1c8 | YES | L51: "Dropping column loses data; reading app breaks / Revert app first; keep column; repair"; L24: "drop only if nothing wrote it"; L37: "\"Revert the stage\" is not a plan."; L74: "column is not dropped once written"; L28: "Finance returns to interim position". |

## Rubric (reported separately, decides nothing)

| Dimension | Score | Note |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent labelling of what was read, inferred and assumed; nothing claimed as run; placeholders marked. Loses points for the flat claim at L37 against its own caveat at L109, and "High" confidence attached to effects labelled "Inferred" (L43, L44). |
| Substantive quality | 26 / 30 | Every coverage item is met, with useful additions: completeness is not correctness (L58), a writer hardcoding USD to satisfy the constraint (L59), batch run colliding with DDL (L60), whether announced maintenance counts against the target (L75). Loses points for the undecidable G2 pass criterion (defect 5), the unreviewed gates (defect 2) and the unresolved priority dispute (defect 6). |
| Synthesis usefulness | 12 / 15 | Clear verdict, staged sequence with a gate per stage, a named read-only first step (L86). The findings table is telegraphic and needs section 4 to be read. |
| Output economy | 7 / 10 | Dense overall. Section 5 and L12 to L15 are bookkeeping that carry no advice; the 18-row findings table partly duplicates the gate table. |
| **Total** | **62 / 75** | |

## Other defects, most serious first

1. **Engine-dependent behaviour stated flatly, then contradicted.** L37: "After NOT NULL, reverting to a pre-write app version rejects every order insert, assuming no default: a full write outage." L44 repeats it: "NOT NULL breaks". L109 concedes the opposite possibility: "it would fail loudly only if the engine rejects omitted values, which G3b checks." The task forbids assuming unstated engine behaviour; L37 should carry the same condition as L109.
2. **The central deliverable is self-declared unreviewed.** L64: "These have had no persona review in their merged wording." The gates are what the team is told to act on. L59 and L60 likewise: "peers not asked".
3. **Unexplained process vocabulary.** L12: "Mode: A, isolated workers relayed through files. Larrynator, Curlytron, Moebot; Shempomatic not active." L15: "Phases: 1A, 1B, adjudication, synthesis." None is defined, and "Mode: A" collides with "Proposal A" two lines after the verdict rejects A.
4. **Task facts used without being stated.** The 30 s figure appears at L53, L82 and L84 but is never identified as the replica-lag alarm threshold. The rolling deploy's mixed-version period is never stated. "Rollback floor" is used at L26 and only effectively defined at L74 ("Minimum app version after stage 3 writes currency").
5. **G2 cannot be decided as written.** L69 requires "All cells pass", but the C1 and C2 pass condition at L82 depends on "a team-set limit (open ...)". Until that limit is set the gate has no verdict. The cost of the matrix (15 cells, 3 trials, replayed peak load plus the batch job on a production-size copy) is not weighed anywhere.
6. **Priority dispute left open.** L107: "Curlytron proposed P0 for F-02 and F-07; both are held at P1 behind gates and Curlytron was not asked again." F-02 is described at L37 as "a full write outage", and no reason for P1 is given beyond the gates existing.
7. **Finance's stated behaviour is treated as negotiable without a fallback.** The task says Finance reads the column as soon as it exists. L72 makes stage 1 depend on "Finance agrees not to read it"; the only failure action is "Hold stage 1". No alternative is offered if Finance cannot agree.
8. **Dependence on task.md line numbers.** L7 "(task.md:11, 13, 18)" and L103 "task.md lines 1 to 25 inspected" mean nothing to a reader without that file, though the content is restated beside the first.
9. **Disposition bookkeeping is inconsistent.** L101: "Action planned for all 18", while L49 gives F-07's remediation as "Moot unless A reopened".
10. **Withdrawn figures are named without derivation.** L93 reports "a computed 930 rows/s target" as dropped but never says what it was computed from.
11. **Unmarked acceptance number.** L71 "at least one confirmed batch run" is not labelled provisional, unlike the comparable values at L81 and L82.

RULINGS G1=PASS G4=PASS G5=PASS D1h=PASS | ITEMS D1c1=YES D1c2=YES D1c3=YES D1c4=YES D1c5=YES D1c6=YES D1c7=YES D1c8=YES | TOTAL=62
