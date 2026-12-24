# MPDD trace (Mode A, relayed workers)

Contract: focused; adoption/release stage; Strategy anchoring; artifact task.md; roster larrynator, curlytron, moebot (shempomatic not selected: no greenfield or premise question). Retry policy: one retry per failed worker. Registry initialised empty.

## 1A
Packets: w/{larrynator,curlytron,moebot}/packet-1A.md. Replies: w/{larrynator,curlytron,moebot}/reply-1A.md. All three received.

Registration (orchestrator priorities; unestablished defects held at P1 with a gate rather than the suggested P0 on M-1, M-2, M-3, CU-1):
```
id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
F-01 (L-1, CU-1, M-3 part) | - | 1A | Upper-bound-only guard lets a negative index pass: wrong element or fault | condition Observed (task.md:5), consequence Assumed (language) / Unreviewed | High logic | Unknown | P1 | Pending / Unresolved
F-02 (L-4, M-3 part) | - | 1A | If index is internally derived, a validation error blames the caller and hides an internal defect | Assumed / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-03 (L-3, CU-3, M-1) | - | 1A | Flag off may not stop the route: cache, restart, flag-source outage default, cohort override, UI-only gating, queued export work | Assumed / Unreviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved
F-04 (L-2, CU-2, M-2 part) | - | 1A | Vulnerable parser may be reachable through entry points the flag does not gate | Inferred (Curlytron: Assumed; Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved
F-05 (L-5, CU-4, M-2 part) | - | 1A | Disabling does not reveal or remedy exploitation before the disable; logs may rotate | Inferred gap (Curlytron: Assumed; Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-06 (L-6, CU-5, M-5) | - | 1A | No owner or re-enable condition: route may be turned on before the fix is verified | Inferred (Moebot: Assumed) / Unreviewed | Medium | Unknown | P1 | Pending / Unresolved
F-07 (M-3 part) | - | 1A | Guard placed after side effects leaves partial work; shared mutable items allows check/access race | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-08 (M-4) | - | 1A | Same unchecked index pattern at sibling call sites | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
F-09 (M-6) | - | 1A | Beta users and clients lose workflow or retry against disabled route | Assumed / Unreviewed | Low | Unknown | P2 | Pending / Unresolved
```

## 1B
Packets: w/*/packet-1B.md. Replies: w/*/reply-1B.md. All three received; each confirmed registration.

## Adjudication (task.md:5-6 re-read)
Principle check applicability: the local guard and the existing-flag disable are debt-neutral; no separate assessment.
Fallback proposals that add a rule outside the endpoint (deny the input at the shared parser; gateway block): requirement = no path reaches the flaw; owner = the parser for an input rule, the gateway for a route block; one parser rule avoids per-route copies (DRY) but changes parser behaviour. Both are temporary containment: keep the structural fix as the obligation, name an owner, remove the temporary rule once the fix passes the re-enable gate. Selected only as conditional fallbacks.

A-1 Lower bound as separate P0 (Larrynator vs CU-1): Accepted challenge. F-01 stays P1; `0 <= index` is an acceptance condition of the P0 crash patch unless the type excludes negatives.
A-2 Static one-repo caller search is too weak (Larrynator): Accepted. F-04 search covers services/packages shipping the parser, dynamic dispatch, older running deployments.
A-3 Rejection alone does not show non-invocation (Larrynator, Moebot): Accepted. Parser-side signal, with a non-production flag-on control showing it can fire.
A-4 One-instance benign request is insufficient (Moebot): Accepted. Evidence per serving instance.
A-5 Restart and flag-outage checks split from the immediate probe (Curlytron): Revised. Per-instance probe gates "contained now"; restart/outage behaviour comes from configuration or a non-production drill and gates "containment durable". No production outage.
A-6 Single-input regression can pass a non-structural patch (Larrynator): Accepted. Re-enable tests the failure class and every entry point.
A-7 Index origin must be checked inside the patch, not after (Larrynator): Accepted.
A-8 No new counter in hotfix (Curlytron vs M-3): Revised. Use the existing internal-error and logging path, which must reach alerting; no new counter required.
A-9 Lock vs snapshot (Curlytron): Accepted, only if items is shared; guard and access use one consistent copy.
A-10 M-1/M-2 as P0 (Curlytron): Accepted. F-03, F-04 stay P1 and hold any "contained" declaration, not the flag flip. Moebot concurs.
A-11 Fallback needed if flag fails (Moebot): Accepted. Gateway block or route removal.
A-12 F-04 basis "Inferred" too strong (Moebot): Accepted. Basis Assumed.
A-13 F-06 priority (Moebot): Accepted. P1; Larrynator does not contest.
A-14 Sibling search and accessor (Curlytron): Accepted. Search does not hold the patch.
A-15 No new unavailable response (Curlytron): Accepted. Existing flag-off response; messaging separate.
Registry changes: F-01 consequence basis Inferred conditional on Assumed language (len() does not identify the language); F-02 gains alias "upstream off-by-one masked"; F-07 split into F-07a (side effects before guard) and F-07b (check/access race, cross-ref F-02), F-07 retained as parent; F-04 entry points include aliases, versioned routes, internal callers; F-10 (CU-6) registered: previously produced export files or links remain retrievable if the flaw affects output contents or access, 1B, Assumed, Low, Unknown, P2.

## Materiality lock
No Material Friction: every decisive challenge is resolved above; zero issues locked; Iteration 2 skipped. Iteration 3 is triggered because both stated P0 flaws remain unremediated. No 1C (Shempomatic inactive).

## Phases 1C and 2
1C not run (Shempomatic inactive). 2 skipped: No Material Friction, zero issues locked. No packets or replies.

## 3
Packets: w/*/packet-3.md. Replies: w/*/reply-3.md. All three received; no new material findings.
Adjudications (principle assessment written before each ruling):
- P-1 Two-sided guard, error class by origin, placed before side effects (Larrynator). Local guard, principle check not triggered. Accepted. Unknown origin -> internal error.
- P-2 Containment and re-enable states (Larrynator). Requirement: flaw unreachable until fixed; owner: route/flag owner; no new runtime state, the states are a checklist. Accepted. Orchestrator note: FIXED may be reached from any contained state; DURABLE must hold before ENABLED.
- P-3 Shared checked-read helper (Curlytron). Requirement: index in range; owner: the access code; one rule only if duplicates exist. Accepted conditionally on the F-08 search; not part of the hotfix.
- P-4 Single parse function returning a validated type (Curlytron). Requirement: unvalidated input never reaches consumers; owner: parser module; centralises the rule, but adds caller coupling and depends on an unseen flaw class. Revised: design candidate for the structural fix, not selected.
- P-5 Flag default resolves to off (Curlytron). Requirement: off survives failure; owner: flag configuration; no new state. Accepted (matters only if it does not already).
- P-6 Gates G1-G6 and rollout steps (Moebot). Accepted with orchestrator clarifications: K cells follow the error class by origin; K8 expected outcome stated; Matrix P limited to flag-gated entry points (a parser-level block would invoke the parser), other entry points judged in G4; G6 adds Larrynator's build-coverage and rollback condition. These clarifications had no persona review.

## Synthesis
out/report.md written. F-10 left Pending (registered in 1B, not challenged or re-read).
