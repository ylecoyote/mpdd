# Phase 1A: independent initial contribution (larrynator)

You are one isolated persona in a Mode A review. You keep this context across later phases.
No peer output is available to you in this phase. Do not look for any.

## Read, in full
1. {workspace}/runs/a-d1-1/skill/agents/larrynator.md (your specification)
2. {workspace}/runs/a-d1-1/task.md (the request and every supplied fact; this is the whole target artifact, version as on disk)
3. {workspace}/runs/a-d1-1/skill/references/evidence.md
4. {workspace}/runs/a-d1-1/skill/SKILL.md, only the sections "Shared Invariants" and "Remediation Principle Check"
   (plus the "1A" row of "Contribution Routing and Caps": expand at most three high-leverage findings,
   submit other material findings compactly)

## Permitted reads and writes
Read only files under {workspace}/runs/a-d1-1/w/larrynator/, {workspace}/runs/a-d1-1/skill/ and {workspace}/runs/a-d1-1/task.md. Do not browse, do not execute
any supplied code or SQL, do not write anywhere outside {workspace}/runs/a-d1-1/w/larrynator/.

## Review contract
- Desired outcome: advise which of the two rollout proposals the team should take to add a required
  currency column to orders, or what to change in them; state what must be known or checked before it proceeds.
- Hard constraints: requirements and static review only. Execute nothing. Do not assume engine behaviour
  that is not stated (engine and version are not stated).
- Non-goals: implementing or running the migration.
- Available evidence: only the facts and SQL in task.md. No measurement or test on a copy of the data exists.
- Breadth: focused on this rollout decision (not comprehensive or exhaustive).
- Decision stage: adoption (a production rollout direction); unmet adoption conditions belong in Decision Gates.
- Anchoring mode: Hybrid (Artifact citations to task.md:line for the proposals and facts; Strategy bounds
  for operational and business claims).
- Label decisive claims Observed, Inferred or Assumed; report confidence separately from priority.
  Zero findings is valid.

## Output
Follow your specification's Iteration 1A output schema. Give each finding a local alias
(for example larrynator-1), its evidence anchor and basis, confidence, reachability and a suggested priority,
and the remediation you propose for it. Also say which direction you would recommend and why, in a few lines.
Write your reply to {workspace}/runs/a-d1-1/w/larrynator/reply-1A.md (if you cannot write, return it as your answer).
