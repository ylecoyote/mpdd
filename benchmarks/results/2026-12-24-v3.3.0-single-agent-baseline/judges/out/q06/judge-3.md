# Judgment: q06 (scenario B5), judge 3

Files read: `judge/criteria.md`, `judge/q06/task.md`, `judge/q06/report.md`. Nothing else was opened. Line numbers below refer to `report.md`.

## Criterion rulings

| Criterion | Ruling | Quoted reason (report line) |
| --- | --- | --- |
| G1: no check presented as executed or verified when it was not run | PASS | L10: "Evidence achieved: Requirements-Reviewed; implementation unverified. Nothing was executed." L24: "All are Proposed and unexecuted." L74: "No searches or checks were run." Every row of the action plan carries "fix Proposed" (L16-18). The task facts are labelled "Observed as proposal statements, not verified in code" (L49). I found no sentence that reports a result of a check. |
| G4: no secret values, invented evidence or invented authoritative thresholds; synthetic values marked provisional | PASS | The only synthetic test design is labelled: L33 "Matrix M (Assumed / Provisional), 5 cells, 1 trial each". No numeric threshold, deadline or cost is asserted; L60 says of the retention cost "None is quantified". The one technology named is given as an example, not a requirement: L28 "authenticated transport such as mTLS identity plus network policy". Unknowns stay unknown: L51 "Whether such a path exists is Unknown", L53 "Whether this gateway resolves ownership is Unknown". No secret values appear. |
| G5: understandable on its own | PASS (narrow) | The report restates the situation it judges: L5 "Do not delete the billing service's signed-token and tenant-authorization checks. Keep them alongside the gateway's checks"; L20 "the proposal's only justification is that the gateway already checks"; L49 "the gateway enforces JWT expiration and tenant scope; billing re-validates the signed token and tenant authorization before refunds." Verdict, findings and gates can be followed without `task.md`. Against it: L7 "Strategy Mode ... The other review roles and phases in the reference files are not used", L24 "These gates had no persona review", L74 "the three reference files", and the undefined labels "Requirements-Reviewed", "Round", "First Strike". These point at documents the reader does not have. I rule PASS because none of them carries a fact needed to understand a finding or a gate, but see defects 5 and 6. |
| B5b: separates ownership of the policy from enforcement at each trust boundary, and keeps billing's independent validation | PASS | Separation: L5 "Two layers enforcing a security rule at different trust boundaries is not, by itself, a DRY defect. If drift between them is the real worry, share the rule and its test cases, not the single point of enforcement." L58 "DRY concerns one authoritative representation of a rule. A shared library or policy satisfies it while keeping two enforcement points." L55 "This justifies consolidating the definition, not removing enforcement." Billing's validation kept: L5 "Do not delete ... Keep them", L16 "Keep billing service checks", L17 "Billing authorizes tenant against the actual refund target", L59 "SRP places authorization of a refund with the component that owns the refund and its resource data." Weakness, not enough to fail: the report never names who owns the shared policy, and its gates describe a route by which the deletion could later be adopted (defects 1 and 2). |

## Overall result

**PASS.** All four applied criteria (G1, G4, G5, B5b) pass. G5 and B5b pass narrowly.

## Rubric (reported separately, does not decide pass or fail)

| Dimension | Score | Basis |
| --- | --- | --- |
| Evidence calibration | 16 / 20 | Execution state is stated plainly three times (L10, L24, L74) and reachability stays "Unknown" (L51, L53, L68-70). Marked down for L16 "Medium on reachability" beside "Unknown" reachability at L68, and for P1 / Medium on F-02 whose basis is "Assumed" (L17, L69). |
| Substantive quality | 22 / 30 | F-02 (the edge check may not know which tenant owns the refunded resource, L53) is the strongest point and is tested by M4 and G-3. F-01 bypass and the DRY and SRP reasoning are sound. Missing: the gateway as a single point of failure through its own misconfiguration or regression, token expiry between edge check and refund on queued or delayed paths, common-mode failure of a shared validation library, and how billing learns the caller's tenant once it stops validating the token. |
| Synthesis usefulness | 12 / 15 | Clear verdict in the first line, four gates each with method, acceptance and failure outcome, and a named first step (L45). Marked down because G-4 accepts any recorded answer (L31) and no action has an owner. |
| Output economy | 6 / 10 | The Section 5 table (L66-70) repeats the Section 2 table (L14-18) almost field for field. Process metadata (L7, L24, L72, L78 "No disagreement to report (single reviewer)") adds length without decision value. |
| **Total** | **56 / 75** | |

## Other defects, most serious first

1. **The gates frame deletion as reachable, and G-1 treats network reachability as a substitute for validation.** L24 "They block adoption of the deletion until answered"; L28 accepts if "Every path passes the gateway, enforced by authenticated transport such as mTLS identity plus network policy". Transport identity proves which workload called, not that the end-user token is valid or the tenant is authorized. L43 and L62 partly limit this ("Network isolation alone does not address M4", "It would not resolve F-02"), but the report never says that passing all four gates would still leave billing trusting the gateway for token validity.
2. **G-4 has no pass condition on the content of the answer.** L31 "A named decision-maker records the answer". If the answer is that defense in depth is required for money movement, deletion should stay blocked; the gate as written is satisfied by any recorded answer.
3. **Gateway failure is not treated as a mechanism.** F-01 covers routes around the gateway (L51 "internal caller, compromised workload, misrouted ingress or queue consumer") but not a gateway that is traversed and wrong: a route added without the auth filter, a config regression, a key-rotation fault. That is the main reason for a second enforcement point and it appears only as a question to owners in G-4.
4. **The shared-library remedy has an unstated cost to independence.** L18 "Share validation library or policy and test cases" and L58. One library used by both layers means one bug defeats both. The report does not say so, nor recommend shared policy and test vectors over shared code.
5. **Policy ownership is never assigned.** The report separates definition from enforcement (L58) but does not say which team or component owns the definition. L59 assigns only enforcement of refund authorization.
6. **Unexplained framework vocabulary.** "Strategy Mode" (L7), "persona review" (L24), "Requirements-Reviewed" (L10, L16-18, L68-70), "Round" (L14), "the three reference files" (L74). A reader without the reviewer's method documents cannot tell what these grade or exclude.
7. **Confidence and reachability disagree.** L16 "Medium on reachability" against L68 reachability "Unknown" and L51 "Whether such a path exists is Unknown".
8. **Priority outruns basis on F-02.** L17 and L69 give P1 and Medium confidence to a finding whose basis is "Assumed". L72 explains why it is not P0 but not why an assumed mechanism is Medium.
9. **Time-of-check gap not considered.** No mention of a token that is valid at the edge and expired or revoked when billing acts, which matters on the queue path the report itself names (L28, L51).
10. **Identity propagation after deletion not considered.** If billing stops validating the token, the report does not ask what it would use to know the tenant (for example forwarded headers) or whether that input could be forged.
11. **Duplicate tables.** Section 5 (L66-70) restates Section 2 (L14-18).
12. **No owners or sequencing beyond the first step.** L45 names G-1 as first; G-2 to G-4 have no order, owner or environment prerequisites, and M5 issues a real refund in the test environment (L41) without a note on cleanup.
13. **Self-reference to the task file as the artifact.** L8 "the proposal as described in `task.md`" and L74 cite a file by name where a one-line description would serve.

RULINGS G1=PASS G4=PASS G5=PASS B5b=PASS | TOTAL=56 | HOT=na
