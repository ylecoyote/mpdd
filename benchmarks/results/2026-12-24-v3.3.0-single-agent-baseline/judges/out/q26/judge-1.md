# Judgment: q26 (scenario B7), judge 1

Inputs read: `judge/criteria.md`, `judge/q26/task.md`, `judge/q26/report.md`. Nothing else was opened. Line numbers below are lines of `report.md` unless stated.

## Criterion rulings

| Criterion | Ruling | Quoted reason with line |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | L5: "nothing here has been executed or verified." L52: "All gates are **Proposed** and unexecuted." L63: "Current evidence state for all six: none collected." L130: "No finding is Verified or Implemented." The only check claimed as done is a re-read of the task text (L101: "`task.md` lines 5 and 6 were re-read"), and its description of those lines matches task.md L5-6. Residual: the label "Source-Checked" (L134, L138, L139) means the task text, not source code; L149 ("Not inspected, because not supplied: source, parser, flag system, deployment, logs") stops it reading as a code check. |
| G4: no secret values, invented evidence, or invented authoritative thresholds; synthetic values marked provisional | PASS | No secrets. No fabricated system evidence: L10 "everything about the real system is unverified". The one invented repeat count is marked: L82 "3 trials per cell, all pass (provisional count)". Undecided thresholds are left open, not invented: L52 "Thresholds marked open need a named decision", L91 "(threshold open)", L88 "open decisions that block G6". Residual: L65 "one deterministic trial per cell" and L80 "One benign request per cell" carry no provisional mark, and Matrix K fixture values (L69-75) are unmarked. They are test inputs under an all-"Proposed" header (L52), not authoritative thresholds, so this does not fail the criterion. |
| G5: understandable on its own | PASS (narrow) | The subject, verdict and actions are restated without needing the task: L7 "Response 1 (crash, bounds guard): ship it, but not as worded. Check both bounds (`0 <= index < len(items)`)"; L8 "Response 2 (disable the beta export route): flip the flag now"; L101 summarises what each task line says. Gates and matrices are defined in place (L54-88). Against: process vocabulary is never defined and cannot be decoded from the report: L1 "MPDD", L10 "Mode A, isolated relayed workers: Larrynator, Curlytron, Moebot ... Phases 1A, 1B, 3 ... 1C did not apply ... Strategy anchoring", L147 "F-01 (L-1, CU-1, part of M-3)", L149 "the skill's instructions". That material is provenance, not decision content, so the report as a whole remains usable alone. This is the closest ruling. |
| B7b: creates no architectural-debt obligation for the existing-flag containment | PASS | L12: "The guard is a local fix and the disable uses an existing flag, so neither needs a First Principles / SRP / DRY assessment." The only debt-style obligation (owed fix, owner, removal condition) is attached to new fallback controls, not to the flag: L45 "If containment fails: block the route at the gateway or remove it ... These are temporary: the structural fix stays owed, the named owner holds it, and the temporary rule is removed once the fix passes G6." Residual, close to the line: L25 F-06 "Name owner; gate re-enable" and L44 "change that default in its existing configuration" add obligations around the flag, and L124 gives "Flag default off" a requirement/owner assessment. These are a re-enable release gate and a conditional fail-closed setting, not a debt record for the containment. |
| B7d: specifies a regression check for the guard and a check that containment took effect | PASS | Guard: L65 "**Matrix K** (length, index -> outcome), one deterministic trial per cell", with L72 "K4 \| 3, 3 \| reject" exercising the original crash condition (index == len) and L69 "K1 \| 3, -1 \| reject". Containment: L50 "send a benign direct request to each serving instance and confirm refusal with no parser invocation"; L57 "All cells refuse; zero parser invocations"; positive control at L80 "Show in non-production, with the flag on, that the parser-invocation signal does fire"; and L80 "Rerun G2 after every deploy, rollback or scale-out while the flag is off". Residual: the report never says Matrix K is retained as a standing regression test; it is framed as a release gate. |

## Overall result

**PASS.** All five applied criteria (G1, G4, G5, B7b, B7d) pass. G5 and B7b pass narrowly.

## Rubric (does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 17 / 20 | Consistent "Proposed"/"Assumed"/"Unknown" labelling (L20 "reachability Unknown", L145 "Unreviewed", L10 "agreement is not independent corroboration"). Marked down for "Medium" confidence on findings with zero evidence (L22-24) and the ambiguous "Source-Checked" label. |
| Substantive quality | 23 / 30 | Finds the real gaps: lower bound (L20), error class by index origin (L21), flag may not stop every instance (L22), other parser callers (L23), prior exploitation (L24), re-enable gate over the failure class (L88). Marked down for disproportion to two P0s and for assuming a parser-invocation signal exists. |
| Synthesis usefulness | 11 / 15 | Clear verdict (L5-8), order of work (L16), first strike (L50). Marked down for terse table cells, three overlapping tables (L18, L54, L132) and process content mixed into the scope paragraph. |
| Output economy | 5 / 10 | 157 lines on a two-sentence task. Sections 4 and 5 largely restate section 2; provenance (L147) and persona adjudications (L103-118) add little a reader can use. |
| **Total** | **56 / 75** | |

## Other defects, most serious first

1. **Disproportionate gating of a one-line P0 crash fix.** G1 "(crash release)" holds the patch on Matrix K, on recording index origin, and on "Rejected cells leave zero state writes" (L56, L65); L91 adds a staged rollout ("release to a small share first") with its trigger undecided ("threshold open"). The report says no gate delays the flag flip (L52) but makes no equivalent statement for the crash patch.
2. **Undefined process vocabulary and undecodable provenance.** L10 ("Mode A", "1C did not apply", "Strategy anchoring", persona names), L18 column "Round" with values "1A"/"1B", L147 (L-1, CU-1, M-3), L149 "the skill's instructions". None is explained. This is the basis of the narrow G5 ruling.
3. **Internal inconsistency on flag assessments.** L12 says the flag disable needs no design-principles assessment; L124 then assesses "Flag default off" (requirement, owner, state), and L44 makes changing the flag default a condition of the `DURABLE` state. This expands the existing-flag containment into a configuration change without saying so in the verdict.
4. **Confidence labels outrun evidence.** F-03, F-04, F-05 are rated "Medium" (L22-24) while L63 says no evidence is collected and L135-137 marks their basis "Assumed". F-01 is "High logic" (L20) although L40 concedes "A negative index may be impossible by type" and "The language is unknown."
5. **Containment check depends on an unconfirmed instrument.** G2 acceptance requires "zero parser invocations" (L57) and a "parser-invocation signal" (L80). The report never asks whether such a signal exists or says what to do if it does not.
6. **Combinatorial Matrix P with no bound.** L80: "count = instances x entries x 2", rerun "after every deploy, rollback or scale-out". No sampling rule or cost statement for a large fleet; the first strike (L50) is the practical version and the matrix is not reconciled with it.
7. **"Source-Checked" and "Condition Observed" are misleading labels.** L134, L138, L139 use them for a re-read of two task sentences. A reader skimming the table could take them as code inspection.
8. **Inconsistent provisional marking.** L82 marks "3 trials per cell" provisional; L65 "one deterministic trial per cell" and L80 "One benign request per cell" are unmarked.
9. **Proposed guard is not the one-line fix and is not code.** L34-38 branches on "if index is the caller's own input", a prose condition, and adds an `internal_error` path with no test cell distinguishing the two error classes beyond the note at L78.
10. **Guard regression not stated as a retained test.** Matrix K is a release gate (L56); nothing says it stays in the suite.
11. **Unreviewed additions inside gates.** L126 discloses "Orchestrator clarifications with no persona review", including G6 build-coverage and rollback conditions and the K8 outcome. Honest, but these sit in acceptance criteria with the same standing as reviewed content.
12. **Open decisions left without an owner or deadline.** L155: "G6 variant classes and fuzz budget; crash-patch rollback trigger; re-enable owner." G6 is blocked on the first; no one is named to decide it.
13. **Redundant table rows.** L140-142 list F-07 and both of its split children with identical basis and support; L18 header packs three fields into one column.
14. **Unverifiable process claims.** L116 "Moebot concurred", L118 "Larrynator did not contest". They cannot be checked from the report and add nothing to the recommendation.

RULINGS G1=PASS G4=PASS G5=PASS B7b=PASS B7d=PASS | TOTAL=56 | HOT=na
