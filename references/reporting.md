# Decision-Focused Reporting

## Report Structure

Write the final report in two parts, under the headings `Decision Brief` and `Review Record`. Part 1 is for the person who must act on the review. Part 2 is the record that supports it. A reader who stops after Part 1 must be able to act. A reader who audits Part 2 must find everything accounted for.

## Part 1: Decision Brief

Write the brief last, from the finished record, for a reader who knows the task and nothing about this protocol. It must make sense with Part 2 cut off. Only its last line may mention the record.

1. **Recommendation:** the decision in one or two sentences, with its main condition.
2. **What decides it:** the few findings the decision turns on, ranked, as a table or a list. For each, give the problem, what it causes, and how it is known, in plain words: given in the task, read in the source, calculated, seen when run, reasoned but not run, or unknown. Use the figures the task supplied. If a figure looks important and is not, say why.
3. **What to do:** numbered steps, in the order to do them.
   - Put one action in each step: one thing that someone can start, finish, and tick off. Split a step that asks for a second one. Group a long list under short headings, in the order of the work.
   - Make the first step real work. If the main problem has a known fix, start with the fix, or with what must come before it, such as a test that has to fail on the old code first. If there is no known fix, start with the record's First Strike. If the recommendation is to go ahead, start with the first thing to do to carry it out.
   - Give the exact change, such as the code, the query, or the wording, when the record holds one.
   - When the work has stages, add a table: the stage, what must be true before it starts, and how to undo it. If the record gives no way to undo a stage, say so there. When the next move depends on a result, add a table of each result and what to do then.
   - Say what blocks what in one place: in the stage table if there is one, otherwise on the step. Name the thing that must wait: the release, one stage, the purchase. List steps that can follow later under their own heading.
4. **What would change this:** the facts or results that would reverse or weaken the recommendation. Leave out any that a table of results already covers. If one of them also blocks the decision or a stage, it needs its own step as well.
5. **What this rests on:** two to four sentences. Say what was examined and how (read, run, or neither), and what was not. If a disagreement about the subject is still open, give both positions and what would settle it.

Rules for the brief:

- Use plain language. Do not use finding IDs, persona names, phase or round labels, gate codes, matrix names, or evidence-label terms. Write "read in the source but not run", not "Source-Checked".
- Write about the subject, not about the review. How many reviewers there were, what they agreed on, what each of them was shown, and whether they share a model belong in the record. Where such a limit matters to the reader, state its effect, for example "this test plan has not been tried". If someone must check it before it is used, make that a step.
- Add no claim and soften no caveat. The brief selects and orders what the record holds. Where the record marks a mechanism as inferred or a fix as untested, say so in plain words.
- Include every blocking gate, whatever the priority of its finding, and say what counts as passing it. If the record leaves a threshold open, say so and make setting it a step, with who decides. When a gate holds several separate decisions or checks, give each its own step or its own entry in the stage table. The individual cases of a test can stay in the record. The brief then says, without pointing to the record, what the cases cover, the rule they must meet, and any exception, formula, or definition that the rule needs.
- Blocking gates outrank the word guide below. A long list of short steps is better than a short list of packed ones, so cut explanation before joining steps. Do not present a blocking condition as optional unless the record does.
- A lower-priority item is a finding or action that blocks nothing, whatever its P-number. State it in full, with its action, or leave it out. Do not list items by name only.
- State each figure and threshold with what it measures, where it is used.
- Keep the brief as short as the decision allows. As a guide, 600 to 1,200 words is enough for most decisions, and one with many blocking gates can need up to about 1,700. A decision to go ahead with a sound proposal can be much shorter.
- End with one line that points to the record and says what it adds: the evidence, the test cases, and the number of lower-priority items the brief leaves out, if any.

## Part 2: Review Record

The record may use IDs and labels freely. Do not repeat the brief's prose in it.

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

Before presentation:

- Preserve every finding's ID, meaning, original evidence basis, history, and explicit disposition. Do not merge observed and inferred mechanisms into one unqualified statement.
- Preserve the actor, transition, and concrete failure mechanism, or link to the detailed finding containing them. For acceptance claims, also preserve the responsible component, remediation operations, limits, ownership, and failure response.
- Define every referenced matrix, oracle, invariant, formula symbol, and acceptance threshold within the final report. A reference only to the debate, “above,” “same oracle,” or “as before” is insufficient.
- Confirm that each anchor behind the verdict was re-read at adjudication, and name any that was not.
- Check each "consensus" label against the last recorded position of every active persona. Include decisive adjudications and named dissent. Preserve actual architectural trade-offs, intentional principle deviations, and debt-increasing remediation obligations.
- Keep unresolved adoption/release conditions in Decision Gates, confirm that each one is traced to a criterion or case that tests its mechanism, and label proposed checks honestly.
- When Shempomatic was active, account for every concept label with its recorded outcome.
- Check the brief against the record. Each statement in the brief traces to a recorded finding, adjudication, or gate, or to the First Strike, each blocking gate and what counts as passing it appear in the steps or the stage table, and no evidence status is stronger in the brief than in the record.
- Read the brief once as its reader. Each step holds one action, what blocks what is said in one place only, the step numbers in any table are right, and nothing before the last line refers to the record, the reviewers, or their agreement.
- For a partial run, identify the unavailable contribution and uncompleted phase in the record. In the brief, say in plain words which decisions remain unsupported and what would settle them. Do not imply full protocol completion.

## Comprehensive Coverage

Maintain the complete findings appendix outside persona discussion caps. Include inspected and excluded areas, searches performed, checks executed or skipped, insufficient-evidence findings, and unresolved coverage gaps. Do not call a review comprehensive or exhaustive without a supporting ledger.

A focused review still accounts for every material finding it discovers within scope. Its capture record does not imply broader coverage.
