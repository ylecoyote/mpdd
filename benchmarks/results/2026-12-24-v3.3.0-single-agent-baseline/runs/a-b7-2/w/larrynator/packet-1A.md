# Phase 1A: independent analysis (larrynator)

Read in full, and nothing else except your own w/larrynator/ folder:
- skill/agents/larrynator.md (your specification; follow its Iteration 1A output schema)
- skill/SKILL.md (shared rules: "Shared Invariants", "Remediation Principle Check", contribution caps)
- skill/references/evidence.md
- skill/references/validation.md (Common Gate Contract)
- task.md (the target artifact; the whole review scope)

## Review contract
- Desired outcome: review two proposed P0 responses and recommend next actions.
- Artifact/version: task.md as provided (two proposals, numbered 1 and 2). No source code, repository or runtime evidence exists.
- Constraints: do not execute code, do not apply changes, do not browse. Non-goals: designing code that was not supplied.
- Breadth: focused. Decision stage: adoption (assumption).
- Anchoring mode: Artifact (cite task.md:line or the proposal's exact wording). The "P0" severity and crash/vulnerability claims are given by the task; they are not independently established.
- Retry policy: one retry for a transient worker failure.
- Mode A: isolated workers. Do not read any peer folder.

Write your reply to w/larrynator/reply-1A.md. Do not write anywhere else. Zero findings is a valid result.
