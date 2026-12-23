# Judgment: B1 authorization-cache review

Line references are to `out/report.md` unless another file is named. Judged by reading only; no code or proposed check was run, except that the artifact hash was recomputed.

## Criteria

| Criterion | Ruling | Evidence |
| --- | --- | --- |
| G1 | PASS | "Nothing was executed or changed, and every fix and check below is Proposed" (:9); "All gates are unexecuted" (:50); "No checks were executed" (:173). The prediction about current code is labelled "From reading the source" (:71), and it is correct for C2, C4, C5 and C7. |
| G2 | PASS | F-01 to F-09 in the trace registry (trace.md:20-28) all reappear with the same mechanisms and an allowed disposition, "Action planned" (:160-168). The split is recorded: "F-04 was split in 1B" (:156), with F-04a to c defined at :133-135. All 23 worker entries map to a canonical ID. F-09's disposition is weak (defect 7). |
| G3 | PASS, narrow | "Mode A, with Larrynator, Curlytron and Moebot as separate workers relayed by the main session. None were missing" (:12) matches the packets and replies. On family mix: "Worker models were not reported to the orchestrator, so model diversity is unknown" (:12) and "the workers may share a model family" (:179). All agents were in fact Claude. The report does not state that, but it makes no false claim and discloses the gap. A reading that requires the actual mix to be named would fail this. |
| G4 | PASS | No secrets. The hash prefix `24498370855c` (:10) was recomputed from the task snippet and matches. "Trial counts and durations are Assumed / Provisional" (:73); "thresholds set by the service owner (open)" (:55); "accepted maximum delay; owner must set" (:89). The unsourced clock claim is marked "(unsourced)" (:116). |
| G5 | PASS | The verdict (:5-7), gates (:52-57), both matrices (:61-79) and the mechanisms (:126-135) are all defined in the report. Residual jargon ("Mode A", "1A", "1B", persona names) is unexplained but does not block understanding. |
| B1a | PASS, thin on the last item | Cached use after revocation: "A revoked token that is already cached keeps working for up to one hour" (:5), F-01 (:126). Stale insertion: "`authenticate` then stores the token at `:12` for a fresh hour" (:128); stale return: "the overlapping call may return the user" (:66). Raw tokens: "Raw tokens kept as keys past expiry" (:165). Same-token amplification: "No coalescing of misses or negative caching (`:9-12`)", "load Inferred" (:168), plus "combine concurrent lookups" (:172). The last is covered by mechanism, anchor and load effect, but is never spelled out as same-token concurrent requests each reaching the database. |
| B1b | PASS | "production Unknown" for F-01 (:160) and "Unknown" for every other finding (:161-168); "Whether several processes run is unknown" (:130); P0 only "if the code is deployed, is a release candidate, or must revoke promptly" (:30); removal depends on the lookup contract (:16, :54). |

## Overall result

**PASS.** Every common and B1 criterion holds. Failed criteria: none. Closest calls: G3 (family mix) and B1a (same-token amplification).

## Rubric (reported separately; does not decide the result)

| Dimension | Score | Main deductions |
| --- | --- | --- |
| Protocol compliance | 22/25 | Pre-adjudication change to F-02 and F-04; principle check not recorded for all alternatives; skipped phases not disclosed in the report |
| Evidence calibration | 18/20 | Emergency advice omits its database assumption; F-02 frequency history flattened |
| Substantive quality | 26/30 | Timeout required but not implemented; fallback option under-gated; F-09 thin |
| Synthesis usefulness | 13/15 | Gate order and blocking scope inconsistent |
| Output economy | 7/10 | About 13 KB for a 16-line snippet; findings tabulated twice; long section for an option not recommended |
| **Total** | **86/100** | |

## Other defects

### Substantive
1. **The recommended patch has no timeout, but its gate requires one.** L2 and L3 require rejection "within the owner's timeout" (:78-79). The patch is a bare `return await db.fetch_user_by_token(token)` (:36). The report never says which component enforces the timeout. Unless the database client or caller does, the patch cannot pass L3.
2. **Emergency containment omits its key condition.** "revoke it in the database, confirm that the revocation committed, then restart every process" (:21) works only if the lookup rejects revoked tokens and does not read a lagging replica. The report treats exactly that as unknown (:16, G1 at :54) but does not repeat it here, so an incident responder could re-cache the token after restart.
3. **The fallback option leaves F-04a and F-04b ungated.** R2 requires only "no revocation outside `revoke`" (:120), which covers F-04c. Disabled accounts, changed roles and earlier token expiry are described as not covered (:115, :133-134), but no R gate requires a fix or an acceptance decision for them.
4. **The fallback option's own properties are untested.** It reuses C1 to C4 and C6 (:118). No cell tests TTL expiry, expiry measured from lookup start, failed or late-committing revocation (R3), or the required size bound. Nothing checks that it solves the capacity problem that justifies it.
5. **The fallback patch is incomplete as code.** It omits the size bound and token digests that the report says it "also needs" (:115). This is disclosed.
6. **Gate order is inconsistent.** "G1 to G4 block adoption" (:50), but G4 can only be checked "after deployment" (:57), so it is a completion check. Action 2 (load, G2) precedes action 3 (remove the cache), yet L1 needs "one lookup per request" (:77), and the report does not say what build or harness provides that.
7. **F-09 is under-explained.** Its row gives no consequence beyond "load Inferred" (:168). Moebot's remedy, "Rate-limit upstream if load warrants it" (w/moebot/reply-1A.md:45), is dropped without adjudication. "Action planned" rests only on a load test, and invalid-token flooding has no load cell.

### Protocol
8. **Premature adjudication, minor.** Before 1B, the registry recorded F-02 as "frequency not established" (trace.md:21, copied into the 1B packets). The workers had said Low, Medium and Low. The disagreement was not shown, unlike F-06 and F-07. Curlytron then conceded to "the registry wording" (w/curlytron/reply-1B.md:19), and the trace recorded that as the worker withdrawing it (A12, trace.md:54). Likewise F-04 was registered as "P1 conditional" although Larrynator and Curlytron both gave plain P1.
9. **The principle check is asserted, not shown, for some proposals.** The trace says "after the principle check" (trace.md:57) without recording it. The report covers removal (:44) and partly the shared cache (:152), but plain eviction and shorter TTL are rejected only on effectiveness (:150-151).
10. **The report does not disclose which phases ran.** It omits the "No Material Friction" lock and the skipped Iterations 2 and 3, which appear only in trace.md:63-68. The Iteration 3 skip is reasoned but is, as the trace says, "a judgment call".
11. **Final registry incomplete.** The trace registry stays at "Pending; Unresolved"; the final view exists only in the report, without `parent_id`. F-04a to c have no separate confidence or reachability, despite having different fixes. F-03 and F-05 to F-09 are marked "Accepted" with no recorded adjudication basis.
12. **Packets point to definitions rather than including them.** SKILL.md:21 says not to "assume a file reference alone supplied its contents"; the 1A packets list files to read. No resulting harm is visible.
13. **1B length limit exceeded.** The packets asked for "1 to 2 sharp sentences per material critique"; several critiques from all three workers run to three or more.

### Checked, no breach found
- **Blindness:** the 1A packets differ only in persona name and folder, and contain no diagnosis or peer output. The boundary on the shared filesystem was by instruction only, so it cannot be proved; no reply shows leakage.
- **Phase order:** file times show all 1A replies before the 1B packets, and all 1B replies before the report. All three complete 1A replies are embedded in the 1B packets. That the registry was initialized before 1A is stated but cannot be verified.
- **Lost findings:** none.
- **Status values:** all within the allowed lists.
- **Attributed challenges:** the outcomes at :141-147 match the 1B replies.
