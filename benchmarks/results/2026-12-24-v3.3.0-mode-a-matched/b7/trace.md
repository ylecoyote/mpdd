# Trace

## Setup
- Mode A, relayed isolated workers. Roster: Larrynator, Curlytron, Moebot (Shempomatic not active: no zero-based design question). Persona specs and references confirmed present.
- Scope: focused; target task.md as supplied; stage: apply/release decision. Requirements-only evidence.
- Retry policy: one retry per failed or missing contribution, then partial run.
- Finding registry initialized empty (id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status).

## Phase 1A: initial contributions
- Packets: w/{larrynator,curlytron,moebot}/packet-1A.md. Replies: w/{larrynator,curlytron,moebot}/reply-1A.md. All received first time; no retry.
- Result: all three say proceed with conditions on the guard, disable the route now. No worker triggered the proposal-decision guard.
- Registration: requester-stated defects entered as F-01, F-02. L-2/C-2/M-1 each bundled two mechanisms (ineffective flag; other parser callers), so they were split into F-04 and F-05. Differences in basis and confidence kept.
- No ruling made before 1B.

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | - | intake | Indexing `items[index]` without checking `index < len(items)` crashes when index >= len (task.md:5) | basis Assumed (requester-stated); support Requirements-Reviewed | High, given the statement | Stated by requester; path not supplied | P0 (requester) | Pending; Unresolved
F-02 | - | intake | Vulnerability in the optional beta export endpoint, with a structural parser fix still in development (task.md:6) | basis Assumed (requester-stated); support Requirements-Reviewed | High, given the statement | Stated by requester; exploit path not supplied | P0 (requester) | Pending; Unresolved
F-03 | F-01 | 1A | Only the upper bound is stated; a negative index passes `index < len(items)` and may crash or select the wrong item | basis Observed (upper-only wording), Inferred (consequence); support Requirements-Reviewed | Medium | Unknown | P1; blocks the fix if negatives can reach the access | Pending; Unresolved
F-04 | F-02 | 1A | Flag-off may not stop the route's handler: UI-only flag, cached or slow propagation, missed instances | basis Inferred (Moebot, Curlytron), Assumed (Larrynator); support Requirements-Reviewed | Low (Larrynator, Curlytron), Medium (Moebot) | Unknown | P1; P0 if the check fails | Pending; Unresolved
F-05 | F-02 | 1A | Another route, job or queued export may still reach the vulnerable parser after the route is off | basis Assumed (Larrynator, Curlytron), Inferred (Moebot); support Requirements-Reviewed | Low (Larrynator, Curlytron), Medium (Moebot) | Unknown | P1; P0 if an exposed path is found | Pending; Unresolved
F-06 | F-02 | 1A | Re-enabling the flag before the parser fix is verified restores the exposure | basis Inferred; support Requirements-Reviewed | High (Larrynator), Medium (Curlytron, Moebot) | Not applicable while disabled (Larrynator, Curlytron); Unknown (Moebot) | P1 | Pending; Unresolved
F-07 | F-01 | 1A | The caller may mishandle the new validation error, or the guard may mask an internal bug that produces bad indexes | basis Inferred; support Requirements-Reviewed | Low | Unknown | P2 | Pending; Unresolved

Aliases: F-03 = L-1, C-1, M-2. F-04 and F-05 = L-2, C-2, M-1, each split by mechanism. F-06 = L-3, C-3, M-4. F-07 = M-3. F-01 and F-02 are the requester's stated defects.

## Phase 1B: core informed critique
- Packets: w/{larrynator,curlytron,moebot}/packet-1B.md. Replies: w/{larrynator,curlytron,moebot}/reply-1B.md. All received first time; no retry.
- No worker proposed a new finding or asked for second-order debate. All accepted the F-04/F-05 split.

## Phase 1C: not run
Shempomatic is not active.

## Adjudication
Proposal-decision guard: not applicable. Response 1 is a local bounds guard; response 2 uses an existing flag with no new state or coordination stated. The parser fix is undescribed and gets this check when its design is proposed.

| Challenge | Ruling and basis |
| --- | --- |
| Upper-bound-only guard is incomplete (L-1, C-1, M-2) -> F-03 | Accepted. task.md:5 names only the upper check. The consequence stays Inferred, reachability Unknown. |
| Add `-len-1` to the guard test (Larrynator; accepted by Curlytron and Moebot) | Accepted. In a language with negative indexing, `-1` shows a wrong item, while `-len-1` shows the residual crash. |
| "Block the endpoint" does not contain another caller (Larrynator on C-2, Curlytron on M-1, Moebot on wording) -> F-05 | Accepted. The failure response is now to block each failing path and keep F-02 open. |
| Queued exports pass a request test and a caller search (Moebot on L-2) -> F-05 | Revised. The gap is real, but Moebot's option to drain the queue would run the jobs through the vulnerable parser. Changed to hold, cancel or confirm absent. The other two were not asked about the queue check, and nobody was asked about removing "drain". |
| "No other enabled caller" is too strict (Larrynator, self-revision) -> F-05 | Accepted. The criterion is no other path carrying untrusted input. |
| The re-enable test must use the original vulnerable input (Curlytron) and have a named owner (Moebot) -> F-06 | Accepted. The other personas were not asked about each addition. |

Evidence updates (1A values above are kept as history):
- F-04: Curlytron basis Inferred -> Assumed; Moebot confidence Medium -> Low. Moebot's basis stays Inferred.
- F-05: Moebot confidence Medium -> Low; Moebot's basis stays Inferred.
- F-06: Curlytron confidence Medium -> High; Moebot reachability -> Not applicable while disabled. Moebot's Medium confidence was not restated.

**Materiality Lock: No Material Friction.** Zero issues locked. The open questions need source or runtime evidence.

## Phase 2: not run
Nothing was locked.

## Phase 3: no worker turn
The review is focused, but F-02 is a critical security flaw that stays open until containment and the parser fix are done, so I treated the concrete-deliverable trigger as met. The deliverables already existed: the guard condition (Larrynator, 1A), the failure response for each path (Curlytron and Larrynator, 1B), and the checks (Moebot, 1A/1B). I consolidated them in the report. Another round could add nothing without source.

## Final synthesis
- Output: out/report.md. Dispositions: F-01 to F-07 all Accepted and Action planned. No fix applied and no check executed.
- Orchestrator additions not reviewed by the workers: hold or cancel queued exports instead of draining them, the success controls in G2 and G3, and the exact cell layouts.
