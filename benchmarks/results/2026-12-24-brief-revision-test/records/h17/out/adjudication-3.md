# Rulings on challenges raised after the lock (phase 3)
Orchestrator re-read task.md:7-12 and 16-25 for these. All remedies remain Proposed.
R1. moebot: account+source keys let someone behind a clinic's own address delay a colleague. ACCEPTED. With browser marks a marked browser is counted apart; without them the owner accepts a delay no longer than the ceiling, and refused attempts must not extend it.
R2. larrynator: no refusing account-wide budget in the first build unless the owner requires a numeric bound. Kept as DISSENT to B1. What settles it: whether clinic browsers keep a mark, and whether the owner requires a per-account guess bound.
R3. larrynator: an example budget of 100 is below what one source can do. ACCEPTED. Proposed schedule gives 5 + 4 + 95 = 104 failures from one source on day one (about 96 a day after). Orchestrator correction: at 300, three persistent sources exceed it on day one (312) but not at the steady rate (288); four do.
R4. larrynator rule 4 wording (refusal text same as wrong-password text) conflicts with B1 (refusal carries a retry time). REVISED: a refusal shows a retry time and is identical for right, wrong and unknown; unknown addresses follow the same counting. It need not equal the ordinary wrong-password text.
R5. curlytron: assisted recovery issues the same kind of token for in-person use. ACCEPTED with residual: the person in the named role can see a token and could misuse it; contained only by log and owner notice. Same effects as larrynator's one-time credential.
R6. curlytron and moebot: at most one unsent reset mail per account; drop expired mail. ACCEPTED. It bounds backlog, not capacity.
R7. moebot: rollback must not restore rule 4 or the three-per-day stop. ACCEPTED.
R8. Orchestrator check of moebot's trace: guessing one try per account (F-06) was left untested. Added alert thresholds to gate A1 and release cell S13. F-11 and F-15 (P2) stay without a release case; F-11 is held by A2, F-15 blocks nothing.
