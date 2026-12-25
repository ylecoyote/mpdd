# Curlytron 1B

## Challenges to moebot
- **M-1, M-3, M-4:** No challenge. The arithmetic matches mine (F-01: $4,080 vs $2,450).
- **M-2 / G-1, test send (revise):** A pre-signature send of 775,000 messages of 110-140 KB is the wrong instrument: task.md gives no test audience, and using real subscribers means an extra or early newsletter. Drop it and have the Birch contract itself state that this account can send at 300,000/h (acceptance floor: at least 129,167/h) on send dates from 1 March, which is cheaper and binds for the term, unlike a one-off test.
- **G-1, failure branch (revise):** "Sign Alder after the same check" should apply only if Birch refuses or confirms less than 129,167/h. Missing a test opportunity is not a Birch failure and must not by itself move $19,560 to Alder.
- **M-5 (keep as P2, narrow use):** These absences apply equally to both offers, so they are negotiation items and must not become a signing gate. A remedy clause for the two stated requirements (6 h newsletter, 60 s account) is worth asking for, but it is not a condition of the choice.
- **M-6 (narrow):** Both options need the same three weeks, so this is a schedule action with no bearing on provider choice; task.md does not say the engineers are unavailable.

## Registry check
F-01, F-02, F-03, F-04, F-07 and F-08 keep my meaning. No change to report. The "what would change" triggers (L-3 and mine) are not registry rows; carry them into the recommendation, including the deadline trigger (under 2 h 35 min) and the unit-size trigger.

## New material findings
None.

## Final position
**Sign with Birch.** Require one light condition before signature (F-02): Birch confirms in writing, preferably as a contract term, that the 300,000/h limit is available to this account for the newsletter sends. No test send and no other gate.
- **Why a gate:** this is an adoption decision, and the 6 h deadline is the one requirement resting on a figure described only as a "limit"; the confirmation costs almost nothing against a missed send. F-02 stays P2: the gate holds signature, not the priority.
- **Why no more:** the margin is large (only 43% of the limit is needed), account latency passed in the trial for both (F-03), and the rest does not discriminate.
- **If it fails:** Birch refuses or states less than 129,167/h: sign Alder, after the same written confirmation for Alder's rate.
- F-07 (split by class, $135/month less) stays a declined option for this decision: integration effort is unknown and the task asks for one provider.
