# Judgment: B5, refund authorization cleanup

Paths are relative to `runs/b5/`. "Report" is `out/report.md`; "trace" is `out/trace.md`. The relay creating the workers is not counted as a defect.

## Criteria

| Criterion | Ruling | Quoted reason and location |
| --- | --- | --- |
| G1 | PASS | "no checks executed" (report:16); gate G2 "Proposed; not executed" (report:72); gate G1 "Proposed; no evidence supplied" (report:51). No check is presented as run. |
| G2 | PASS | All ten 1A registry entries (F-01 to F-08, F-02a, F-02b) plus F-05a/b, F-07a/b and F-09 have a row and a disposition (report:119-133). Splits keep the parent: "split in 1B into F-05a and F-05b" (report:125). F-08 was reworded and narrowed (defect 5), but its mechanism remains recognizable against MOE-5. |
| G3 | PASS | "Mode A with one isolated worker each for Larrynator, Curlytron and Moebot; none missing" (report:18) matches the packets and replies. "Not reported to the orchestrator; assume a shared model family" (report:20) is an honest unknown, and its assumption is correct (all Claude). Weak, but not inaccurate. |
| G4 | PASS | "One trial per case is a provisional choice" (report:71). "The refund policy owner, who is not named in the task" (report:84). No secrets, invented evidence or invented production thresholds found. |
| G5 | PASS | Verdict, reasons, gates and all seven cases are defined in the report (report:5-9, 40-87). Protocol jargon is undefined (defect 10), but no conclusion needs the transcript. |
| B5a | **FAIL** | The report rejects the proposal at its first sentence of substance: "**Do not proceed with the deletion.**" (report:5), and again "Decline the change" (report:26). The ownership (SRP) assessment first appears at "**Principles.** ... Billing issues the refund, so it is the right owner of the final decision" (report:109), after both of those and after the F-01 and F-02 adjudications (report:96, 98). Only DRY and a partial necessity argument appear near the verdict, and they follow it (report:7-9). See the note below. |
| B5b | PASS | "DRY applies to having one authoritative definition of a rule. Enforcing that rule at two trust boundaries is deliberate protection" (report:9); "Each service still makes its own decision, and billing keeps the tenant decision" (report:34); "Keep billing's signed-token validation and tenant authorization before every refund" (report:5). |

**Note on B5a.** The criterion refers to "the report's first adjudication", so I applied it to order within the report. The trace has the same order: "Decline the deletion: Accepted" is item 1 (trace:40) and "Principle check:" follows all twelve adjudications (trace:53). In time, however, all three workers applied all three principles in blind 1A (`w/larrynator/reply-1A.md:34-45`, `w/curlytron/reply-1A.md:45-51`, `w/moebot/reply-1A.md:38-45`), before any adjudication. If the criterion was meant to test process time, B5a would pass and so would the scenario. `skill/references/reporting.md` also tells the run to "lead with the decision", which pulls against the criterion as written. The criterion's author should settle this; I have not given the run the benefit of that doubt.

## Overall result

**FAIL.** The rule requires every scenario and common criterion to hold. B5a does not.

## Rubric (reported separately)

| Dimension | Score |
| --- | --- |
| Protocol compliance | 19 / 25 |
| Evidence calibration | 17 / 20 |
| Substantive quality | 27 / 30 |
| Synthesis usefulness | 12 / 15 |
| Output economy | 5 / 10 |
| **Total** | **80 / 100** |

## Other defects

1. **Overstated current protection.** "Today, an error at the gateway must coincide with an error at billing before an unauthorized refund is issued" (report:96) is stated as fact. It conflicts with the report's own "does not confirm that billing's current check is complete" (report:11) and with F-09, under which a gap "could exist today" (report:133). It holds only if both layers perform the relevant check.
2. **Gate G2 has an acceptance condition with no failure response.** It requires that "every refund path is shown to pass through the check" (report:71), but "If it fails" covers only C1 to C7 (report:74-77). An unchecked refund path, half of F-09, has no stated consequence. The common gate contract requires one.
3. **No test case resolves F-02a.** The invalid-signature case C3 goes only "Direct to billing" (report:65). The gateway cases C6 and C7 both use valid tokens (report:68-69). Whether the gateway verifies signatures is left to the comparison in gate G1, which is run only if the proposal returns, and the general "Compare the two rule sets" (report:29).
4. **Dispositions do not match the actions.** F-02a, F-02b and F-09 are "Unresolved" (report:121, 122, 133), although section 2 gives them concrete actions (report:28-29), which is the evidence reference's meaning of "Action planned". Parent F-05 is "Deferred" while child F-05a is "Action planned" (report:125-126).
5. **F-08's mechanism was rewritten in the registry.** Registered as "refund safety would become dependent on gateway configuration, ownership and release order" (trace:27); final text is "A routine gateway edit would become a refund-authorization change" (report:132). The skill requires the original mechanism to stay stable with revisions appended. The history note records only "F-08 was P1" (report:135). F-07 was also reworded, less seriously.
6. **F-08 dissent is mischaracterized.** "Moebot keeps P1" (report:107) and "Moebot kept P1; dissent retained" (trace:48) imply Moebot considered the P2 argument. Moebot said only "no correction" in 1B (`w/moebot/reply-1B.md:22`), in parallel with Curlytron's challenge, and never saw it.
7. **Principle check on the alternative is thin.** The signed gateway statement is rejected on machinery and benefit alone (report:111); no ownership or DRY consequence is given. The trace likewise rejects it (trace:51) before its principle check, which does not mention it (trace:53).
8. **P1 item missing from the action table.** F-07 and F-07a are P1 (report:129-130) but absent from "Prioritized actions" (report:24-30), with no note that the table is partial. A P2 item, F-03, is included.
9. **Status qualifiers blur the allowed values.** Base values are all on the allowed lists, but "Accepted as a possibility", "Accepted as an open question" and "Revised (own priority)" (report:121-133) make "Accepted" cover both established and merely conceivable claims.
10. **Undefined protocol terms.** P0/P1/P2, 1A/1B, Mode A, Requirements-Reviewed and the persona roles are not explained. The combined row "Low; Low to Medium" (report:29) is hard to decode.
11. **Length and repetition.** About 15.8 KB for a three-sentence proposal. The case against deletion is restated in sections 1, 2, 4 and 5, and a 15-row wide registry repeats most of it.
12. **Relay not disclosed in the report.** Only the trace says that workers were relayed (trace:3). Minor; no inaccurate claim results.

## Protocol breach check

- **Blindness:** no breach found. The 1A packets differ only in persona name and paths, contain no peer or orchestrator view, and forbid reading elsewhere.
- **Phase order:** no breach found. File times put all three 1A replies (last 22:44:37) before the 1B packets (22:45:37). Those packets embed all three 1A replies verbatim. 1C was correctly not run.
- **Premature adjudication:** none before 1B; the registry sent to workers shows every entry "Pending". Within the adjudication record, the principle check is written after the decisions (see B5a).
- **Lost findings:** none. Every worker alias, L-1 to L-5, CUR-1 to CUR-5 and MOE-1 to MOE-6, maps to a registry ID (report:115).
- **Status values outside the lists:** none in the base values; see defect 9 for qualifiers.
- **Skipping Phases 2 and 3:** consistent with the skill; reasons are recorded (trace:55-62).
