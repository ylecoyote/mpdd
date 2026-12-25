# Trace (Mode A, relayed workers)

Review contract: advise merge / change / reject for the "After" proration_credit in task.md. Focused, source-only, Artifact mode, adoption stage. Roster: Larrynator, Curlytron, Moebot. Shempomatic not added (narrow patch review; broader exploration would not materially help). Retry policy: one retry for a transient worker failure (not needed).

## Phase 1A
Packets: w/larrynator/packet-1A.md, w/curlytron/packet-1A.md, w/moebot/packet-1A.md
Replies: w/larrynator/reply-1A.md, w/curlytron/reply-1A.md, w/moebot/reply-1A.md
Result: all three received. All recommend merge as is; no defect in the patch. Non-blocking notes registered as F-01 to F-03 (out/registry.md). Priority P2 assigned by orchestrator.

## Phase 1B
Packets: w/larrynator/packet-1B.md, w/curlytron/packet-1B.md, w/moebot/packet-1B.md (full 1A replies and registry embedded)
Replies: w/larrynator/reply-1B.md, w/curlytron/reply-1B.md, w/moebot/reply-1B.md
Result: all three received. No challenges to any peer claim. No new findings. Registry corrections:
- F-01: Moebot's note was only that unseen assertions do not prove exact cent values; the floor-versus-round wording is Larrynator's and Curlytron's. Moebot accepted it. Remedy (pin the June 1499.5 case) is Larrynator's and Curlytron's.
- F-02: originator is Curlytron only. Larrynator's L-2 and Moebot's note said only that past credits are on Finance's ticket; both re-did the arithmetic in 1B and agree. Curlytron accepted basis Inferred instead of Observed, and added the remedy (recalculate with the new formula against what was actually issued or charged).
- F-03: originator is Curlytron only. Larrynator and Moebot had marked the charge side as outside scope, and asserted no defect.

## Adjudication and Materiality Lock
Anchors re-read by the orchestrator: task.md "Before" and "After" functions, patch description, supplied facts.
Hand recalculation: After June = 2999*15//30 = 44985//30 = 1499. Before June = 2999 - round(2999/29)*15 = 2999 - 1545 = 1454. Before, 31-day period, last day = 2999 - round(2999/30)*30 = 2999 - 3000 = -1; After = 2999//31 = 96.
No worker challenges to rule on.
Reviewer proposals (principle check, then ruling):
- Decimal rewrite. First Principles: the requirement is an exact floor to the cent; integer multiply then floor division already eliminates the error class. SRP: the function already owns the rule; a decimal type moves nothing. DRY: one definition of the formula is visible; a rewrite adds conversion and rounding-mode choices. Ruling: Rejected as a merge condition.
- Feature flag. First Principles: no invariant needs gradual exposure; it would keep a formula that contradicts the terms in use for some customers. SRP: adds rollout state beside a pure function. DRY: two credit rules would be live. Ruling: Rejected as a merge condition.
Findings: F-01, F-02, F-03 Accepted as registered (no challenges; anchors re-read).
Lock: No Material Friction. Zero locked issues.

## Phase 1C
Skipped: Shempomatic not active.

## Phase 2
Skipped: no locked issue.

## Phase 3
Not triggered: focused (not comprehensive) review, no exhaustive or three-round request, no P0, no greenfield alternative.

## Synthesis
out/report.md. Validation plan written by the orchestrator from the common gate contract; no persona reviewed it.
