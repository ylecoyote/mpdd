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
