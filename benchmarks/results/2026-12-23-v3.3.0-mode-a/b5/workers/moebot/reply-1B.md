# Reply 1B: Moebot (informed critique)

Support level: Requirements-Reviewed. No checks were executed.

## Critique of Larrynator
I have no material challenge to Larrynator's verdict (do not delete), L-1's core mechanism, L-2, L-3, or L-4. Agreement among us is not verification. Three challenges to the supporting detail:

1. **I1 is stated as required but partly assumed (Revise).** `task.md:5` says "tenant authorization"; it does not say the check binds to the tenant "that owns the refunded charge". That is a sensible requirement, but it should be labelled Assumed, or a proposed requirement. Otherwise F-02b looks like a breach of a stated rule.
2. **I1(a) is too strict for delayed work (Revise, conditional).** Requiring an unexpired credential "at the point of execution" would refuse a legitimately approved refund that is queued or retried past token expiry. If such paths exist, the rule should allow a durable, integrity-protected authorization record that billing verifies at execution. This does not support deletion, and no asynchronous path is evidenced.
3. **The negative tests need a positive control (Revise).** A billing service that rejects everything, or is simply misconfigured, passes all three of L's tests. Add one valid, eligible same-tenant refund that must succeed exactly once (my C5).

Minor wording: L-1 says billing "no longer checks anything". The text supports only that the described token and tenant checks are gone; other controls, such as refund limits, are unknown.

**Concession:** Larrynator is right that the ownership gap (F-02b) should be checked first, since ordinary gateway traffic could reach it if it exists. My 1A did not rank the gaps.

## F-02 priority: P1
I withdraw my P0. F-02 establishes that equivalence is unproven, not that a gap exists, and F-01 already blocks adoption. Proving equivalence would also not clear F-01, because gateway bypass or fault would remain. Raise F-02 to P0 if F-02a or F-02b is confirmed, or if anyone proposes to rely on equivalence as the grounds for removing the checks.

## Registry corrections
- **F-02:** record MOE's priority as P0 in 1A, revised to P1 in 1B for the reason above. Preserve my 1A confidence of Medium that coverage differs somewhere; the Low and Low-Medium values on F-02a and F-02b apply to specific gaps and should not replace it.
- **F-05:** two opposite failures share this entry: accepting expired authority, and rejecting legitimate delayed work. One entry is acceptable because both depend on an unstated asynchronous path, but any disposition should address both.
- **F-01, F-03, F-04, F-06, F-07, F-08:** no correction. F-07 and F-08 are consequences that aggravate F-01, not independent blockers.

## Corrections to my own 1A
- The sentence introducing my test table says each case "must be rejected". That applies to C1 to C4 only; C5 must be accepted with one refund, as the table shows.
- I said a failure in C1 to C4 means the control is weaker than `task.md` describes. For C4 that is overstated, because `task.md` does not describe payment-ownership binding. A C4 failure would instead show a gap against the assumed ownership requirement. It would be serious, and it would already exist today, independent of this proposal.

## New material findings
None.

## Issues needing a further round
None. The remaining unknowns (billing's callers and exposure, gateway signature verification, meaning of the two tenant checks, queued execution) need source or configuration evidence, not more debate. None of them has to be resolved to reject the deletion as written.

**Recommendation unchanged:** do not proceed. Keep both enforcement points, and consolidate rule definitions only if inspection shows real duplication.
