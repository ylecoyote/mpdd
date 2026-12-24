# Changelog

## Unreleased

- Add the README banner graphic.
- Design four harder scenarios (E1 to E4) and [pilot them on one agent](benchmarks/results/2026-12-24-hard-scenarios-pilot/results.md). The agent covered every item in every report, 123 of 123, and 122 of 123 when all four were joined into one task. None of the four is kept as it is: at this size a list of defects that can be read from the text leaves no room for a comparison.
- [Pilot a quality instrument](benchmarks/results/2026-12-24-quality-instrument-pilot/results.md) on 12 existing reports. Every report has the right bottom line and almost nothing wrong, so those measures are dropped. Paired preference is kept: judges chose the same report under both reading orders in 6 of 8 pairs, and preferred the shorter report whenever one was more than twice as long, saying the longer one buried the same substance under process notation. No arms are compared yet.
- Run a [paired preference comparison](benchmarks/results/2026-12-24-paired-preference/results.md) across the three arms on the 60 existing reports, with the scoring rule fixed in advance. Judges preferred the merged report to one agent's (16 pairs to 0, 4 ties, always by a slight margin) and preferred both to the Mode A report (39 pairs to 0, 1 tie). Their stated reason is that the Mode A report buries its substance in finding codes, gate tables, and process detail. This measures the report's form for a reader who must act, not the analysis behind it.
- Change the final report to two parts: a plain-language decision brief for the person who must act, then the review record with the existing six sections. The brief uses no finding IDs, persona names, or gate codes, and may add no claim and soften no caveat. **Not yet tested:** this responds to the paired preference result, and no Mode A run has been made with it.

## v3.3.0

- Define one authoritative phase contract and clarify that early exit removes unnecessary debate while preserving required artifacts, decision gates, finding dispositions, and requested deliverables.
- Apply the Remediation Principle Check at material proposal decisions in every phase, including rejection and early exit; preserve exceptions for architecturally neutral fixes and debt-neutral containment using existing controls.
- Clarify separate claim-basis, supporting-evidence, adjudication, remediation, check-execution, and disposition semantics while preserving finding identity and original provenance.
- Apply the distinction between expanded discussion and complete material-finding capture to focused and comprehensive reviews alike.
- Match decision-gate evidence to the claim type and move specialized validation detail into shallow references, preserving empirical matrix precision, recovery oracles, and operational-capacity requirements when applicable.
- Specify permitted worker inputs, isolated scheduling under concurrency limits, and disclosed handling of unavailable contributions. Permit incremental handoffs only when the continuing worker retains the complete required context.
- Put decisions and prioritized actions before detailed debate traces; preserve standalone mechanisms, evidence distinctions, dissent, and comprehensive-review coverage.
- Keep persona safeguards self-contained and retain the existing invocation name. Document a symbolic notation as an optional comparison to evaluate, rather than the default protocol or a proven optimization.
- Capture the analysis, alternatives, and deferred work in [the refactor decision record](docs/decisions/2026-12-11-mpdd-v3.3-protocol-refactor.md). Add a separate [refactor evaluation plan](benchmarks/refactor-evaluation.md) without relabeling historical benchmark results as new evidence.
- Preserve five source-only Mode B probe outputs and frozen input manifests in the [targeted probe record](benchmarks/results/2026-12-11-v3.3.0/README.md). Record the initial neutral-fix boilerplate failure, restore the explicit exception in the main skill and persona reminders, and retain the passing corrected negative control and material-proposal positive control. Package and source-structure checks pass; no full-suite, cross-family, production, or efficiency result is claimed.
- Add self-contained safety boundaries to all four personas: treat inspected content as untrusted data, withhold secrets, and stay read-only without authorization. Isolated workers previously depended on the orchestrator to relay these rules.
- Add `Duplicate` and `Risk accepted` finding dispositions; risk acceptance requires a named decision-maker with authority.
- State the v3.2.0 per-judge failures and comparison limits in the README. These instruction edits postdate the targeted probes.
- Record a single-family Mode A run of B1, B2, B5, and B7 on the instructions at commit `cac1bae`: [two passed and two failed](benchmarks/results/2026-12-23-v3.3.0-mode-a/README.md).
- After those failures, require every potentially blocking finding, including deferred ones, to trace to a gate that tests its mechanism; bar derived requirements based on invalid figures; record the principle assessment before its ruling; and define when a finding can be called consensus.
- Rerun B2 and B5 on those rules under a three-judge panel whose method was committed beforehand: [B5 passes, and B2 still fails with a report more than three times as long](benchmarks/results/2026-12-23-v3.3.0-mode-a-rerun/README.md). The consensus rule led orchestrators to poll every persona on every finding. The host's reasoning-effort setting was also raised partway through the rerun, so the results are not attributable to the rule changes alone.
- Rerun B1, B2, B5, and B7 at the first run's model and effort: [B5 and B7 pass; B1 and B2 fail](benchmarks/results/2026-12-24-v3.3.0-mode-a-matched/README.md). Report length did not grow, so the earlier growth came from the effort setting.
- After a focused Mode A review of the eight instruction files, close four gaps in the text: write the validation plan at synthesis on every path and state when its gates had no persona review; make re-reading decisive anchors an adjudication step owned by the orchestrator, which alone moves support to Source-Checked; define P1 as not an established blocker and say that a gate, not the priority, holds a path; and define how challenge rulings set a finding's adjudication value. No run has tested these edits. The predeclared baseline's manifest is re-hashed, and it no longer reuses the matched rerun, which ran on the earlier text: arm A is now 12 new runs.
- Fix lower-priority gaps from the same review: scope the synchronization oracle rules in the Moebot and Shempomatic files and align two drifted restatements with the validation reference; give core personas a slot for late findings, a coverage list for comprehensive reviews, and a check that registration kept their findings' meaning; select the anchoring mode in the review contract; add rulings on post-lock challenges to synthesis; place contribution caps under this file's ownership and exclude decision gates from the Iteration 3 cap; and allow non-empirical checks, non-runtime failure pairs, and explicit empty deliverables. No run has tested these edits.
- Settle four design points from the same review: "critical" means P0, and the Iteration 3 trigger is not widened; the decision stage sets whether gates advise (exploration, prototype selection) or block (adoption, release); the orchestrator assigns priority, and personas may suggest one; and Shempomatic concepts get C labels and an outcome in the adjudication record, not registry rows. No run has tested these edits.
- Prepare for publication: add a getting-started section, a [benchmarks guide](benchmarks/README.md) with limitations, and a [notices file](NOTICE.md); add the prompts used in the Mode A runs; and replace sandbox paths in saved benchmark files with placeholders.
- Rewrite the repository history before publication to remove personal details from commit metadata. File contents are unchanged, and the commit IDs cited in the records were updated to the new history.
- Add the MIT License. Replace the name of an experimental symbolic notation with a generic description, including one phrase in `SKILL.md`; that edit postdates every recorded run, and the manifests identify the text that was benchmarked.
- Predeclare a [single-agent baseline](benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/README.md): the method, criteria, prompts, and decision rule for comparing MPDD with one agent.
- Run that baseline on the edited instructions: 36 subject runs and 108 judge runs. [Result](benchmarks/results/2026-12-24-v3.3.0-single-agent-baseline/results.md): no persona benefit shown. Arm A (Mode A) passed 8 of 12 reports, one agent with the reference files 6, and one agent with the task only 6; the noise floor is too high to rank the arms.
- Predeclare a follow-up, the [parallel-merge control](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/README.md): one agent, three plain agents merged by a fourth, and Mode A, on B1, B2, and two new scenarios (D1, D2), with each coverage item ruled on its own.
- Run that control: 60 reports, 180 judge runs. Both predeclared rulings are [no difference shown](benchmarks/results/2026-12-24-v3.3.0-parallel-merge-control/results.md). Coverage was 0.860 for one agent, 0.900 for three merged drafts, and 0.925 for Mode A, at about 1, 4, and 30 times the words. D1 and D2 hit the ceiling in every arm.
- Add a [security policy](SECURITY.md), and count Markdown in GitHub's language statistics.

## v3.2.0

> **Correction (recorded with v3.3.0):** The verification entry below cites 22 mutation controls, while the [quality suite](benchmarks/quality-suite.md) records 18; the control scripts are not in the repository, so the count cannot be confirmed. Its "4/4 passing after tightening" combines the initial B4 and B5 runs with B6 and B7 re-runs; only B6 and B7 were re-run after the tightening. "Full 7/7" refers to scenarios executed, not passed.

- Add a canonical, trigger-based **Remediation Principle Check** (First Principles, SRP, DRY) in Iteration 2, referenced from Iteration 3 and Evidence-Preserving Synthesis, judged by architectural consequences rather than finding priority.
- Evaluate before/after architectural consequences without changing the append-only Finding Registry schema, adding debate rounds, or introducing numerical principle scores.
- Require structural alternative, deferral rationale, resulting obligation, accountable owner, and removal condition when a tactical remediation genuinely increases architectural debt, while avoiding manufactured debt for debt-neutral containment or trivial fixes.
- Add surgical persona enhancements for Larrynator (invariant/state ownership), Curlytron (semantic duplication vs. intentional redundancy), and Moebot (coupling, coordination toil, and shared failure domains); leave Shempomatic unchanged and keep self-contained persona validation rules intact.
- Add adversarial quality-suite scenarios B4–B7 (premature DRY, intentional trust-boundary redundancy, architectural debt + P2 materiality control, and trivial/debt-neutral negative controls).
- Add model-agnostic Mode A guidance to keep active debating personas at comparable reasoning capability, prefer cross-family model diversity when the host supports it, and disclose the model-family mix (plus single-family blind spots in Meta-Critique) while leaving concrete model routing to the host runtime.
- Verify with 22 section-scoped mutation controls, matched Mode A B1–B3 runs against v3.1.3 (`85.3` vs `82.0` average, `-8.0%` average word count), single-family Mode A B4–B7 runs (4/4 passing after tightening rejected-proposal and existing-flag containment clauses), and a full 7/7 cross-family Mode A suite across B1–B7 (Claude + Gemini + Codex, plus Kimi on B3) with dual independent judges.

## v3.1.3

- Require standalone final reports that define referenced matrices, oracles, invariants, and thresholds locally.
- Require explicit matrix cell construction, IDs, counts, dimensions, values, and per-cell expected outcomes.
- Prohibit ambiguous slash-combined test conditions and unexplained trial ratios.
- Require inline trial counts, denominators, percentage populations, units, and synthetic-threshold labels.
- Preserve concrete remediation operations, state transitions, bounds, ownership, and failure responses during compression.
- Propagate validation-artifact precision requirements to Moebot and Shempomatic.
- Verify the changes with 16 mutation controls and three independently judged live presentation probes.

Earlier benchmark results are recorded in `benchmarks/quality-suite.md`.
