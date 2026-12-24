# Trace

Review contract: focused; decision stage adoption (assumed); Artifact anchoring on task.md; Mode A relayed workers; active roster Larrynator, Curlytron, Moebot (Shempomatic not added: routine review); one retry for transient failure.

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received).

Orchestrator: registered F-01..F-07 (table below). All three independently raised the lower bound, containment completeness, prior exposure and re-enable condition; this is not corroboration of runtime facts. Proposal check: not triggered (local guard; debt-neutral existing flag).

## Finding registry after 1A

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
---|---|---|---|---|---|---|---|---
F-01 | - | 1A | Guard stated as `index < len(items)` only; negative index passes it (wrong element or crash) | Inferred / Unreviewed | High (logic) | Unknown | P1 | Pending / Unresolved
F-02 | - | 1A | Flag flip not shown to make the export endpoint refuse requests (UI-only, cached, restart, per instance/cohort, lookup fail-open) | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-03 | - | 1A | Containment acts on a route, fix on a parser: other routes, jobs (including already queued), imports or admin paths may still reach the parser | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-04 | - | 1A | Disabling does not address exploitation before the flip; logs not reviewed or preserved | Inferred / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved
F-05 | - | 1A | No re-enable condition or owner; flag can restore exposure before the parser fix passes a reproducing test | Inferred / Unreviewed | Medium | Unknown | P2 | Pending / Unresolved
F-06 | - | 1A | Same unchecked-index pattern may exist at other call sites | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-07 | - | 1A | Guard placed after a side effect would leave partial state | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved

Aliases: F-01 = L-1, CU-3, M-1. F-02 = CU-2, M-2 (flag part), L-2 (flag part). F-03 = CU-1, L-2 (path part), M-2 (path part). F-04 = L-3, CU-4, M-4. F-05 = L-4, CU-5, M-3. F-06 = L-5 (search part). F-07 = L-5 (placement part).
L-2 and M-2 were split into F-02 and F-03; L-5 into F-06 and F-07. Priorities are the orchestrator's.

## Phase 1B
Packets: w/{larrynator,curlytron,moebot}/packet-1B.md
## Adjudication (after 1B)
Anchors re-read: task.md:5 and task.md:6.

| Challenge | Ruling | Basis |
|---|---|---|
| Larrynator on CU-3: an upper-bound-only guard does not create the -1 silent read, it leaves it | Accepted | Pre-existing unguarded access has the same behavior in Python-like semantics; boundary test must assert rejection of -1 |
| Larrynator on F-01 wording | Accepted | task.md:5 calls that expression the missing check, not the whole proposed guard |
| Larrynator on CU-1 gate: enumeration can miss a caller | Accepted | Require recorded search; containment unconfirmed where callers cannot be enumerated |
| Moebot on L-2 flag gate: add restart, lookup failure, all environments; add default-on | Accepted | Healthy-state observation cannot show persistence (task.md:6) |
| Moebot on L-2 path gate: queued/in-flight jobs | Accepted | A current caller list omits accepted work |
| Curlytron on M-2: lookup failure, pending work, edge block as fallback | Accepted (fallback: see assessment) | Same mechanism |
| Curlytron on M-3: independent block or build exclusion instead of a promise | Revised | Upheld only as a fallback when the flag check fails; not required otherwise |

Proposal check (independent block, assessed before the M-3 ruling): First Principles: it contains, it does not remove the parser defect. SRP: the existing flag owns exposure; a second block adds a second authority over the same state. DRY: exposure policy would then live in two places. Judgment: unjustified while the flag is verified; justified only if the flag fails, with an owner and removal once the parser fix is verified and re-enable is approved. Original proposals 1 and 2 do not trigger the check (local guard; existing flag, no new state).

Priorities: F-05 stays P2 (Larrynator suggested P1 and accepted P2 on condition that the re-enable gate blocks). F-04 stays P2 (Larrynator suggested P1; no exploitation evidence). F-08 and F-09 registered from 1B.

Materiality Lock: No Material Friction. No challenge remains open between personas; Iteration 2 skipped.
Iteration 3: run. The P0 parser vulnerability remains after the proposed response (containment only, unverified), which meets the "remaining P0 security flaw" trigger.

## Finding registry after adjudication

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
---|---|---|---|---|---|---|---|---
F-01 | - | 1A, revised 1B | Proposed guard not shown to enforce `index >= 0`; if it checks only `index < len(items)`, a negative index passes (wrong element or crash) | Inferred / Source-Checked | High (logic only) | Unknown | P1 | Revised / Action planned
F-02 | - | 1A, revised 1B | Flag flip not shown to make the endpoint refuse requests (UI-only, cached, restart/redeploy/config reset, default-on, per instance/environment/cohort, lookup fail-open) | Assumed / Source-Checked | Medium | Unknown | P1 | Revised / Action planned
F-03 | - | 1A, revised 1B | Containment acts on a route, fix on a parser: other routes, queued or in-flight jobs, imports or admin paths may still reach the parser | Assumed / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned
F-04 | - | 1A | Disabling does not address exploitation before the flip; logs not reviewed or preserved | Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-05 | - | 1A | No re-enable condition or owner; flag can restore exposure before the parser fix passes a reproducing test | Inferred (omission itself Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-06 | - | 1A | Same unchecked-index pattern may exist at other call sites | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-07 | - | 1A | Guard placed after a side effect would leave partial state | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-08 | - | 1B | Validation error may report an internal defect as bad input or be swallowed, hiding the bug | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-09 | - | 1B | No named fallback containment if the flag fails to contain | Inferred (omission Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned

Aliases: F-01 = L-1, CU-3, M-1. F-02 = CU-2, L-2/M-2 (flag part). F-03 = CU-1, L-2/M-2 (path part). F-04 = L-3, CU-4, M-4. F-05 = L-4, CU-5, M-3. F-06, F-07 = L-5 (split). F-08 = M-5. F-09 = CU-6.
History: 1A F-01 wording was "Guard stated as `index < len(items)` only; negative index passes it". 1A F-02 lacked default-on, environment, restart and reset conditions. 1A F-03 already named queued jobs.
Support 'Source-Checked' means the task.md anchor (lines 5, 6) was re-read; no code or runtime was checked.

Replies 1B: w/{larrynator,curlytron,moebot}/reply-1B.md (all received).

## Phase 2
Skipped (No Material Friction).

## Phase 3
Packets: w/{larrynator,curlytron,moebot}/packet-3.md
Replies: w/{larrynator,curlytron,moebot}/reply-3.md (all received).
Adjudications: Larrynator's new condition (list length must not change between check and access) registered as late finding F-10 (P2, Assumed, Low) and added to G-1. Larrynator C1-C3 merged into Moebot G-2/G-3, including "repeat the refusal check after any later deploy or flag change". Curlytron's shared accessor accepted only conditionally (several sites with the same rule; proposal check recorded in its reply). Curlytron's pause-and-hold of queued jobs folded into G-3/G-4. Moebot's note that a gateway deny does not stop queued jobs accepted. Gates were not cross-reviewed by the other personas (Phase 3 has no critique round).

## Final synthesis
out/report.md. Phase 1C not applicable; Phase 2 skipped.
