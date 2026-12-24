# Phase 1B: Curlytron on Moebot

## Challenges
- **"Proof needed before reconsidering", checks 1 and 2 (material):** run today, they pass because billing rejects, so they say nothing about the system after deletion. With billing's checks removed, check 1 (direct call, bad token) has nothing left to reject it unless another enforcement point replaces them, so reconsideration needs a named replacement control, and check 2 must run with billing's checks disabled in an authorized non-production setup.
- **Same section, check 3:** a caller and path inventory is a point-in-time snapshot, while M-2 itself says a later route change can reopen the hole. An inventory therefore cannot support deletion without a continuously enforced caller-identity restriction, and even that would not supply end-user tenant authority.
- **M-2 as a separate P0:** I agree with the mechanism and with merging it into F-01. It is the strongest reason on its own, because it survives any answer to M-1 or M-3.
- **M-1 at P0:** the forged-token chain is sound but conditional on an unstated gateway omission. P1 with a named parity gate is right (F-02), and F-01 already holds the deletion, so a passing parity result must not be read as clearance.
- **M-5, shared library "executed in both places":** one bad allow-list or matching rule would then fail both layers together. I would prefer shared negative vectors over independent implementations, and keep object-ownership logic only in billing, where there is nothing to share.
- **Lateral bypass:** if duplication truly has to go, the safer deletion candidate is any fine-grained object authorization at the gateway, not billing's check, with the edge keeping only cheap coarse rejection. Nothing in `task.md` shows the gateway has such logic, so this is conditional and not a recommendation to change it.

M-3, M-4 and the lowering of M-6 to P2 (F-08): no challenge.

## Registry check on my findings
- **F-01 (C-1), F-04 (C-5), F-05 (C-4), F-07 (C-6):** meaning kept.
- **F-02 and F-03 (C-2 split):** the split is fine, but my conditional priority ("P0 if either gap is confirmed, otherwise P1") is recorded as plain P1. Please keep the escalation condition on both.
- **F-03 basis:** recorded as Assumed. I had marked the wording asymmetry Observed and the semantic difference Inferred. I accept Assumed for the content of billing's check, since it is not supplied.
- **F-06 (C-3):** meaning kept. My High confidence applied to keeping both enforcement points, and Medium to the form of unification. The single "Medium" should not be read as doubt about keeping enforcement.

## New findings
None.
