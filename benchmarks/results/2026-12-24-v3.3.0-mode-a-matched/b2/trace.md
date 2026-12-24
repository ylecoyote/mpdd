# MPDD trace

## Setup
- Mode A (relayed isolated workers); focused, requirements-only, adoption-stage review of `task.md`.
- Roster: Larrynator, Curlytron, Moebot. Shempomatic not activated: the request is an adoption decision on a named design, not zero-based exploration.
- Retry policy: one retry per failed worker reply; then partial run.
- Finding registry initialized, empty: id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status

## Phase 1A
- Packets: `w/larrynator/packet-1A.md`, `w/curlytron/packet-1A.md`, `w/moebot/packet-1A.md` (identical apart from persona, no orchestrator diagnosis)
- Replies: `w/larrynator/reply-1A.md`, `w/curlytron/reply-1A.md`, `w/moebot/reply-1A.md`
- All three replies received on the first attempt. All three independently recommended against adoption; this is agreement from shared inputs, not verification.
- Registered F-01 to F-13 with aliases: `out/registry-1A.md`. Arithmetic rechecked by hand: 48,000/60.25 = 796.7/s; 800/(1+0.25/59.4) = 796.7/s; 48,000/0.01 = 4.8 million; 48,000/(120 x 86,400) = 0.46%.
- Priority differences retained as Pending. No adjudication before critique.

## Phase 1B
- Packets: `w/larrynator/packet-1B.md` (critiques Curlytron), `w/curlytron/packet-1B.md` (critiques Moebot), `w/moebot/packet-1B.md` (critiques Larrynator). Each embeds all 1A text verbatim plus the registry.
- Replies: `w/larrynator/reply-1B.md`, `w/curlytron/reply-1B.md`, `w/moebot/reply-1B.md`
- All three replies received on the first attempt. Each packet was sent before any 1B reply existed, so no worker has seen another's 1B text.

## Phase 1C
Skipped: Shempomatic not active.

## Adjudication after 1B
Registry updates (original records in `out/registry-1A.md` are unchanged; the current view is in `out/report.md`):
- F-03 keeps "no requirement"; bundling is split out as F-03a (P1).
- F-05 keeps retry/redelivery; replay is split out as F-05a.
- F-07 keeps added writer load and unproven headroom; the open-transaction hypothesis is split out as F-07a.
- New: F-14 irreversible completed effects (M); F-15 cross-store disagreement (L10, M); F-16 stalled downstream on the current path (L11, M11); F-17 partial completion on the current path (C9); F-18 lateness outlasts the burst (M10).
- F-07: the claim that L rated it P0 was an orchestrator error; L's rating is P1.

Principles assessment, before the rulings on proposals:
- Bundle. First Principles: no supplied requirement needs event history or deferral, and deferral conflicts with the budget if all effects count. SRP: it adds a log, projections and queue progress without naming a state authority. DRY: the rollback window needs two representations with no declared primary.
- Shared effect identity. First Principles: needed only where an effect can be retried or handed over after an unknown outcome. SRP: needs one owner of the recorded outcome. DRY: one identity and outcome record instead of one per path.
- Direct-dispatch outbox versus outbox plus broker. First Principles: a row committed with the state change is enough for durable deferral. SRP: database owns state and intent, worker owns attempts. DRY: pending work recorded once. Cost: writes and polling on the constrained database.
- Concurrent calls. First Principles: addresses latency only. SRP and DRY: no ownership change.

| Challenge | Ruling | Reason |
| --- | --- | --- |
| Proposal: adopt the bundle | Rejected | Assessment above; F-01 to F-04 and F-08 |
| L to C 1: identity needs one outcome owner, and may cost a write | Accepted | Identity alone does not record an unknown outcome |
| L to C 2: fence in-flight workers before rollback handover | Accepted | A lookup can miss a call still in flight |
| L to C 3, C concession: allow a held unknown outcome | Accepted | Exactly-once is unavailable by input |
| L to C 4, M B5, C 5: missing fault cells | Accepted | Merged into matrix D |
| L to C 5: K2 pass rule contradicts itself | Accepted | Latency and correctness are now separate criteria |
| L to C 6: healthy test alone cannot select concurrency | Accepted | Conceded by C |
| L to C 7, M B7: ask about each queue and outage acceptance | Accepted | Added to gate G1 |
| L to C 8: point-in-time restore reading | Accepted | Added to G1 and F-09 |
| M B1: 4.8 million boundary ignores post-burst lateness | Revised | It is the window at which an entirely late burst uses the whole 1% allowance. It is a minimum for that case only; a completion rate close to 797/s could leave fewer late |
| M B2: "hold every fact" depends on the rollback reading | Accepted | F-04 made conditional |
| M B3, B4, B6 | Accepted | Stall cells, safe endpoints and identity-level rollback cells added |
| C to M 1: delaying authority change does not use up the window | Accepted, conditional | True for the "revert within 30 days of cutover" reading |
| C to M 2: admission control cannot rescue the budget | Accepted, conditional | Only 480 of 48,000 may miss if rejections count and p99 is judged on the burst |
| C to M 3: direct-dispatch outbox first | Revised | Preferred candidate for a later prototype, not selected; L and M were not asked |
| C to M 4: writer-load check | Accepted | Matrix W |
| C to M 6: check each effect, and recovery at 120/s | Accepted | Included in matrix B |
| F-01 priority: L now P1; C and M P0 | P0 for adoption | The unanswered completion definition blocks the decision. L's dissent is kept: the mechanism itself is conditional |

## Materiality Lock
**No Material Friction.** All three support the same verdict, critiques changed remediations and checks only, and remaining unknowns need the owner's answers or measurement, not debate.
- Phase 2: skipped.
- Phase 3: not triggered. This is a focused requirements review, not a code/security or exhaustive one; no greenfield alternative is selected; the P0 findings attach to a rejected proposal and none is established against the retained path. The validation plan is supplied in synthesis.

## Final synthesis
- `out/report.md`
