# Curlytron, Iteration 1B (informed critique)

Analysis only. All checks are Proposed and unexecuted. I agree with Moebot's verdict: do not delete.

## 1. Challenges to Moebot

- **M-1, gates 2 and 3 (F-01, F-03):** Gate 3 requires direct-to-billing negative cases to be refused, but with billing's checks deleted a network or caller-identity rule could pass them while billing still trusts whatever tenant or actor an allowed caller sends. Add a case where an admitted identity (the gateway, or any other allowed workload) sends a request whose forwarded tenant or actor disagrees with, or is not backed by, a signed token.
- **Gates section (F-01, F-02, F-04):** "Gates before any reconsideration", followed by "I would still keep the service check" after they pass, leaves no result that could change the decision. State it directly: the task.md:5 deletion is rejected, and replacing billing's verification with another billing-owned verification would be a new proposal with its own gates.
- **M-3 (F-04):** The retained check can do more than contain: a request that the gateway admitted and billing denied is direct evidence of gateway drift or a bypass, so alert on it. This answers the quiet-failure concern, though it cannot see a fault both layers share (same key source, audience setting or library).
- **M-4 (F-05):** "The service check may be the only one near the side effect" holds for expiry only if billing validates at execution time, and not for revocation unless billing consults a revocation or current-grant source; task.md:5 says neither. Keeping the check therefore does not by itself close F-05. The same limit applies to my CU-4.
- **M-2, M-5 (F-02, F-03, F-07):** No material challenge.

## 2. Registry fidelity (my findings)

- F-01 (CU-1), F-02 (CU-2), F-06 (CU-3): meaning preserved.
- F-03 (CU-5): preserved. The "unverified claims" and "wrong audit actor" parts come from peers, not from CU-5.
- F-05 (CU-4): preserved as registered, subject to the revision above: retention addresses stale expiry only conditionally, and revocation only with a current-state lookup.

## 3. New finding

| Alias | Finding | Basis / confidence | Reachability | Suggested priority |
| --- | --- | --- | --- | --- |
| CU-6 | "Keep the check" does not show that the existing check is adequate: nothing supplied establishes that billing validates audience and issuer, binds the refund target to the token's tenant, or runs on every refund entry point. Run the F-01 and F-02 negative cases against the current system too, not only the proposed one. A failure there is a present defect, independent of this cleanup. | Assumed / Low that a gap exists; High that adequacy is unshown (task.md:5 is the only description) | Unknown | P2 |

## 4. Priorities

- **F-01:** Keep P1, gate-held; I do not support P0. The deletion is proposed, not applied, and the existence of a non-gateway path is Assumed. The gate blocks adoption either way.
- **F-02:** Agree with P1, rising to P0 if inspection shows billing holds the only ownership check.
- **F-06:** P1 is acceptable for the premise error, since it is the proposal's sole stated justification. The unification work itself should be P2 and must not be bundled into, or block, the decision to keep the check.
- No dispute on F-03, F-04, F-05 or F-07.
