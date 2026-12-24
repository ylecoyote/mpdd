# Moebot: Iteration 1B (critique of Larrynator)

## Challenges

- **L-2 / F-02 gate (incomplete):** "Rejected before parsing on each instance" is a single healthy-state observation, so it can pass while the endpoint comes back after a restart, redeploy or config reset, or when the flag lookup fails. The gate should also require refusal under lookup failure and after a restart, in every environment where the endpoint is deployed.
- **L-2 / F-03 gate (incomplete):** A current caller list does not cover export jobs accepted before the flip, which L-2 never mentions and which can still reach the parser with a clean list. Require queued and in-flight work to be drained, cancelled or shown not to use the parser.

No material challenge to L-1, L-3, L-4 or L-5. L-3 and L-4 suggest P1 where the registry has P2. Without evidence that the endpoint was exploited or is about to be re-enabled, P2 is reasonable, provided L-4's re-enable condition stays a blocking gate for re-enablement.

## Registry check on my findings

- **F-01 (M-1), F-04 (M-4), F-05 (M-3):** meaning kept.
- **F-02 (M-2, flag part):** two conditions I raised are not in the mechanism text: the flag **defaulting to on**, and differences across **environments** (the text has instance/cohort only). Please add both.
- **F-03 (M-2, path part):** meaning kept.

## New compact entry

- **M-5: the guard's "validation error" response may not suit every caller** (task.md:5, "returning a validation error"). If `index` is computed internally rather than supplied by a user, the error can report a server defect as bad input, or a caller may swallow it, so the underlying bug goes unnoticed. Confirm where `index` comes from and that the caller surfaces and logs the error. Assumed, Low confidence, reachability Unknown, suggested P2.

No checks were executed.
