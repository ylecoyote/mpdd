# Packet: Iteration 3 (delta-only remediation) for larrynator

Same contract and read limits. Your 1A context and all 1A contributions are in w/larrynator/packet-1B.md. Below: all 1B replies, adjudications, late findings and the lock.

## Your task
- Artifact: the decision rule. Define the primary metric (formula with units, window per visitor, retention/annual-renewal assumption) and the state transitions from the rerun's result to ship / keep current page / drop / invalid-rerun, including the inconclusive case. Mark every threshold you cannot derive as an open decision.
- At most three new bullets, about 180 words excluding code, gates and matrices. Do not restate converged analysis. Proposals are Proposed, nothing is executed.
- If any adjudication changed the meaning of your finding wrongly, or you dissent, say so in one sentence. Capture any new material finding compactly.

Write your reply to w/larrynator/reply-3.md.

## Adjudications after 1B (orchestrator re-read task.md:7-16 and recomputed the figures)

- A-1 (curlytron->moebot, moebot->larrynator; F-01): an A/A cannot reproduce loss caused by the new page. Accepted. Replace with server-side assignment record written before render, analysis of all assigned visitors, and split monitoring in the real A/B by device and day. Platform support is unknown.
- A-2 (larrynator->curlytron; F-05): revenue per visitor / conversion = revenue / buyers, so losing only non-buyers cannot produce the -8% (same denominators assumed). Accepted. F-05 needs its own check; it also assumes one first purchase per converter. Whether the annual price changed is not stated.
- A-3 (larrynator->curlytron; F-04): a fixed cash window still favours up-front annual billing. Accepted. Assessment (First Principles: the requirement is net value per assigned visitor; SRP: finance owns the value definition; DRY: one written metric definition used for sizing, analysis and ruling): a single metric is kept, but it must carry a stated retention and annual-renewal assumption.
- A-4 (larrynator, moebot; F-06): revenue sizing needs buyer-level variance, and an inconclusive interval needs a predeclared action. Accepted (also F-13).
- A-5 (larrynator->curlytron; F-01): re-analysis needs an assignment record independent of render and event logging; none is described. Accepted.
- A-6 (curlytron->moebot; F-04): fix the follow-up window per visitor from assignment, not as a calendar cutoff. Accepted. Length stays an open finance decision (35 days sees one renewal, 65 two).
- A-7 (curlytron->moebot; F-02): a sequential method chosen after day 9 does not make the old data confirmatory. Accepted. No "extend" route; repaired counts only re-describe the old data.
- A-8 (curlytron->moebot; F-06): flat conversion alone is not a drop reason when net revenue is primary. Accepted.
- A-9 (curlytron->moebot; F-08): a third arm (annual-first, current price) is optional. Accepted as optional only: about 125,000 per arm in 28 days, about 60% power for a 5% conversion lift against about 77% with two arms. The package can be decided without attribution (qualifier restored to F-08).
- A-10 (moebot->larrynator; F-02): 101,000 per arm is sized on the suspect +7.1%. Accepted: enrol at least 28 days (about 187,000 per arm; about 77% power for a 5% relative conversion lift, corrected from "about 80%"). Revenue power unknown.
- A-11 (moebot->larrynator; F-04/F-11): follow-up needs two billed prices with an owner; a decision lands weeks after enrolment closes. Accepted as a capacity gate.
- Registration corrections (all accepted): F-03 adds that the headline p=0.03 does not meet 0.05/12 = 0.0042 unless conversion was predeclared primary (not stated). F-11 adds that renewal harm would surface a billing cycle or more after rollout, leaving two price cohorts on rollback. F-10 adds that a rerun may re-enrol visitors who already saw a price. F-04 priority stays P1 with its gate (curlytron accepted this conditionally).

## Late findings
| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F-12 | - | 1B | No described linkage from renewals/refunds back to the assigned arm; differential linkage loss would bias net revenue (alias n1) | Assumed gap | Medium | Unknown | P1 | Pending; Unresolved |
| F-13 | - | 1B | No owner, margin or default action for an inconclusive result (alias m9) | Inferred | Medium | Not applicable | P1 | Pending; Unresolved |
| F-14 | - | 1B | Day-9 buyers could be watched through first renewal for early churn/refunds; directional only (alias m10) | Assumed | Low | Unknown | P2 | Pending; Unresolved |

## Materiality Lock
No Material Friction. All three recommend Rerun; the 1B challenges refine the rerun design and were resolved above; the remaining unknowns are business thresholds and facts not in the summary, which more debate cannot supply. No locked issues, Iteration 2 skipped. 1C skipped (no Shempomatic). Iteration 3 runs because F-01 and F-02 remain unresolved P0 operational flaws in the measurement.

---
## 1B: larrynator

# Larrynator: 1B critique of Curlytron

Calculations are by hand. Rechecked and matching: chi-square about 30, the relative lift interval of +0.7% to +13.5%, and about 80% power for a 5% lift at 187,000 per arm.

## Challenges

1. **F-05 (c4, and the same coupling in c1):** "c1 affects it" needs a narrower statement. Revenue per visitor / conversion = revenue / buyers, so the visitor denominator cancels, and losing only non-buyers cannot produce the -8% (assuming both rates use the same denominator). F-01 can explain it only if buyers are also lost or gained differentially, or the two metrics are recorded differently, so F-05 needs its own check.

2. **F-04 (c2):** A fixed cash window does not unify the plans: at 60 days an annual buyer has paid a year and a monthly buyer two or three bills, so the metric still rewards moving buyers to annual even if 12-month value falls. It can be the primary metric only with a predeclared retention and annual-renewal assumption, or a longer-horizon value estimate, with a rule for how that enters the ship decision. My own 60-day suggestion in 1A has the same gap.

3. **F-04 and F-02 (c2 with c3):** c2 makes revenue the deciding metric, but c3 sizes the run on conversion. A 28-day run can be adequate for conversion and still leave a revenue interval too wide to clear the tolerance, so the plan needs revenue sizing from buyer-level variance and a predeclared action for "inconclusive" (I propose: do not ship).

4. **F-01 (c1, rebuild condition):** "Every assigned visitor can be rebuilt" assumes an assignment record written before and independently of page render and event logging. The summary does not show that one exists, and counts reconstructed from the same event stream cannot close the gap.

## Registry fidelity (my findings)

- **F-03:** one part of l2 is missing. The headline conversion result (p = 0.03) itself does not meet a Bonferroni bound of 0.0042 over 12 metrics unless conversion was predeclared as primary, which is not stated. F-02 and F-03 as worded carry only the early stop and the mobile segment. Please add it to F-03.
- F-01, F-01a, F-02, F-04, F-06, F-07 and F-08 keep my meaning.

## New compact finding

- **n1** (basis Assumed gap; confidence Medium; suggested P1; reachability Unknown): net revenue per assigned visitor over a follow-up window requires renewals and refunds to join back to the original arm. No such visitor-to-account linkage is described, and any linkage loss that differs by arm would bias the rerun's primary metric. Related to F-10 but distinct: F-10 is about double exposure, this is about attribution. Check: before enrollment, trace test purchases and refunds in both arms to their assignment.

## Recommendation

**Rerun**, unchanged. Sharpened: a ship needs balanced arms, and the predeclared net-revenue criterion, including its stated retention assumption, must be met. A conversion win alone, or an inconclusive revenue interval, does not ship.

---
## 1B: curlytron

# curlytron 1B (cross-critique of moebot)

## Challenges
- **F-01 / F-01a (rerun step 1, "A/A or live split-ratio check"):** An A/A serves no new page, so it cannot reproduce treatment-specific load, redirect or logging loss and could pass while the fault remains. Bypass: record assignment server-side before either page renders, analyze every assigned visitor, and monitor the split in the real A/B by device and day. A lost render then stays in the denominator (Proposed; whether the platform supports this is unknown).
- **F-04 (follow-up "35 days or more after last enrolment"):** A calendar cutoff gives early enrollees more monthly bills than late ones. Fix the same window per visitor from assignment (for example 35 days, Provisional), which also lets the analysis close on a known date; it sees only one renewal, so it gates early churn and not lifetime value.
- **F-02 / F-01 ("To extend" if counts are a logging artifact):** A sequential method chosen after seeing day 9 does not repair a look that already stopped the test. A repaired count permits re-description of the old data, but I would not extend it into a confirmatory result.
- **F-06 ("To drop: ... or no conversion gain, or the business cannot wait"):** This conflicts with moebot's own plan, where net revenue is primary and conversion secondary: a price rise could earn more per visitor with flat conversion. Inability to wait is a reason not to ship yet, and is not evidence that the page is harmful.
- **F-08 ("does not require a factorial design"):** I agree for the package decision. A single extra arm (annual-first, current price) is still a cheap-to-reverse fallback with no price cohorts or grandfathering (F-11), at about 125,000 per arm over 28 days instead of 187,000; worth it only if the team would actually ship layout alone.

I have no material challenge to m1's sensitivity figure, m2, or m4.

## Registry check on my findings
- Meaning kept: c1 (F-01, F-01a), c3 (F-02, F-03), c4 (F-05), c6 (F-07), c7 (F-09).
- c2 is split across F-04 and F-06. Its unmeasured-renewal claim is kept. I suggested P0 and it is registered P1; I accept that if a Decision Gate holds shipping until net revenue per visitor over an equal window, with refunds, is measured. The proposal to make that the single primary metric belongs in that gate.
- c5 (F-08): the registry drops my qualifier that the package can still be decided without attribution. Please keep it, so F-08 does not read as a blocker.

## Recommendation
Unchanged: **rerun**. Sharpened: drop only if a sound rerun puts net revenue per visitor below the margin agreed in advance, or a guardrail breaches its limit. Flat conversion alone is not enough.

## New material findings
None.

---
## 1B: moebot

# moebot 1B: informed cross-critique

## Challenges to Larrynator
- **F-01a (rerun item 1, "A/A or assignment-count check must pass at 50/50"):** an A/A serves the same page to both arms, so it cannot catch loss caused by the new page itself, such as slow render, redirect or a client-side failure. The gate also needs server-side assigned versus recorded counts for the real treatment page, by device and browser, plus a live split-ratio alarm during the rerun. My 1A item 1 had the same weakness.
- **F-01 (re-analysis path, "fully reconstructed by assigned visitor, with no difference in exposure"):** if the client never loaded or never logged, the assignment log may hold neither exposure nor a usable conversion join, so treat this path as unlikely rather than a planned fallback. Even a perfect reconstruction leaves F-02 in place, so it cannot by itself support shipping.
- **F-02 (sizing, "about 101,000 visitors per arm, about 15 days"):** that figure is sized on the suspect +7.1%, which the same item says not to do, and it is only a conversion floor. A team that reads "15 days" will schedule 15 days, so the plan should say at least 28 days of enrolment, with revenue power still Unknown.
- **F-04 (60-day follow-up):** "follow-up continues after enrolment closes" leaves out the operating cost. Enrolled buyers must keep their arm's price through every renewal in the window, billing must support two prices, someone must own that, and a decision lands about 90 days after start with 28 days of enrolment.
- **F-06 (ship and drop rules):** "meets the primary metric" and "interval excludes the minimum acceptable effect" do not say what happens when the interval straddles the margin. That is a likely result for noisy revenue per visitor (Inferred, variance not given), and without a predeclared action the growth and finance dispute restarts.

## Registry check
- F-01, F-01a, F-02, F-03, F-06, F-08, F-09 and F-11 keep my meaning.
- **F-04 / F-05:** my m3 blast radius is not carried. Renewal or churn harm would show a billing cycle or more after a full rollout, when buyers already hold the new prices, so rollback leaves two price cohorts. Please add it to F-04 or F-11, because it is why shipping is costly to undo.
- **F-10:** my m7 also said a rerun may re-enrol returning visitors who already saw a price in this test. The registry row drops that. It is minor (Assumed, Low).

## New compact findings
- **m9. No rule for an inconclusive rerun.** Name the decision owner, the non-inferiority margin and the default action (my suggestion: keep the current page) before start. Basis: Inferred from task.md:11 and 16. Confidence Medium. Suggested P1.
- **m10. The day-9 cohort is still usable for follow-up.** Its buyers can be watched through their first monthly renewal (about day 30 to 39) for early churn, refunds and support signals, at no new exposure. It is directional only, because F-01 and F-02 apply, and it must not be used as grounds to ship. This assumes these buyers can still be identified by arm. Basis: Assumed. Confidence Low. Suggested P2.

## Recommendation
**Rerun**, unchanged. Sharpened:
- Fix the recording path and prove it on the real treatment page first.
- Predeclare the inconclusive outcome (m9).
- If the business will not run two billed prices for the follow-up window, say so now. The choice is then to ship with the renewal risk explicitly accepted by a named owner after a clean conversion and revenue read, or to drop. It should not be settled by quietly shortening the window.
