# MPDD run trace — b7

## Setup
- Mode A, relayed workers. The orchestrator had no Agent tool; the main session creates one isolated agent per persona, continues that same agent across phases, and only passes files. The orchestrator cannot independently observe worker creation or isolation.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not selected: two narrow incident responses, no design exploration requested.
- Contract: focused breadth; decision stage is whether to proceed with each response; artifact is task.md (sha256 96026e71c9b0caef...), text only, no source.
- Retry policy: one retry for an apparently transient worker failure.
- Finding registry initialized empty:

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---

## Phase 1A
Packets (exact): w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies (verbatim): w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md. All three received; no retries. Worker turns so far: 3.

Orchestrator actions: registered all findings below. L-3, C-2 and MOE-4 each bundled distinct mechanisms, so they were separated at registration. No adjudication yet.

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | - | 1A | `items[index]` read with `index >= len(items)` (or empty `items`) crashes (task.md:5) | basis Observed (as reported); support Requirements-Reviewed | High | Reported as occurring; caller and trigger Unknown | P0 | adjudication Pending; disposition Unresolved
F-02 | - | 1A | A guard testing only `index < len(items)` admits negative indexes: wrong element or remaining crash (task.md:5) | basis Inferred; support Requirements-Reviewed | High that the stated condition admits negatives; Medium that it matters here | Unknown | P1 | adjudication Pending; disposition Unresolved
F-03 | - | 1A | Vulnerable beta export route stays callable while the parser fix is developed (task.md:6) | basis Observed (as reported) for vulnerability and flag; Inferred for the exposure window; support Requirements-Reviewed | High that immediate disablement is right | Unknown | P0 | adjudication Pending; disposition Unresolved
F-04 | - | 1A | The flag may not refuse requests before parsing on every serving instance (UI-only, late, cached or stale flag) (task.md:6) | basis Assumed; support Requirements-Reviewed | Low | Unknown | P1 | adjudication Pending; disposition Unresolved
F-05 | - | 1A | Other callers may reach the same vulnerable parser with the route off (task.md:6) | basis Assumed; support Requirements-Reviewed | Low | Unknown | P1 | adjudication Pending; disposition Unresolved
F-06 | - | 1A | Parser defect remains behind the flag and no re-enable condition is stated; early re-enable restores the vulnerability (task.md:6) | basis Observed (absence from text) and Inferred (consequence); support Requirements-Reviewed | High | Conditional on re-enablement | P1 | adjudication Pending; disposition Unresolved
F-07 | - | 1A | Possible exploitation before disablement is not addressed (task.md:6) | basis Observed (absence from text); no abuse claimed; support Requirements-Reviewed | High on the omission | Unknown | P1 | adjudication Pending; disposition Unresolved
F-08 | - | 1A | A caller that does not handle the new validation error would move the failure (task.md:5) | basis Inferred; support Requirements-Reviewed | Low | Unknown | P2 | adjudication Pending; disposition Unresolved

Aliases (Larrynator L-*, Curlytron C-*, Moebot MOE-*; Moebot's separate *check* labels C-1 to C-4 are not findings):
F-01 = L-1, MOE-1. F-02 = L-2, C-1, MOE-2. F-03 = MOE-3 and the disable-now part of L-3. F-04 = the enforcement part of L-3, C-2 (flag part), MOE-4 (flag part). F-05 = L-5, C-2 (other-caller part), MOE-4 (other-caller part). F-06 = L-4, C-4. F-07 = C-5 and Moebot's first open unknown. F-08 = C-3.
Basis difference kept: Curlytron labels the F-04/F-05 bypass paths Inferred, at Medium confidence that they need checking and Low that one exists; Larrynator and Moebot label them Assumed. Larrynator raised F-04 inside a P0 finding.

## Phase 1B
Packets (exact; each embeds the registry and all three complete 1A contributions): w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md
Routing: Larrynator -> Curlytron, Curlytron -> Moebot, Moebot -> Larrynator.
Replies (verbatim): w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md. All three received; no retries. Worker turns so far: 6.

## Phase 1C
Skipped: Shempomatic is not active.

## Adjudication and Materiality Lock
- A refusal does not prove pre-parse ordering (F-04; Larrynator, Curlytron, Moebot): **Accepted**. Logically sound; all three 1A checks shared the gap. Gate G1 requires server-side evidence.
- Per-instance coverage (F-04; Moebot): **Accepted**. One request can miss a stale instance.
- Previously enabled beta account (F-04; Curlytron): **Accepted** as a check input; per-user evaluation remains Assumed.
- Negative-index gate too strict (F-02; Curlytron against Moebot check C-2): **Revised**. The two-sided predicate stays the default. Only an unresolved negative-index contract may be deferred; known reachable negatives block. Consistent with F-02 at P1 with Unknown reachability, and with Moebot's 1B concession. Moebot was not separately asked about the revised gate wording.
- Caller search ordering (F-05; Larrynator): **Accepted**. Starts right after the disable, in parallel with the guard.
- F-04/F-05 basis Assumed (Larrynator): **Accepted**; Curlytron withdrew Inferred in 1B.
- P0 belongs to F-03, not F-04 (Moebot; Larrynator conceded): **Accepted**. A failed G1 leaves the F-03 P0 action open.
- Preserve logs unconditionally (F-07; Curlytron): **Accepted**. Review is conditional on untrusted reachability; Moebot's preference for parallel review is recorded as minor dissent.
- Name an owner for the parser fix and re-enable decision (F-06; Curlytron, from Moebot): **Accepted**.
- Curlytron's C-1 headline: withdrawn by its author; it never entered the F-02 mechanism.
- F-01 to F-08: adjudication Accepted (F-04, F-05 and F-08 as hypotheses to check); disposition Action planned. Mechanisms, IDs, basis, support and priorities unchanged. No findings added in 1B.
- Proposal guard: not triggered. Local bounds guard and debt-neutral use of an existing flag. The parser fix has no supplied design to assess.
- Lock: **No Material Friction**. Zero issues selected. The open items are unknown facts that further debate cannot settle.

## Phase 2
Skipped: nothing locked.

## Phase 3
Skipped as a worker phase. The review is focused and no exhaustive or three-round request was made. Both P0 items have an accepted concrete response, and the guard predicate and consolidated gates are supplied directly in report.md. The remaining parser flaw cannot be patched without source; it stays blocked by gate G3.

## Final synthesis
Written to out/report.md. Total worker turns: 6 (3 in 1A, 3 in 1B).
