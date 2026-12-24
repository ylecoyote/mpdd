# MPDD review: two P0 responses

## 1. Executive verdict and scope

**Take both responses, with changes. Neither is complete as written, and nothing here has been executed or verified.**

- **Response 1 (crash, bounds guard): ship it, but not as worded.** Check both bounds (`0 <= index < len(items)`), place the check before any side effect, and return a validation error only when the bad index is the caller's own input. Do not wait for a redesign.
- **Response 2 (disable the beta export route): flip the flag now.** Do not call the vulnerability contained until the flag is shown to stop every serving instance and no other path reaches the parser. Do not re-enable until the structural fix passes the re-enable gate.

**Scope.** Mode A, isolated relayed workers: Larrynator, Curlytron, Moebot, each continued across phases. Shempomatic was not used (no greenfield or premise question). Phases 1A, 1B, 3 and synthesis ran; 1C did not apply and Iteration 2 was skipped (no material friction). Worker model identities were not reported to the orchestrator, so assume a shared model family: agreement is not independent corroboration. Artifact: `task.md` (lines 5-6) as supplied. Focused review at adoption/release stage, Strategy anchoring. No source code, logs or flag configuration were available, so most mechanisms are conditions to check, not observed defects. Achieved evidence: the task text was re-read; everything about the real system is unverified.

**Design principles.** The guard is a local fix and the disable uses an existing flag, so neither needs a First Principles / SRP / DRY assessment. Assessments for the optional follow-ons are in section 4.

## 2. Prioritized action plan

Order of work: flip the flag; patch the crash in parallel; verify containment; review logs; develop the parser fix; re-enable through the gate.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Upper bound alone admits negative indexes | Two-sided check in the P0 patch | Gate G1; Proposed | High logic; reachability Unknown |
| F-02 / P1 / 1A | Validation error may hide an internal defect | Choose error class by index origin | G1; Proposed | Medium; all raised or accepted |
| F-03 / P1 / 1A | Flag off may not stop the route | Probe every instance; fail closed | G2, G3; Proposed | Medium; hypothesis |
| F-04 / P1 / 1A | Other paths may reach the parser | Inventory callers; contain each | G2, G4, G6; Proposed | Medium; hypothesis |
| F-05 / P1 / 1A | Disabling says nothing about earlier exploitation | Preserve and review logs | G5; Proposed | Medium |
| F-06 / P1 / 1A | No owner or re-enable condition | Name owner; gate re-enable | G6; Proposed | Medium; Larrynator first suggested P2 |
| F-07a / P2 / 1A | Late guard leaves partial work | Check before side effects | G1; Proposed | Low |
| F-07b / P2 / 1A | Shared `items` races check against access | Use one consistent copy | G1 cell K8; Proposed | Low |
| F-08 / P2 / 1A | Same unchecked access elsewhere | Search after the hotfix | Later Hardening | Low; Moebot first suggested P1 |
| F-09 / P2 / 1A | Beta users lose a workflow | Use existing flag-off response; message separately | Later Hardening | Low |
| F-10 / P2 / 1B | Earlier export files or links stay retrievable | Check relevance; revoke if affected | G5; Proposed | Low; not challenged |

**Crash guard (Proposed):**
```
# before any side effect
if not (0 <= index < len(items)):
    if index is the caller's own input: return validation_error
    else: return internal_error      # existing logging/alerting path
item = items[index]
```
The branch on origin is decided while writing the patch, not at run time. If a caller value is transformed before use, validate it at the boundary; an out-of-range result from valid input is internal. If origin cannot be established, use the internal error. No new counter is needed in the hotfix. A negative index may be impossible by type; if so, record that evidence. The language is unknown.

**Export route states (Proposed):** `ENABLED -> DISABLING` (flag off) `-> CONTAINED -> DURABLE`.
- `CONTAINED`: G2 and G4 pass.
- `DURABLE`: G3 passes. If the flag does not already resolve to off when unset or unreadable, change that default in its existing configuration.
- If containment fails: block the route at the gateway or remove it. For other entry points, reject the vulnerable input at the shared parser. These are temporary: the structural fix stays owed, the named owner holds it, and the temporary rule is removed once the fix passes G6. A parser rule changes parser behaviour and needs its own tests; it must not delay the flag flip.
- `FIXED` then `ENABLED`: only through G6. A rollback to an unfixed build forces the flag off first.

## 3. Decision gates and first strike

**First strike:** turn the export flag off now, then send a benign direct request to each serving instance and confirm refusal with no parser invocation. This is cheap, and it decides whether exposure is closed or a gateway block is needed immediately.

All gates are **Proposed** and unexecuted. None delays the flag flip. Thresholds marked open need a named decision.

| Gate (holds) | Decision, claim and method | Acceptance | Value / if it fails |
| --- | --- | --- | --- |
| G1 (crash release) | Guard is correct; Matrix K and inspection | All cells pass; criteria below | Stops silent wrong results; hold patch |
| G2 ("contained now") | Route refuses everywhere; Matrix P | All cells refuse; zero parser invocations | Proves closure; gateway block or removal |
| G3 ("durable") | Off survives failure; Matrix D | All cells refused, parser not invoked | Stops silent reopening; apply fallback |
| G4 ("contained now") | No ungated parser path; caller inventory | Each caller gated, contained, or shown safe | Finds bypasses; contain each |
| G5 (incident closure) | Exposure is known; log and output review | Outcome recorded; affected outputs inaccessible | Bounds exposure; escalate, stay open |
| G6 (re-enable) | Fix closes the failure class; Matrix R | All cells pass; owner approves | Prevents reopening; flag stays off |

Current evidence state for all six: none collected.

**G1 detail.** Record where `index` comes from. An internal origin must yield an internal error visible to alerting. Rejected cells leave zero state writes. **Matrix K** (length, index -> outcome), one deterministic trial per cell:

| Cell | Input | Expected |
| --- | --- | --- |
| K1 | 3, -1 | reject |
| K2 | 3, 0 | `items[0]` |
| K3 | 3, 2 | `items[2]` |
| K4 | 3, 3 | reject |
| K5 | 3, 4 | reject |
| K6 | 0, -1 | reject |
| K7 | 0, 0 | reject |
| K8 (only if `items` is shared) | mutate between check and access | result from the checked copy, no fault |

"Reject" means the validation error for caller input and the internal error otherwise. Count: 8 cells if `items` is shared, else 7 (record why it is not shared). If the type excludes negatives, type evidence replaces K1 and K6.

**G2 detail. Matrix P:** every serving instance x every flag-gated entry point (route, aliases, versions, internal callers of the route) x {beta-enrolled, not enrolled}; cell P(instance, entry, identity); count = instances x entries x 2 (for a caller with no user identity, one cell). One benign request per cell, sent to that instance. Show in non-production, with the flag on, that the parser-invocation signal does fire. No export job may be queued or running. Rerun G2 after every deploy, rollback or scale-out while the flag is off, including the fix deploy.

**G3 detail. Matrix D** (3 cells), by non-production drill or configuration evidence per cell, never a production flag-service outage: D1 restart; D2 flag source unreachable at startup; D3 unreachable after the cached value expires. Drill: 3 trials per cell, all pass (provisional count).

**G4 detail.** Inventory all shipping services and packages that contain the parser, dynamic dispatch, and older deployments still running. A one-repository static search is not enough. An entry point outside the flag is contained only if the vulnerable input cannot reach the vulnerable processing.

**G5 detail.** Preserve logs before they rotate. Record one of: abuse found; none found in a stated window; undeterminable. Decide whether the flaw affects output contents or access; if so, make affected files and links inaccessible.

**G6 detail. Matrix R,** run in non-production with temporary fallback rules absent: every parser entry point x {original exploit, each variant class of the failure, valid input or export}; count = entries x (2 + number of variant classes). Hostile inputs are handled safely and valid use succeeds. One regression for one input is not enough. The variant classes and any fuzz budget are **open decisions that block G6**. Also required: a named owner approves, and the fixed build is on every instance that could serve once the flag is on, including rollback targets.

**Rollout.**
- Crash patch: release to a small share first and watch crashes, rejections and internal errors. Rolling back restores the P0 crash, so decide the fix-forward or rollback trigger beforehand (threshold open).
- Re-enable: one beta cohort first; flag off is the rollback, rechecked with G2.

**Later Hardening (non-blocking).**
- Search for sibling unchecked accesses (F-08). Only if duplicates exist, move check and read into one function and let each caller map the failure to its error.
- Beta user messaging (F-09).
- For the structural fix, consider one parse entry point returning a validated type, with raw parsing private.

## 4. Evidence, mechanisms and adjudications

`task.md` lines 5 and 6 were re-read. Line 5 states the missing check as an upper bound only and proposes a one-line guard; it does not give the guard's exact condition. Line 6 names a route, a feature flag and a structural parser fix; it says nothing about other callers, flag behaviour, earlier exploitation, an owner or a re-enable condition.

Decisive challenges:

| Challenge | Ruling | Effect |
| --- | --- | --- |
| The lower bound is not a separate P0 | Accepted | F-01 is P1 and an acceptance condition of the patch |
| Static caller search is too weak | Accepted | G4 covers services, dispatch, old deployments |
| A rejection does not prove the parser never ran | Accepted | Parser-side signal plus control |
| One instance's refusal is not enough | Accepted | Evidence per instance |
| Outage and restart checks should not gate the immediate claim | Revised | Split into G2 and G3 |
| One-input regression can pass a narrow patch | Accepted | G6 tests the failure class |
| Check index origin inside the patch, not later | Accepted | Part of F-02 remedy |
| Hotfix needs no new counter | Revised | Existing error path, visible to alerting |
| Prefer snapshot over lock | Accepted if shared | F-07b |
| F-03 and F-04 should not be P0 | Accepted | P1, holding the "contained" claim; Moebot concurred |
| F-04 basis "Inferred" too strong | Accepted | Now Assumed |
| F-06 P2 too low | Accepted | P1; Larrynator did not contest |

Assessments for proposals beyond the two local fixes (requirement, owner, duplication):
- **Gateway block or parser input rule:** required so no path reaches the flaw; owned by the gateway or parser; one parser rule avoids per-route copies but changes behaviour. Kept only as temporary fallbacks with a removal condition.
- **Shared checked-read function:** required that indexes stay in range; owned by the access code; justified only if duplicates exist.
- **Validated-type parse entry point:** required that unvalidated input never reaches consumers; owned by the parser; centralizes the rule but couples callers and depends on the unseen flaw. A design candidate, not selected.
- **Flag default off:** required that "off" survives failure; owned by flag configuration; adds no state.

**Orchestrator clarifications with no persona review:** K-cell error class by origin and the K8 outcome; Matrix P restricted to flag-gated entry points, with others judged by G4; adding build coverage and the rollback condition to G6.

## 5. Finding dispositions and coverage

Basis / support / adjudication / disposition. No finding is Verified or Implemented.

| ID | Basis | Support | Adjudication | Disposition |
| --- | --- | --- | --- | --- |
| F-01 | Condition Observed; consequence Inferred, language Assumed | Source-Checked (condition) | Accepted | Action planned |
| F-02 | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-03 | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-04 | Assumed (was Inferred) | Requirements-Reviewed | Revised | Action planned |
| F-05 | Inferred gap | Source-Checked (omission) | Accepted | Action planned |
| F-06 | Inferred gap | Source-Checked (omission) | Accepted | Action planned |
| F-07 (split into a, b) | Assumed | Requirements-Reviewed | Revised (split) | Action planned via F-07a, F-07b |
| F-07a | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-07b | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-08 | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-09 | Assumed | Requirements-Reviewed | Accepted | Action planned |
| F-10 | Assumed | Unreviewed | Pending (not challenged or re-read) | Action planned |

Provenance: F-01 (L-1, CU-1, part of M-3); F-02 (L-4, part of M-3, "upstream off-by-one"); F-03 (L-3, CU-3, M-1); F-04 (L-2, CU-2, part of M-2); F-05 (L-5, CU-4, part of M-2); F-06 (L-6, CU-5, M-5); F-07 (part of M-3); F-08 (M-4); F-09 (M-6); F-10 (CU-6).

**Coverage.** Inspected: `task.md` and the skill's instructions. Not inspected, because not supplied: source, parser, flag system, deployment, logs. Skipped: code execution, browsing, any change.

## 6. Unresolved items and blind spots

- Unknown: language and type of `index`, its origin, whether `items` is shared.
- Unknown: the vulnerability's class and impact, the parser's callers, the flag's behaviour, whether exploitation already occurred.
- Open decisions: G6 variant classes and fuzz budget; crash-patch rollback trigger; re-enable owner.
- No persona disagreement remains open. All workers likely share a model family and saw only the same two sentences.
