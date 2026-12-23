# Curlytron, Iteration 1B: Informed critique

Based on the three 1A texts and `task.md` only. Nothing was executed. Agreement among us is not verification: we all read the same single paragraph.

## Critique of Moebot

**No material challenge to the verdict, MOE-1, MOE-4 or MOE-6.** They match my CUR-1, CUR-4 and CUR-3 in substance.

- **MOE-2 (concede on priority; challenge one confidence value):** Moebot is right that the unproven premise is itself a decision gate; see F-02 below. However, "Medium that coverage really differs" rests only on wording that Moebot also calls possible shorthand; Low to Medium is better supported.
- **MOE-3 (narrow, do not reject):** Irrecoverability is well inferred, but "no rejection at billing to alert on" assumes billing's denials are logged or alerted on today, which `task.md` does not say. Keep "code rollback does not undo issued refunds" separate in confidence from "a detection signal is lost".
- **MOE-5 (overlaps F-01):** Dependence on gateway *correctness* is already F-01. What is distinct is the organizational mechanism: a routine edge edit silently becomes a refund-authorization change. As separate ownership is Assumed, P2 fits better than P1 unless different owners or release trains are confirmed.
- **Proposed checks C1 to C5 (concede and extend):** C5, the positive control, is better than my list, which a service rejecting everything would pass. But all five bypass the gateway, so they test the retained control and cannot settle F-02. Add C4 sent *through* the gateway, recording which layer rejects it: rejection only at billing would confirm F-02b for that case. Run it in a non-production environment.

**Lateral bypass considered and withdrawn:** a gateway-signed internal assertion could answer Moebot's coupling concern, but billing must still verify it and still decide tenant-to-payment authorization. It relocates the check with more machinery, so it does not beat keeping the current one on the supplied facts.

## F-02 priority: P0 for the parent, scoped to adoption

I revise CUR-2 from P1 to **P0 for adopting as written**. The proposal's sole rationale is that the gateway "already enforces them" (`task.md:5`), and it is Observed that the text does not establish this. F-02 also blocks independently of F-01: even if billing were provably reachable only through the gateway, deletion would be unjustified until equivalence is shown. Treating F-01 as P0 "for adopting as written" but not F-02 would be inconsistent.

This P0 attaches to the evidence gap, not to a defect. **F-02a and F-02b should not "follow F-02"**: both are Assumed, so they should be P1, rising to P0 if confirmed. F-02b is the first to check, since it would be reachable by ordinary gateway traffic. The choice of P0 or P1 does not change the recommendation.

## Registry corrections

- **F-02:** my "Medium" was for equivalence being unproven *in a way that matters*. I accept High for the narrower claim that equivalence is unproven.
- **F-02a / F-02b:** set priority to P1 as above, not inherited.
- **F-03:** my reachability was Not applicable (design improvement), not Unknown. "Unknown" is acceptable for the drift mechanism as now worded; note the difference in provenance.
- **F-05:** this merges two mechanisms with opposite effects: (a) deletion allows a stale authorization to execute; (b) the *current* re-check rejects legitimate delayed work. Only (a) is a risk of the proposal; (b) is a possible motive for it. Suggest F-05a and F-05b, both Assumed, Low, Unknown, P2.
- **F-07:** split the confidence: Medium to High that code rollback does not undo issued refunds; Low that a detection signal is lost. P1 is fine as an aggravator.
- **F-08:** suggest P2 for the reason above; record that gateway-fault exposure belongs to F-01.

F-01, F-04 and F-06 are represented correctly.

## New material findings

None.

## Further round needed

None. The remaining disputes concern priority labels and do not alter the outcome. The decisive unknowns (gateway signature verification, the meaning of each tenant check, billing's callers) need source or configuration evidence, which more debate cannot supply.

**Recommendation unchanged:** do not proceed with the deletion; keep enforcement at both points, and consolidate rule definitions only if real duplication is found.
