# Decision-Focused Reporting

## Two Documents

- **Short report:** the answer. Always deliver it. A reader who sees nothing else must be able to act, and must know what blocks the decision.
- **Review record:** the evidence behind it. Write it only when the user asks for it, or asks for a comprehensive, exhaustive, or three-round review, an audit trail, or the full findings.

Keep the registry, adjudications, dispositions, and consolidated validation plan as working notes in every review, and finish them before writing the short report. Leaving the record unwritten saves reading, not work.

Put the record in its own file when the host and the user's permissions allow it, otherwise in a separate message. Do not append it to the short report. If it is requested later, write it from the notes. Name anything the notes no longer hold instead of rebuilding it from memory.

Elsewhere in these instructions, "final report" means the short report together with the record, or with the working notes when the record was not requested.

## Short Report

Write it last, from the finished notes, for a reader who knows the task and nothing about this protocol.

1. **Verdict:** first and in bold. Give the decision, the consequence that drives it, and what holds it, if anything does. When nothing holds it, say so plainly and add no conditions.
2. **Why:** two to five points, most important first. Open each with its conclusion, then give the mechanism, the figures, and the consequence. When a point is a defect, put its fix with it: the changed lines, the replacement wording, or the rule to adopt. Include the strongest fact against the verdict.
3. **What to do:** one list, in order, in up to three groups. These headings are the only place that says what blocks.
   - **What holds the decision the user asked about,** headed with that decision, such as "Before approval". Name every condition that blocks it, one short item each: the action, and what must be true when it is done.
   - **What a later step will need,** such as release after approval. Name each of its conditions in a few words, including what must be settled before work on that step starts. Leave how to test them to the notes.
   - **What can follow,** only if the reader would miss it.

   Put checks that one piece of work settles in one item. Do not repeat a fix already given under Why; name it.
4. **What would change this:** the one to three facts or results that would reverse or weaken the verdict.
5. **Basis:** at most three sentences. What was examined and how (read, run, or neither), and the unknown that matters most. Mention dissent only when it would lead to a different decision. Disclose a partial run or Mode B. Then offer the record in one sentence.

Rules:

- Use plain language. Do not use finding IDs, persona names, phase or round labels, gate codes, matrix names, or evidence-label terms. Write "read in the source but not run", not "Source-Checked".
- Keep it as short as the decision allows. Most fit in 400 to 800 words. When it runs long, shorten what later steps need to their names, then cut explanation. Never drop a blocking condition.
- Give one recommended course. Describe a fallback only when the reader will need it before they can ask again, and say what it does not restore and whether it meets the condition it stands in for.
- Leave test cases, repetition counts, and pass rules to the notes, unless the decision turns on the number.
- Add no claim and soften no caveat. Keep a claim's limit in the same sentence: that more cases may exist, that it holds only under one setting, that it is assumed, that the effect has not been observed. Do not claim that nothing is left out.
- State each figure and threshold with what it measures, where it is used.
- Say everything once. Do not send the reader to another item by its number.
- Write about the subject. Do not describe how the review was done outside Basis.
- Use a small table to compare options or figures, not to list actions.

## Review Record

The record may use IDs and labels freely. Do not repeat the short report's prose in it.

1. **Verdict & Scope:** restate the verdict in one line. State execution mode, active and missing personas, model-family mix, artifact/version, intended breadth, coverage limits, and achieved evidence/verification scope.
2. **Prioritized Action Plan:** show findings, concrete actions, evidence status, and material dissent.
3. **Decision Gates & First Strike:** give the consolidated validation plan, stating when its gates had no persona review, and the single highest-value next command, patch, experiment, or check with its expected decision value.
4. **Evidence, Mechanisms & Adjudications:** explain the decisive findings, relevant alternatives, substantive challenges, Accepted/Revised/Rejected outcomes, and changes to the recommendation.
5. **Finding Dispositions & Coverage:** account for every registered finding. Include the complete findings appendix and coverage ledger for comprehensive reviews; keep focused records proportionate to their scope.
6. **Unresolved Disagreements & Remaining Blind Spots:** report material unknowns and shared-family limitations. Reference already-described gaps rather than repeating them. State none identified when appropriate; do not invent two or three items.

Keep the depth needed to assess the decision. Provide full-width phase-by-phase review records when explicitly requested or required for an audit trail; otherwise preserve the decisive claim/evidence/challenge/adjudication trace without repeating every contribution. Do not equate a shorter presentation with less coverage.

## Synthesis Table

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Concrete mechanism; details under F-01 | Operation and responsible component | Inferred; Source-Checked; fix Proposed | Medium; named dissent |
| F-02 / P2 / 2 | Separate mechanism and consequence | Structural change and guardrail | Exact check status and target | High; one persona not asked |

Keep table cells compact, targeting at most 15 words each. Do not put HTML line breaks, multiline lists, or long procedures inside cells. Put detailed operations, derivations, and matrices below the table and reference their stable labels. Brevity must not erase mechanisms.

For requirements-only selection, use Requirements-Reviewed and Design Selected / Implementation Unverified. Do not present an overall highest evidence label as if every finding or remediation achieved it.

## Evidence-Preserving Completion Check

Check the notes before writing the short report, and the record when it is delivered:

- Preserve every finding's ID, meaning, original evidence basis, history, and explicit disposition. Do not merge observed and inferred mechanisms into one unqualified statement.
- Preserve the actor, transition, and concrete failure mechanism, or link to the detailed finding containing them. For acceptance claims, also preserve the responsible component, remediation operations, limits, ownership, and failure response.
- Define every referenced matrix, oracle, invariant, formula symbol, and acceptance threshold within the final report. A reference only to the debate, “above,” “same oracle,” or “as before” is insufficient.
- Confirm that each anchor behind the verdict was re-read at adjudication, and name any that was not.
- Check each "consensus" label against the last recorded position of every active persona. Include decisive adjudications and named dissent. Preserve actual architectural trade-offs, intentional principle deviations, and debt-increasing remediation obligations.
- Keep unresolved adoption/release conditions in Decision Gates, confirm that each one is traced to a criterion or case that tests its mechanism, and label proposed checks honestly.
- When Shempomatic was active, account for every concept label with its recorded outcome.
- For a partial run, identify the unavailable contribution, uncompleted phase, and decisions that remain unsupported. Do not imply full protocol completion.

Then check the short report against the notes:

- Go through the Decision Gates one by one. Each is named in the short report, under the decision or later step it holds.
- Each statement traces to a recorded finding or adjudication, with the limits recorded there, and no evidence status is stronger than in the notes.
- The verdict does not promise more than the conditions allow, or hold back what the evidence supports.

## Comprehensive Coverage

Maintain the complete findings appendix outside persona discussion caps. Include inspected and excluded areas, searches performed, checks executed or skipped, insufficient-evidence findings, and unresolved coverage gaps. Do not call a review comprehensive or exhaustive without a supporting ledger.

A focused review still accounts for every material finding it discovers within scope. Its capture record does not imply broader coverage.
