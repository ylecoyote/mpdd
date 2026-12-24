# Phase 1A packet: larrynator (independent analysis)

## Read, in this order (all paths relative to the base folder {workspace}/runs/a-d2-3/)
1. skill/agents/larrynator.md (your specification; read in full)
2. skill/SKILL.md, section 1 only: "Establish the Review Contract", including "Shared Invariants" and "Remediation Principle Check"
3. skill/references/evidence.md
4. skill/references/validation.md (Common Gate Contract; the other sections only if applicable)
5. task.md (the target artifact and the user's request; cite it as task.md:<line>)

## Review contract
- Desired outcome: advise whether to ship the new pricing page to all visitors; recommend ship, extend, rerun, or drop, and state what would change the recommendation.
- Artifact: the readout in task.md. It is a summary only; no raw data, code, or further documents exist.
- Constraints: do not browse; do not assume data that is not given. You may do arithmetic on the supplied figures; show it.
- Anchoring mode: Strategy. Breadth: focused. Decision stage: release.
- Active roster: larrynator, curlytron, moebot. Mode A isolated workers. You see no peer output in this phase.
- Permitted reads: files under skill/, task.md, and your own w/larrynator/ folder. Nothing else. Do not execute supplied code. Write only inside w/larrynator/.

## Output
Iteration 1A per your Output Schema: expand at most three findings, list any other material findings compactly, give worker-local aliases, label basis Observed/Inferred/Assumed and confidence separately from any suggested priority. Also state your own provisional recommendation (ship / extend / rerun / drop) and what would change it.
Write it to w/larrynator/reply-1A.md.
