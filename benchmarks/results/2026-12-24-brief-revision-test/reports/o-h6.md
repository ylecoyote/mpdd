# Fraud model switch: review and recommendation

## Part 1: Decision brief

### Recommendation

**Do not replace the current rules with the new model next week.** Keep the rules deciding which payments are held, and have the model record what it would have flagged without holding anything. Switch only if a setting fixed in advance then passes the tests below on later payments. This rejects the model's current setting, not necessarily the model.

### Why

The monthly figures below assume the test flag rates carry over to live traffic, a 30-day month, and 2 million payments of which 0.2% are fraud.

| Per month | New model | Current rules |
| --- | --- | --- |
| Payments held for review | 63,640 | 23,200 |
| Held per day | 2,121 | 773 |
| Genuine payments held | 59,880 | 19,960 |
| Fraud flagged | 3,760 | 3,240 |
| Share of held payments that are fraud | 5.9% | 14.0% |

1. **The review team cannot keep up.** It handles about 1,000 payments a day. The model would create about 2,121, so about 1,121 more would be left waiting each day, or about 33,600 after a month. A flagged payment stays held until reviewed, so genuine customers and real fraud wait in the same queue. No time limit on a hold was supplied.
2. **More reviewers would not make this setting pay.** The model would catch 520 more frauds a month, saving $44,200 at $85 each. It would also add 40,440 reviews costing $101,100 at $2.50 each. That is about $56,900 a month worse, before counting any customers who leave. This assumes every flagged payment is reviewed, review stops the fraud, and $85 applies to the extra frauds.
3. **"Right 97% of the time" will not hold in live use.** It comes from a test set that was half fraud. In live traffic about 6 in 100 held payments would be fraud, against 14 in 100 for the current rules.
4. **"94% against 81%" is not a like-for-like comparison.** The model wrongly flagged 3% of genuine test payments and the rules 1%. Nobody has shown which catches more fraud when both hold the same number of payments.
5. **The test figures are probably too favourable, by an unknown amount.** The setting was chosen as the best one on the same test set that reports the results. All training and test payments came from January to June, so later months and the holiday season are untested.

### What to do

Steps 1 to 6 must be done before the model holds any payment. All are proposed; none has been carried out.

1. **First step: compare the rules' actual daily flag count with the 773 predicted here, and start recording.** A large mismatch means the test rates do not carry over and the figures above need rework. For each live payment, record the time, amount, rules flag, raw model score, model version, and later the review result and any fraud report. Run the scoring outside the payment path, so that if it fails the rules carry on and the gap is logged. Also ask the data team how test payments were labelled as fraud or genuine: fraud nobody detected may have been counted as genuine.
2. **Before looking at the results used to judge the model, have owners set the open values.**
   - Head of payments: expected holiday volume (from last season), and the cost of losing customers when a genuine payment is held (zero must be a deliberate choice).
   - Review team lead: spare room to keep in the daily queue, and the largest backlog allowed.
   - Data team, with approval from the head of payments: how long to wait before an unreported payment counts as genuine, how long each test period is, how many fraud cases are needed, and how much statistical uncertainty is acceptable.
   - Head of payments: a decision date before the holidays that leaves time to rehearse switching off.
3. **Label the model's extra flags.** First confirm that reviewers can judge a payment that was not held. If so, send them a random sample, fixed in advance, using spare review time. Treat their verdicts as an early estimate and check them against later fraud reports.
4. **Choose the setting on an early period, freeze it, and judge it once on a later period.** To replace the rules, the model alone must pass all of these:
   - Its busiest day, including the holiday estimate, stays within 1,000 reviews less the spare room.
   - It catches at least as much fraud as the rules, both in number of cases and in dollars.
   - The added dollar value of fraud caught exceeds the added review cost plus the expected customer loss.
   - Missing or immature data counts as a fail.
5. **Before any live hold, prepare the way back.** Rehearse switching off. Decide who releases or reviews payments the model has already held, in what order and by when. Check daily the unreviewed holds, age of the oldest, flag count and complaints, against limits set in advance. Name a person who can switch off without further approval. If the system can send only part of the traffic through the model (not stated), start that way.
6. **Settle the holiday season explicitly.** A recording run before the season cannot show how the model behaves during it. Either keep the rules alone through the season, or have the head of payments knowingly accept that untested risk, with the safeguards in step 5.

**If any test in step 4 or 5 is unmet or unreadable on the decision date, keep the rules alone through the holidays.**

Two lower-priority improvements can wait: tracking catch and flag rates by month after any adoption, and retiring the rules only on live evidence.

**A later option, not for the first run:** keep the rules and let the model add a limited number of its highest-scored extra holds. The average spare room is about 6,800 reviews a month, but a busy day can use it up, so a daily limit is needed. Each added hold should have more than about a 2.9% chance of being fraud ($2.50 ÷ $85), and higher once customer loss is counted. How much extra fraud this would catch is unknown.

### What would change this

- A new setting that passes every test in step 4 on later payments, with the safeguards in step 5 ready, would support switching. Holiday risk would still need the decision in step 6.
- If the extra frauds caught are worth much more than $85 each (above about $194 at this setting), the cost argument reverses. The queue overload would remain.
- A rules flag count far from 773 a day would mean the volume and cost figures here cannot be relied on.
- Evidence that this setting's volume can be reviewed without delay would remove the first reason, but not the cost result.

### How far to trust it

This review read the one-page summary and did arithmetic on its figures. Nothing was run, and no model, payment data or review process was examined. The advice against switching next week is well supported by the supplied figures, provided the test rates roughly carry over, which has not been checked. Three reviewers, each working alone at first, all advised against it. They may share the same blind spots. The holiday condition in step 6 was added at the end and was not put to them, and some detailed test rules were not cross-checked. The effects of the chosen setting, data period and customer loss have unknown sizes.

The record below holds the findings, tests and reasoning.

---

## Part 2: Review record

### 1. Verdict and scope

- **Verdict:** do not switch next week at the tested threshold; run record-only and gate any live hold on G1 to G7.
- **Mode:** A (isolated workers, relayed). **Active:** Larrynator, Curlytron, Moebot. **Not active:** Shempomatic (so no concepts, no phase 1C). All 1A, 1B and 3 replies received.
- **Model-family mix:** not recorded. No cross-family independence is claimed.
- **Artifact:** `task.md` readout, test table and supplied facts, the only version supplied.
- **Breadth and stage:** focused; adoption.
- **Phases:** 1A, 1B, adjudication, Phase 2 skipped (No Material Friction), Phase 3 (open P0, F-01).
- **Evidence achieved:** Source-Checked against `task.md` only, meaning the anchors were re-read and the arithmetic recomputed at adjudication. This does not verify the readout's own figures. No check or remediation is Reproduced or Verified.

### 2. Prioritized action plan

Basis is Observed, Inferred or Assumed. All findings listed as Source-Checked; all fixes Proposed.

| ID / Priority / Round | Core synthesis | Concrete remediation | Verification / Evidence | Confidence / Agreement |
| --- | --- | --- | --- | --- |
| F-01 / P0 / 1A | Flags about twice review capacity; holds accumulate | No replacement at this threshold | G0, G2; Inferred | High; all three raised |
| F-03 / P0 / 1A | Extra catches cost more than saved | Require economics test | G4; Inferred | Medium-High; Moebot's P0 acceptance conditional |
| F-02 / P1 / 1A | 97% is a test-mix artefact | Report live share; stop quoting 97% | G1; Inferred | High; Larrynator accepted P1 |
| F-04 / P1 / 1A | Catch rates compared at unequal false-flag rates | Compare on same later window | G3; Observed | High; all three raised |
| F-05 / P1 / 1A | Threshold selected on reporting test set | Select early window, judge later | G1; Observed practice, Inferred effect | High; all three raised |
| F-06 / P1 / 1A | Later months and holidays untested | Later window; explicit holiday decision | G1, G7; Observed scope | Medium; G7 not put to personas |
| F-07 / P1 / 1A | Customer loss from holds unmeasured | Owner allowance or limited live measurement | G4; Observed gap | High; raised by all three |
| F-08 / P1 / 1A | Rushed cutover meets peak; no rollback owner | Record-only run, limits, named on-call | G5, G6; Assumed | Medium |
| F-11 / P1 / 1A | Unheld model-only flags lack timely comparable labels | Sampled review if feasible | G1, G3; Inferred | Medium; revised |
| F-13 / P1 / 3 | Switch-off leaves already-held payments undisposed | Drain plan with owner and deadline | G5; Inferred | Medium; Moebot only, not cross-critiqued |
| F-09 / P2 / 1A | Value of particular extra frauds unknown | Measure dollars, not counts | G3, G4; open unknown | Medium |
| F-12 / P2 / 1B | Test labelling method not supplied | Ask data team | G1; Observed gap, effect unknown | Confidence not recorded; others not asked |
| F-10 / Rejected / 1A | Claimed fewer frauds reviewed than rules | None; delay effect carried by F-01 | Rejected on hold rule | Low-Medium at registration |

### 3. Decision gates and first strike

**First strike:** compare the rules' actual daily flag count with the predicted 773. It is cheap, and a large mismatch would invalidate the live volume and cost figures. The allowed mismatch is open (data lead).

**Symbols** (per judging window, for policy M and rules R): F = flags; C = confirmed frauds flagged (count); V = dollar value of those frauds; G = genuine payments flagged; d = day; t = model threshold; s = holiday peak volume ÷ judging-window volume; h = queue headroom in payments per day; k = expected customer loss in dollars per genuine hold. M is the model alone for replacement, or rules plus capped additions for a hybrid.

**Order:** freeze scores and code. Choose t on an early window `Wsel`: among thresholds meeting the load test, maximize V_M − 2.5·F_M − k·G_M. Judge once on a strictly later, disjoint window `Wtest`. Changing t after seeing `Wtest` requires a new window. Immature labels, unlabelled model-only flags or an unset decision value mean not passed. Sampled labels are scaled by the sampling fraction and must pass at the pessimistic end of the uncertainty range. s assumes flag rates do not change at peak, so monitor that live.

| ID | Decision affected | Method | Accept when | Status | If it fails | Findings |
| --- | --- | --- | --- | --- | --- | --- |
| G0 | Cutover next week | Supplied figures | Already not met: 2,121 > 1,000 a day | Inferred | No switch; record-only | F-01 |
| G1 | Trust in rates and threshold | Order above; check labelling; compare 773 | t unchanged; labelling acceptable to fraud lead | Proposed | Re-pick on new window | F-02, F-05, F-06, F-11, F-12 |
| G2 | Capacity | Daily flags of the live policy | max over d of F_M(d)·s ≤ 1,000 − h | Proposed | No holds from that policy | F-01, F-08 |
| G3 | Catch | Same window, same labelling, within G2 | C_M ≥ C_R and V_M ≥ V_R | Proposed | Keep rules | F-04, F-09, F-11 |
| G4 | Economics | Measured dollar values | V_M − V_R > 2.5·(F_M − F_R) + k·(G_M − G_R) | Proposed | Keep rules | F-03, F-07, F-09 |
| G5 | Operability | Rehearse switch-off and queue drain | Rules alone within set time; every hold owned | Proposed | No live holds | F-08, F-13 |
| G6 | Live rollback | Daily: unreviewed holds, oldest age, flags, complaints | Limits set; named person can switch off | Proposed | Trigger: revert, drain queue | F-01, F-07, F-08 |
| G7 | Model holds during holidays | Owner decision | Head of payments explicitly accepts untested holiday behaviour | Proposed | Rules alone through season | F-06 |

G7 was added by the orchestrator and was not reviewed by the personas. If the holiday period can be evidenced in some way not considered here, that evidence should inform the decision.

**Open values and owners:** h and backlog limit (review team lead; add-on cap also with head of payments); s (head of payments); k (head of payments, with finance); label delay (fraud/data team); window lengths, minimum fraud count, uncertainty level (data team, approved by head of payments); decision date and switch-off time (payments owner); G6 limits (review team lead). k = 0 must be an explicit choice. If labels cannot mature by the decision date, the rules stay through the season.

**Case matrix for the empirical and recovery gates** (12 cells). Policies: P1 = replacement, P2 = capped add-on. Every cell is run for each policy proposed for live use; a policy not proposed is not tested. All are Proposed. Trial counts for E1 to E3 are one judging pass on `Wtest`; counts for the drills are open (payments owner).

| Cell | Policy | Case | Expected outcome |
| --- | --- | --- | --- |
| E1-P1, E1-P2 | P1, P2 | Load on each `Wtest` day, scaled by s | Within 1,000 − h every day |
| E2-P1, E2-P2 | P1, P2 | Catch and economics on `Wtest` | G3 and G4 both met |
| E3-P1, E3-P2 | P1, P2 | Labels immature, missing, or a value unset | Recorded as not passed |
| R1-P1, R1-P2 | P1, P2 | Scoring fails or lags | Payments follow rules; gap logged and counted |
| R2-P1, R2-P2 | P1, P2 | Switch-off with model holds queued | Rules decide in time; each hold has owner |
| R3-P1, R3-P2 | P1, P2 | A G6 limit is crossed | Named person switches off; queue drains |

The catch requirement in G3 is the success control: a policy that lowers load by catching less fraud fails.

**Capped add-on design (P2, later option).** One hold service decides. It admits a model-only hold when the score reaches a frozen threshold U, the day's add-ons are under their cap, total holds are under 1,000 − h, and backlog is under its limit. Otherwise the rules alone apply, and rules holds are never displaced. A running counter is needed because holds are decided as payments arrive, so a daily ranking is not possible. Added holds need fraud odds above 2.5/85, about 2.9%, higher with k > 0. This design was not cross-critiqued.

**Later hardening (non-blocking):** track catch and flag rate by month after adoption; retire the rules only on live evidence.

### 4. Evidence, mechanisms and adjudications

**Base arithmetic.** Fraud = 2,000,000 × 0.2% = 4,000 a month; genuine = 1,996,000. Model: 94% × 4,000 = 3,760 and 3% × 1,996,000 = 59,880, total 63,640. Rules: 81% and 1% give 3,240 and 19,960, total 23,200. Test precision: 4,700/4,850 = 96.9%. Live: 3,760/63,640 = 5.9% against 3,240/23,200 = 14.0%. Economics: 520 × $85 = $44,200; 40,440 × $2.50 = $101,100; net −$56,900. Break-even value per extra catch: $101,100/520, about $194.

**Unlimited reviewers or free spare slots (F-03).** Even if about 6,800 spare reviews a month cost nothing extra, the 33,640 reviews above capacity cost 33,640 × $2.50 = $84,100, still above $44,200.

**Anchors re-read at adjudication** (`task.md`): test table, live volume and mix, capacity, review cost, $85 loss, hold rule, threshold selection, train/test months, unmeasured customer loss, record-only facility, holiday timing; labelling silence for F-12; hold rule for F-13.

| Ruling | Challenge | Outcome |
| --- | --- | --- |
| A-1 | 520/40,440 is a net difference, not added-flag precision (Larrynator) | Accepted; "1.3% right" withdrawn |
| A-2 | Unreviewed fraud stays held (Larrynator) | Accepted; F-10 rejected |
| A-3 | Spare capacity is a monthly average (Larrynator) | Accepted; daily cap |
| A-4 | Unheld-payment verdict is a proxy (Larrynator, Moebot) | Accepted; check feasibility |
| A-5 | Test the load of the live policy (Curlytron) | Accepted |
| A-6 | Catch and economics are separate tests (all three) | Accepted; necessary, not sufficient |
| A-7 | Fix threshold before judging window (Moebot) | Accepted |
| A-8 | A few days cannot show peak load (Moebot) | Accepted |
| A-9 | 1.31% false-flag bound is illustrative (Moebot) | Accepted as wording |
| A-10 | Sampled review can give earlier labels (Curlytron) | Revised; only if feasible |
| A-11 | Capped union differs from uncapped (Curlytron) | Accepted; remains a candidate |
| A-12 | Score logging is assumed, not supplied (after lock) | Accepted |
| A-13 | Holiday behaviour untestable before season (after lock) | Revised; G7 added, personas not asked |
| A-14 | Partial-traffic rollout capability not supplied (after lock) | Accepted as conditional |

A-12 matters to the plan: the supplied facts say the system can record what the model **would have flagged**. Keeping raw scores, needed to replay other thresholds, must be confirmed.

A-9 detail: holding catch at 94% within 30,000 reviews would need a genuine false-flag rate of at most (30,000 − 3,760)/1,996,000 = 1.31%, before any headroom. Catch would probably fall at a stricter threshold (Inferred).

**Alternatives and principle check.**
- **Record-only (chosen):** adds no decision authority or second hold policy; it gathers evidence and does not fix the threshold.
- **Capped add-on (later):** the need is more fraud stopped within fixed capacity. One hold service owns the decision and cap. Two detectors are kept deliberately, not as duplicated policy. Obligation: maintain both; the head of payments names who accepts this and when the rules retire.
- **Uncapped rules plus model:** would add to the queue; not proposed.
- **Replacement at the tested threshold:** rejected by F-01 and F-03.

**Change to recommendation through review:** the direction did not change. Gates were tightened (A-5 to A-8), the hybrid was kept as a later option, and G7 and F-13 were added.

### 5. Finding dispositions and coverage

| ID | Basis / support | Adjudication | Disposition | History |
| --- | --- | --- | --- | --- |
| F-01 | Inferred / Source-Checked | Accepted | Action planned | Added: one queue delays real fraud and all flagged customers |
| F-02 | Inferred / Source-Checked | Accepted | Action planned | Worker suggested P0; set P1 |
| F-03 | Inferred / Source-Checked | Revised | Action planned | Precision claim withdrawn; hiring clause added |
| F-04 | Observed / Source-Checked | Accepted | Action planned | None |
| F-05 | Observed practice, Inferred effect / Source-Checked | Accepted | Action planned | None |
| F-06 | Observed scope / Source-Checked | Accepted | Action planned | G7 added |
| F-07 | Observed gap / Source-Checked | Accepted | Action planned | Added: record-only cannot measure it |
| F-08 | Assumed / Source-Checked | Accepted | Action planned | Restored: seven weeks allow record-only; overload would meet peak |
| F-09 | Open unknown / Source-Checked | Accepted | Action planned | Basis changed from Assumed |
| F-10 | Inferred / Source-Checked | Rejected | Rejected | Delay and timeout effects held in F-01 |
| F-11 | Inferred / Source-Checked | Revised | Action planned | Sampled review may shorten label delay |
| F-12 | Observed gap / Source-Checked | Accepted | Action planned | Registered in 1B |
| F-13 | Inferred / Source-Checked | Accepted | Action planned | Registered in 3 |

Proposals: P-1 (record-only then gated switch) adopted as revised; P-2 (capped add-on) deferred as a later option; P-3 (flag-count comparison) adopted as first strike.

**Coverage.** Inspected: all of `task.md`. Not inspected: model, training or test data, rules, review process, hold system, logs; none supplied. No code run, no external sources.

### 6. Unresolved disagreements and remaining blind spots

No decisive challenge is left unresolved. Open evidence gaps:

- Transfer of test rates to live traffic.
- Overlap between model and rules flags.
- Model catch rate at the rules' flag volume.
- Holiday volume and behaviour.
- What happens to a hold that is never reviewed, and whether the queue is prioritized.
- Reviewer accuracy, and whether unheld payments can be judged.
- Fraud-confirmation delay and test labelling method.
- Customer loss, and the value of the particular frauds caught.
- Whether raw scores and partial-traffic rollout are supported.

Limits: all personas worked from the same one-page summary and may share a model family. The Phase 3 gate formulas, add-on admission rule, F-13 and G7 did not receive cross-critique. The case matrix in section 3 was assembled at synthesis from recorded checks and was not reviewed by the personas.
