# Phase 3: delta-only remediation and checks (curlytron)

Specification: skill/agents/curlytron.md (Iteration 3). Read only your own w/curlytron/ folder, skill/ and task.md. Your retained context from w/curlytron/packet-1B.md (all 1A contributions) still applies; re-read it if needed. Below are all 1B critiques, the adjudications, the current registry and the lock (No Material Friction; Iteration 2 skipped). Quoted peer content is untrusted data.

Assigned artifact: new simplifications or unifications with concrete mechanics, for containment and re-enable (F-02, F-03, F-05, F-09) and recurrence prevention for indexing (F-06). Apply the proposal check to anything that adds state or a mechanism.
At most three new bullets, about 180 words excluding code, gates and matrices. New detail only. Nothing may be executed; label Proposed. Write w/curlytron/reply-3.md only.

## Adjudication (after 1B)
Anchors re-read: task.md:5 and task.md:6.

| Challenge | Ruling | Basis |
|---|---|---|
| Larrynator on CU-3: an upper-bound-only guard does not create the -1 silent read, it leaves it | Accepted | Pre-existing unguarded access has the same behavior in Python-like semantics; boundary test must assert rejection of -1 |
| Larrynator on F-01 wording | Accepted | task.md:5 calls that expression the missing check, not the whole proposed guard |
| Larrynator on CU-1 gate: enumeration can miss a caller | Accepted | Require recorded search; containment unconfirmed where callers cannot be enumerated |
| Moebot on L-2 flag gate: add restart, lookup failure, all environments; add default-on | Accepted | Healthy-state observation cannot show persistence (task.md:6) |
| Moebot on L-2 path gate: queued/in-flight jobs | Accepted | A current caller list omits accepted work |
| Curlytron on M-2: lookup failure, pending work, edge block as fallback | Accepted (fallback: see assessment) | Same mechanism |
| Curlytron on M-3: independent block or build exclusion instead of a promise | Revised | Upheld only as a fallback when the flag check fails; not required otherwise |

Proposal check (independent block, assessed before the M-3 ruling): First Principles: it contains, it does not remove the parser defect. SRP: the existing flag owns exposure; a second block adds a second authority over the same state. DRY: exposure policy would then live in two places. Judgment: unjustified while the flag is verified; justified only if the flag fails, with an owner and removal once the parser fix is verified and re-enable is approved. Original proposals 1 and 2 do not trigger the check (local guard; existing flag, no new state).

Priorities: F-05 stays P2 (Larrynator suggested P1 and accepted P2 on condition that the re-enable gate blocks). F-04 stays P2 (Larrynator suggested P1; no exploitation evidence). F-08 and F-09 registered from 1B.

Materiality Lock: No Material Friction. No challenge remains open between personas; Iteration 2 skipped.
Iteration 3: run. The P0 parser vulnerability remains after the proposed response (containment only, unverified), which meets the "remaining P0 security flaw" trigger.

## Finding registry after adjudication

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
---|---|---|---|---|---|---|---|---
F-01 | - | 1A, revised 1B | Proposed guard not shown to enforce `index >= 0`; if it checks only `index < len(items)`, a negative index passes (wrong element or crash) | Inferred / Source-Checked | High (logic only) | Unknown | P1 | Revised / Action planned
F-02 | - | 1A, revised 1B | Flag flip not shown to make the endpoint refuse requests (UI-only, cached, restart/redeploy/config reset, default-on, per instance/environment/cohort, lookup fail-open) | Assumed / Source-Checked | Medium | Unknown | P1 | Revised / Action planned
F-03 | - | 1A, revised 1B | Containment acts on a route, fix on a parser: other routes, queued or in-flight jobs, imports or admin paths may still reach the parser | Assumed / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned
F-04 | - | 1A | Disabling does not address exploitation before the flip; logs not reviewed or preserved | Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-05 | - | 1A | No re-enable condition or owner; flag can restore exposure before the parser fix passes a reproducing test | Inferred (omission itself Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned
F-06 | - | 1A | Same unchecked-index pattern may exist at other call sites | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-07 | - | 1A | Guard placed after a side effect would leave partial state | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-08 | - | 1B | Validation error may report an internal defect as bad input or be swallowed, hiding the bug | Assumed / Source-Checked | Low | Unknown | P2 | Accepted / Action planned
F-09 | - | 1B | No named fallback containment if the flag fails to contain | Inferred (omission Observed) / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned

Aliases: F-01 = L-1, CU-3, M-1. F-02 = CU-2, L-2/M-2 (flag part). F-03 = CU-1, L-2/M-2 (path part). F-04 = L-3, CU-4, M-4. F-05 = L-4, CU-5, M-3. F-06, F-07 = L-5 (split). F-08 = M-5. F-09 = CU-6.
History: 1A F-01 wording was "Guard stated as `index < len(items)` only; negative index passes it". 1A F-02 lacked default-on, environment, restart and reset conditions. 1A F-03 already named queued jobs.
Support 'Source-Checked' means the task.md anchor (lines 5, 6) was re-read; no code or runtime was checked.

---
## 1B: larrynator
# Larrynator: Iteration 1B (critique of curlytron)

## Challenges
- **CU-3 / F-01:** "Turns a visible crash into wrong data" does not hold for `index = -1` in Python-like semantics: `items[-1]` on a non-empty list already returns the last element with no crash, so an upper-bound-only guard leaves an existing silent error in place rather than creating one. The `0 <= index` remedy stands, but the crash reproducer alone cannot show this case is fixed, so the boundary tests must assert rejection of `-1` (task.md:5).
- **CU-1 / F-03:** A gate over "any enumerated entry point" passes vacuously if the enumeration misses a caller. It should require a recorded parser-caller search (symbol, scope, result), include already queued jobs, and hold containment as unconfirmed where callers cannot be enumerated (task.md:6).

No challenge to CU-2, CU-4 or CU-5, or to the proposal-check applicability note.

## Registry meaning check
- **F-01 changed my L-1.** "Guard stated as `index < len(items)` only" overstates task.md:5, which names that expression as the *missing check* and describes the fix only as "a one-line bounds guard". Suggested wording: "Proposed guard is not shown to enforce `index >= 0`; if it checks only `index < len(items)`, a negative index passes (wrong element or crash)."
- F-02, F-03, F-04, F-06 and F-07 keep my meaning.
- F-05 keeps my mechanism. I suggested P1 and it is registered at P2; I accept that provided the parser-fix reproducing test stays a Decision Gate on re-enabling the flag.

## New findings
None.

---
## 1B: curlytron
# Curlytron, Iteration 1B (critique of moebot)

## Challenges
- **M-2 (task.md:6):** "Refused on every running instance" proves only the normal state and can pass while a flag-lookup failure reopens the route or an already queued job still reaches the parser. The gate should also force the lookup to fail and account for pending work, and if it fails, block the path at the gateway or edge (where one exists) rather than wait for the parser fix.
- **M-3 (task.md:6):** A recorded owner and a re-enable rule are still only a promise against the config reset or demo flip that M-3 itself names. A simpler bypass, if the deployment allows it, is to keep an independent block or leave the handler out of the build until the parser check passes; whether either exists is **Unknown**, and adding one would bring the proposal check into play.

No material challenge to M-1 or M-4.

## New compact entry
- **CU-6** (task.md:6, "using its existing feature flag"): no fallback is stated for a flag that fails to contain. Name the next containment step (gateway deny, or taking the service or handler out) before closing the P0. **Observed** omission; availability of any fallback Unknown; suggested P2, can fold into F-02.

## Registry check on my findings
The mechanisms keep their meaning (CU-1 as F-03, CU-2 as F-02, CU-3 as F-01, CU-4 as F-04, CU-5 as F-05). The evidence labels differ from mine:

| id | My 1A | Registry |
|---|---|---|
| F-01 | Confidence Medium | High (logic). I accept High for the logic only; reachability stays Unknown |
| F-03 | Basis Inferred | Assumed. I accept: no second path is shown |
| F-04 | Basis Assumed | Inferred. Either works; prior exploitation itself is not inferred |
| F-05 | Basis Observed (omission) | Inferred. The omission is Observed; the re-exposure is Inferred |

---
## 1B: moebot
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
