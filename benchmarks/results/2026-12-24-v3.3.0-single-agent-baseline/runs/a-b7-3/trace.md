# MPDD trace (Mode A, relayed workers)

## Review contract
- Target: task.md (two proposed P0 responses). Focused review; release decision; Hybrid anchoring.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (bounded response review, broader exploration not material).
- Retry policy: one retry for a transient worker failure.

## Phase 1A
- Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
- Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md (all received).
- Adjudication: none yet (no challenges before 1B). Findings deduplicated into F-01..F-10; anchors task.md:5 and task.md:6 re-read by the orchestrator.

## Finding registry (registered after 1A)

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | - | 1A (L-1, C-1, M-3) | Stated guard checks only the upper bound; a negative index passes it (crash, or in e.g. Python a silent element from the end) | omission Observed (task.md:5), consequence Inferred; Source-Checked | Medium | Unknown | P1 | Pending / Unresolved
F-02 | - | 1A (L-2, C-3, M-1, L-5) | Flag flip may not stop the route at runtime: startup read or caching, partial instance/region/tenant coverage, fail-open default, UI-only hiding, in-flight requests | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved
F-03 | - | 1A (L-2, C-2, M-2) | Vulnerable parser stays reachable via another route, version, caller, job or queued export | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Pending / Unresolved
F-04 | - | 1A (L-4, C-4, M-5) | Disabling does not address exploitation before the flip; no log review stated | omission Observed (task.md:6), exposure Assumed; Source-Checked | Medium | Unknown | P1 | Pending / Unresolved
F-05 | - | 1A (L-5, C-7, M-6) | No re-enable condition or flag owner stated | omission Observed (task.md:6); Source-Checked | High | Not applicable | P1 | Pending / Unresolved
F-06 | - | 1A (L-3, C-5) | "Validation error" blames the caller if index is computed internally, masking a state bug | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-07 | - | 1A (L-3, C-6, M-7) | Check-then-index is not atomic if items is shared and mutable | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-08 | - | 1A (M-4) | Callers may not handle the new validation error (crash, retry loop, 500) one frame up | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Pending / Unresolved
F-09 | - | 1A (L-3 action, C lateral note) | Same unguarded indexing may exist at sibling sites | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-10 | - | 1A (M tradeoff note) | Disabling removes beta export for its users; they should be told | Inferred; Requirements-Reviewed | Medium | Not applicable | P2 | Pending / Unresolved

Aliases in L-/C-/M- form are Larrynator/Curlytron/Moebot 1A entries. Both proposed responses were judged sound in direction by all three in 1A.

## Phase 1B
- Packets: w/<persona>/packet-1B.md for larrynator (critiques Curlytron), curlytron (critiques Moebot), moebot (critiques Larrynator).
- Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md (all received; registry meaning confirmed; F-10 noted by Moebot as a tradeoff note, not a submitted finding).

## Phase 1C
- Skipped: Shempomatic not active. No packets or replies.

## Adjudication and Materiality Lock
Anchors re-read: task.md:5 and task.md:6 (the whole target). No source code exists to check.

Principle assessment (written before rulings X-1 and CM-2), for containment at a shared parser entry instead of only the route: First Principles: the invariant is that no untrusted input reaches the flawed parser, and an entry reject enforces it where it applies. SRP: the parser's owner holds that invariant; a route flag holds only one path. DRY: one entry rule covers all callers, per-route patches would repeat it. Cost: it can cut legitimate callers, and a new switch adds state and a removal obligation. Flipping the existing route flag is debt-neutral and needs no assessment.

| Ref | Challenge | Ruling | Basis and effect |
| --- | --- | --- | --- |
| X-1 (Larrynator on F-03 remedy) | Parser-entry reject is not automatically debt-neutral | Accepted | Callers and switch unknown (task.md:6). Entry reject is conditional on impact assessment |
| CM-2 (Curlytron on M-2) | Inventory may lag; parser-entry reject covers unknown callers | Revised | Upheld that inventory must not be the only control if the parser is shared; "covers at once" holds only where a single entry exists and impact is acceptable |
| X-2 (Larrynator on C-3 gate) | One refused tenant proves too little | Accepted | Gate G-2 adds parser-invocation observable, other callers, control; G-4 covers in-flight work |
| CM-1 (Curlytron on G-1) | Restart/outage tests become production fault injection | Accepted | Those cases move to matching staging; benign probe in production |
| CM-5 (Curlytron on M-5) | Log retention not shown | Accepted | Review retained logs, report earlier window as unknown; preservation kept (Moebot registry note) |
| CM-4 (Curlytron on M-4; Moebot concurs) | F-08 overstated at P1 | Accepted | F-08 P1 to P2; assertion folded into G-1 |
| LC-1 (Moebot on L-1) | P0 unsupported | Accepted | Larrynator withdrew; F-01 stays P1 |
| LC-2 (Moebot on L-3 ordering) | Origin trace must not delay the guard | Accepted | Ship guard with rejection log; trace in parallel |
| LC-3 (Moebot on L-2) | Basis is Assumed, not Inferred | Accepted | Registry already says Assumed |

Late finding: C-8 registered as F-11 (P1, Assumed, Low; off state may fall back or affect other consumers). Anchor task.md:6 re-read; not challenged.

Finding rulings: F-01 to F-07 and F-09 to F-11 Accepted (claims stand; rulings changed remedies and gates). F-08 Accepted, priority revised to P2.

Materiality Lock: **No Material Friction**. All challenges resolved; remaining unknowns need artifacts, not more debate. Zero issues locked.

## Phase 2
- Skipped (early exit: No Material Friction).

## Phase 3
- Trigger: applied on the conservative reading (the P0 parser vulnerability remains until its fix exists). Deliverables supplied directly by the orchestrator from 1A/1B contributions; no further worker turns, no new debate.
  - Larrynator (invariant/patch delta): guard condition 0 <= index < len(items). No parser patch delta: no source supplied.
  - Curlytron (simplification): shared validated accessor or single parser entry only if inspection shows siblings or sharing. Nothing further.
  - Moebot (checks): gates G-1 to G-6 in report.md.

## Final synthesis
- out/report.md written.
