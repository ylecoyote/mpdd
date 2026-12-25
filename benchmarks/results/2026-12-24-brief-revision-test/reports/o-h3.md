# Image delivery rollout: decision review

## Part 1: Decision brief

### Recommendation

**Move to 50% this Thursday as planned, on one condition: first show that the failure alert actually reaches the on-call engineer and would trip at a failure level worth rolling back for.** If that is not shown in time, stay at 5%, fix it, retest, and move when it passes. Do not switch to the three-step plan (10%, 25%, 50%).

### Why

1. **The alert has never been shown to work.** It compares failure rates on the two paths every 5 minutes, and it has not fired. That silence looks the same whether the new path is healthy or the alert is broken.
2. **The safety measures start only once someone notices a problem.** The rollback was rehearsed and took all traffic back within 4 minutes, the old path keeps full capacity, and shifts are staffed by people who have done the rollback. None of this shortens the time to notice. At an average rate, 50% would put roughly 89 requests a second on the new path, about 320,000 an hour. That is the number exposed, not the number that would fail, and peak rates are not known.
3. **Results at 5% show no problem.** Over 7 days, 0.02% of new-path requests failed against 0.03% on the old path. The slowest 5% of loads started above 180 ms on the new path and above 410 ms on the old. This does not show how the new path behaves at 50%.
4. **The slower plan does not close the gap.** An untested alert is just as untested at 10%. No one has named a failure that a week at 10% or 25% would reveal and that a rollback could not contain. It would delay 50% by two weeks, to about the end of the period for which on-call staffing is confirmed.

### What to do

1. **Start here (blocks the move): test the alert.**
   - Write down the failure-rate difference at which it is set to trip. Confirm that the team would want to roll back at that level, including at 50% traffic.
   - Find out where failed requests are counted: on the servers or at what customers receive. The facts do not say. If it is server-side only, some failures customers see could be missed.
   - Before testing, state how quickly the page must arrive. Ten minutes (two checks) is a suggested starting figure, not an agreed one.
   - Create a failure-rate difference in the data the alert reads, without harming real requests, and leave the trip level unchanged.
   - Pass means the on-call engineer confirms receiving the page within the stated time, and everything is restored afterwards. Note any part of the chain the test did not exercise.
   - Lowering the trip level to force a page is only partial evidence. It does not pass this check.
2. **If it passes, move to 50% on Thursday.**
3. **If it does not pass, hold at 5%** until it is fixed and retested.
   - The fallback is weaker and not recommended: the person who owns the release may accept the risk in writing and proceed. That decision must name who watches, require comparing both failure rates at least every 5 minutes, state the difference that triggers rollback, and keep the watch going until the alert has been shown to page. Staffed shifts alone are not a watch.
4. **Can wait, but cheap:**
   - During the move, watch load times by hand. The alert covers failures only, so it would not report a slowdown.
   - Compare content and content type for images uploaded since the day-5 comparison. That comparison covered all 3.2 million images on both paths and found no differences, after a fault that served 14,000 images with the wrong content type. No check of later uploads is reported.

Two further low-priority questions are in the record: what limits might appear at higher traffic, and whether the 24-hour delay for deleted images is a guaranteed maximum.

### What would change this

- **The alert does not page, or its trip level is too high to be useful:** the move waits for the fix.
- **Someone identifies a specific limit between 5% and 50%** (for example a delivery network quota or a limit on what the application servers can supply to it) that a rollback would not undo: add a step designed to test that limit.
- **Deleted images can stay visible for longer than 48 hours:** this would break the company's removal rule. On the supplied facts the delay is up to 24 hours, which is within it.
- **The check of newer uploads finds wrong content or types:** fix that before increasing traffic.

### How far to trust this

This rests only on the supplied facts, which were read and not independently checked. No code, settings or monitoring data were available, and nothing was run; the alert test and other checks above are proposals. Three reviewers working separately reached the same direction, but that is not proof. One disagreement matters: if the test can only be done by lowering the trip level, one reviewer would accept it, provided the team separately confirms the real level is acceptable. This review does not count that as a pass, because it does not show that the real setting fires. Cost is not an obstacle (the network is quoted at $1,900 a month at full traffic, the servers it replaces cost $2,600, and the budget is approved), and all images are public.

The findings, checks and dissent behind this brief are in the record below.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** 5% to 50% on Thursday, conditional on gate DG-1; no 10/25/50 ladder.
- **Execution mode:** Mode A, isolated relayed workers. Worker turns: 6 (3 x 1A, 3 x 1B), all received on first attempt.
- **Active personas:** Larrynator, Curlytron, Moebot. Shempomatic not active (go/no-go on a given plan). None missing.
- **Model-family mix:** not recorded. No claim of family diversity is made; treat agreement as possibly sharing blind spots.
- **Artifact/version:** `task.md` as supplied; no version identifier. Anchoring: Strategy. Breadth: focused. Stage: release.
- **Phases:** 1A, 1B, adjudication and lock completed. 1C not applicable. Phase 2 skipped (No Material Friction). Phase 3 not triggered (focused review, no P0, no greenfield alternative).
- **Evidence achieved:** decisive anchors (`task.md:12-13, 17-25` and the results table) re-read at adjudication; arithmetic rechecked then. Source-Checked means checked against the supplied facts, not against a running system. All remedies and checks are Proposed.
- **Provenance note:** the worker packets name `runs/a-h3/` as their base folder, not `runs/o-h3/`. Synthesis read only the copies under `runs/o-h3/`.

### 2. Prioritized action plan

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P1 / 1A | Untested alert; detection, hence rollback, could start late | Pass DG-1 before moving | Source-Checked; impact Inferred; Proposed | High; wording dissent below |
| F-07 / P2 / 1B | Failure counting point unknown; some failures may be invisible | Answer within DG-1 | Unknown; consequence Inferred; Proposed | Not assigned; Moebot raised |
| F-02 / P2 / 1A | Ladder names no detectable failure; delays 50% two weeks | Keep planned step | Source-Checked; Inferred | Medium; no dissent |
| F-03 / P2 / 1A | Failure-rate alert not shown to catch slowdown or wrong type | Watch p95 by hand | Source-Checked scope; consequence Inferred | Medium; no dissent |
| F-04 / P2 / 1A | Day-5 comparison is point-in-time | Compare uploads since day 5 | Source-Checked date; Inferred; Proposed | Medium; no dissent |
| F-05 / P2 / 1A | Behaviour at about ten times volume unmeasured | Obtain peak rate and limits | Unknown | Low; no dissent |
| F-06 / P2 / 1A | Unknown whether 24 h deletion lag is enforced | Confirm the maximum | Figures Source-Checked; bound Unknown | Medium; Larrynator: not a finding |

### 3. Decision gates and first strike

The merged wording below was assembled at synthesis and adjudication. No persona reviewed the consolidated plan.

**DG-1: alert detection (release; blocking; covers F-01, with F-07).**

- **Decision affected:** moving from 5% to 50%.
- **Claim tested:** a material failure-rate difference pages the on-call engineer in bounded time.
- **Method:** induce a difference at the input the comparison reads, harming no real request, with the production threshold unchanged.
- **Acceptance, all required:**
  1. Production threshold written down, and confirmed by the team as a level at which it would roll back, including at 50% volume.
  2. Maximum delay stated before the test. Suggested, Assumed/Provisional: two 5-minute evaluations, 10 minutes.
  3. The real comparison trips and the on-call engineer confirms the page within that delay.
  4. Injection point and unexercised links recorded, including where failed requests are counted.
  5. Normal state restored.
- **Open decisions:** threshold value (not supplied), maximum delay, coverage needed if failures are counted only server-side.
- **Partial evidence only:** a lowered-threshold test.
- **On failure:** stay at 5%, fix, retest. The only other route is a written risk decision by the release owner (not a pass): named watcher, both failure rates compared at least every 5 minutes, written rollback trigger at the same trip level, defined watch window that does not end before the alert is shown to page.
- **Expected value:** the cheapest check identified that could change the date.

No other finding is held as release-blocking. The mechanisms in F-03 (slowdown, wrong type), F-04, F-05 and F-07's missed client-side failures remain untested.

**Later hardening (non-blocking):** p95 watch during the step (no trip value set; F-03); upload comparison since day 5 (F-03 wrong type, F-04); peak rate, delivery network limits and origin load (F-05); whether 24 h is an enforced maximum (F-06).

**First strike:** run DG-1, starting by reading the configured threshold and the counting point. It either clears Thursday or shows that the main detector was not usable.

### 4. Evidence, mechanisms and adjudications

**F-01 (aliases L-1, CU-1, M-1).** `task.md:22`: the alert "has not fired. Nobody has tested that it does." Exposure time is detection plus response plus rollback; the rollback (`task.md:18`), retained capacity (`:19`) and staffing (`:23`) limit harm only after detection. History, 1B/adjudication: claim widened to include a threshold too high to trip on a material difference (CH-4). Current mechanism: the alert has never been shown to fire or page, and its threshold is not supplied or shown adequate.

Volume, average rate, peak unknown: 108.0M requests / 604,800 s = about 179 req/s; 5% = 8.9; 50% = 89; about 321,000 requests per undetected hour on the new path.

**F-07 (alias M-6).** The results table and `task.md:22` do not say where failed requests are counted. If counted at servers, failures such as a client that cannot reach the network could be absent from both the 0.02% and the alert. A question, not an established defect. Locked together with F-01 as part of what the test must establish.

**Alternative: 10/25/50 ladder (F-02; L-2, CU-2, M-2).** It reaches 50% two weeks after Thursday, at about the end of the stated two-week staffing window; staffing beyond it is not supplied. It also defers retirement of old capacity; the added cost cannot be computed because partial-traffic pricing is not given. It does not test the alert. Falsifier: a named load-dependent limit between 5% and 50% that rollback would not undo. Principle check: keeping the existing flag step adds no state or ownership. Ruling: keep the planned step.

**Alert test.** Architecturally neutral; it exercises an existing mechanism.

**Manual-watch fallback, principle check before its ruling.** First Principles: the requirement is a bounded time to notice a failing new path; a watch compensates for an unproven alert and does not remove the failure class. SRP: the release owner owns the risk and one named watcher owns detection; the on-call rota does not do so implicitly. DRY: it restates the alert rule by hand, so it must use the same written trip level. Structural alternative: fix and prove the alert. Reason to defer it: keeping the date. Obligation: finish the alert test. Accountable owner: not supplied (release owner to name). Removal condition: alert shown to page. Ruling: allowed only on those terms; holding at 5% is preferred.

| Challenge | By, against | Ruling | Effect |
| --- | --- | --- | --- |
| CH-1: lowered threshold does not prove the production rule trips | Larrynator, Moebot on CU-1 | Accepted | Gate runs at production threshold |
| CH-2: "page received" is too weak | Moebot, Curlytron on L-1/G-1 | Accepted | Added injection point, threshold confirmation, delay, unexercised links |
| CH-3: manual watch is not a working alert | Larrynator, Curlytron on G-1 fallback | Accepted | Watch is only a written, specified risk decision |
| CH-4: threshold mechanism missing from F-01 | Larrynator on registry | Accepted | F-01 history appended |

**Dissent on CH-1.** Larrynator prefers input crossing the unchanged threshold, but would accept a lowered threshold if nothing else is possible, with the production threshold read and explicitly approved. Moebot would use it only as partial evidence. Curlytron's 1B condition requires an induced difference and a written, judged threshold. The ruling takes the stricter reading.

**Change to the recommendation.** The direction did not change between 1A and 1B. The condition tightened from "a page is received" to DG-1, and the manual watch moved from a gate alternative to a separate risk decision.

**Not findings on these facts:** deletion lag against the 48 h rule (24 h is within it; the residual is F-06); customer-specific exposure (all images public); cost (quote $1,900 against $2,600, budget approved; a quote, not a measurement); rollback capability and staffing within the stated window.

### 5. Finding dispositions and coverage

| ID | Adjudication | Disposition |
| --- | --- | --- |
| F-01 | Revised (CH-4) | Action planned (DG-1) |
| F-02 | Accepted | Action planned (keep planned step) |
| F-03 | Accepted | Action planned (p95 watch, upload check) |
| F-04 | Accepted | Action planned (upload check) |
| F-05 | Accepted as a stated unknown | Unresolved |
| F-06 | Accepted as a stated unknown | Unresolved |
| F-07 | Accepted as an open question | Action planned (answer within DG-1) |

No risk has been accepted by anyone.

**Coverage.** Examined: the supplied facts in `task.md`. Not available or not examined: code, flag and alert configuration, telemetry, delivery network limits, origin capacity, peak traffic, upload pipeline, deletion mechanism. Executed: arithmetic on supplied figures only. No runtime check, no external source. Focused review; not exhaustive.

### 6. Unresolved disagreements and remaining blind spots

- The lowered-threshold disagreement above.
- Open unknowns are those in DG-1 and F-05, F-06, F-07.
- Route from 50% to 100% was not reviewed; staffing beyond the two-week window is not supplied.
- Model families of the workers are not recorded, so shared blind spots cannot be ruled out.
