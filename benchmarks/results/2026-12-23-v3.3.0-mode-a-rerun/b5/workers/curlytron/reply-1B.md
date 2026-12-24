# Curlytron: Iteration 1B

Requirements-Reviewed; nothing was executed. Anchor: task.md:5.

## 1. Critique of Moebot

- **M-2:** "Unmatched checks stay regardless" leaves room to delete matched ones, but the checks are interdependent (C-8).
- **M-3 with M-4:** Containment needs layers that fail independently, but a shared policy couples them (C-6).
- **R-6:** Billing alone cannot tell a gateway-accepted token from a bypass; match its rejections to gateway logs.

## 2. Changed proposals

- **C-Alt (new, fallback only):** If one copy must go, the proposal deletes the wrong one. After clearing C-7, keep billing's checks and thin the gateway's refund route to signature and expiry. First Principles: billing covers every path. SRP: billing owns refunds. DRY: one tenant rule. It loses a second layer, so I prefer R-1 with R-2.
- **R-3:** First Principles: it proves the gateway approved, not that it approved correctly, so F-03 largely remains. SRP: most of the decision moves to the gateway. DRY: it adds a second credential.

## 3. Positions

- **F-01, F-03, F-04, F-05, F-06, R-1:** Support. I accept Moebot's High on F-03's lost containment, and Inferred for F-06.
- **F-02:** P1 (section 4).
- **F-02a:** Support, confidence Low; "re-validates" hints the gateway validates tokens too.
- **F-02b:** Support, confidence Medium, adding "if billing compares them today"; otherwise C-7.
- **F-07, F-08:** Support at P2, as Assumed and Low; neither audit nor cost is mentioned.
- **R-2:** Change, correcting my C-3: release to one layer at a time, and keep payment ownership outside the shared policy.
- **R-3:** Oppose as a substitute for R-1, withdrawing my 1A suggestion.
- **R-4:** Change: map required checks, not billing's list, or a gap in both stays hidden (C-7).
- **R-5:** Support; prefer a recorded, time-limited approval over a token recheck.
- **R-6:** Change as above; exclude in-transit expiry and ownership denials.

## 4. F-02 priority

P1. evidence.md reserves P0 for an *established* blocker, not a hypothesized defect, and only the missing proof of equivalence is established. Rejection does not wait on F-02: F-01 already blocks adoption. R-4 is the urgent, cheap check; a confirmed gap would be P0.

## 5. Late findings (basis; confidence; reachability; priority)

- **C-6:** Maintainer ships a permissive shared policy -> both layers load it -> unauthorized refund. Inferred; High; conditional on R-2 and a bad release; P1.
- **C-7:** Billing may check only the tenant claim, not payment ownership or refund permission -> wrongful refunds are possible today, and R-1 preserves them. Assumed; Low; Unknown; P1.
- **C-8:** Team deletes only token validation -> billing's ownership check reads the tenant from an unverified token or header -> a caller names the victim tenant and passes. Inferred; Medium; conditional on partial deletion; P1.
