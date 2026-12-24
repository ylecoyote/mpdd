# Larrynator, Iteration 1A (independent analysis)

Strategy mode, focused, release stage. Source is the summary in task.md only. Priorities are suggestions. All checks are proposed, not run.

## Expanded findings

### L-1. Sample ratio mismatch (suggested P0)
Basis: counts Observed (task.md:8). The mismatch is computed. Its cause is unknown. Confidence: High that the split departs from 50/50, Low on direction of bias.

- **Anchor:** 50/50 intended; 61,200 control vs 59,300 treatment. Total 120,500, expected 60,250 per arm. Chi-square = 2 x 950^2 / 60,250 = 29.96 (1 df), z = 5.47, p of about 4e-8.
- **Invariant violated:** arms must be comparable random samples of visitors, and recording must not depend on the arm.
- **Failure state:** if the new page loses non-buyers before they are recorded (load failure, redirect, late event firing), treatment conversion is inflated. Illustration (Assumed): add back the 1,900-visitor gap to treatment, all non-converting. Treatment = about 1,969 / 61,200 = 3.22%, lift +3.8% instead of +7.1%, z of about 1.2, p of about 0.25. Other loss patterns could move the result either way.
- The reported p = 0.03 and the revenue figures cannot be relied on until the cause is found.

### L-2. The significance claim does not survive how it was obtained (suggested P1)
Basis: stop and comparison counts Observed (task.md:9, task.md:12). Absence of a sequential design is Assumed. Confidence: High.

- **Anchor:** planned 28 days, stopped day 9 on reaching significance.
- **Invariant violated:** a fixed-horizon p-value holds its error rate only if the stopping time does not depend on the result.
- **Failure state:** repeated looks raise the false-positive rate above 5%. For scale, an O'Brien-Fleming-type boundary at 9/28 = 32% of the information needs z of about 3.5 (p of about 0.0005). Observed z is about 2.17 (my recomputation: difference 0.22 pp, SE 0.102 pp, p = 0.030, 95% interval about +0.02 to +0.42 pp).
- 12 metrics and 6 segments give up to 72 comparisons if fully crossed, with about 3.6 nominal "hits" expected under no effect (comparisons are correlated, so this is rough). Whether checkout conversion was the pre-declared primary metric is unknown.
- 9 days also weights two weekdays twice.

### L-3. The measured outcomes cannot answer the pricing question (suggested P1, holds ship and drop by gate)
Basis: Observed (task.md:11, task.md:13-14); consequence Inferred. Confidence: High.

- **Anchor:** only first-purchase revenue; refunds, later plan mix, renewals and support are unmeasured. Annual bills once, monthly every 30 days.
- **Invariant violated:** the decision quantity is revenue per visitor over a common horizon, net of refunds. First-purchase revenue compares unlike cash flows when plan mix differs.
- **Failure state:** ship could lose money through refunds or churn after an 8% price rise. Drop could discard a gain, because monthly buyers keep paying after day 30.
- **Oddity to explain:** revenue per converter = 4.12 / 0.031 = $132.90 control vs 4.05 / 0.0332 = $121.99 treatment, -8.2%. This is despite a higher monthly price and annual shown first. Possible causes are a shift toward monthly or cheaper plans, discounts, or a data fault. Plan mix at first purchase is not reported.
- The -1.7% has no interval, so it is neither evidence of harm nor of no harm. The finance lead's case is not established either.

## Other material findings (compact)

- **L-4** Mobile +9% is a post-hoc pick from 6 segments, with no n, p or interval (task.md:12). Inferred, High confidence. It should not support shipping. P1.
- **L-5** Two changes are bundled, annual-first layout and an 8% monthly price rise (task.md:7). Their effects cannot be separated, and one may be masking harm from the other. Observed, High. P2 unless the business wants to ship only one.
- **L-6** Assignment is "by visitor" (task.md:8). Whether a returning or cross-device visitor can see both prices is unknown. Assumed risk, Low confidence. P2.

## Provisional recommendation: RERUN
Not ship, not drop. Extending the current test would pool more data through an assignment or logging path that is demonstrably off.

1. Find and fix the cause of the mismatch. A short A/A or instrumentation check should show a split consistent with 50/50.
2. Rerun for the full 28 days with no early stop (or with a pre-declared sequential rule). Declare one primary metric, net revenue per visitor over a stated horizon, with refunds, plan mix and support contacts as guardrails.
3. Follow buyer cohorts long enough to see at least the first monthly renewal (day 30 or later). Annual renewal will stay unobserved, so state the assumption used for it.

Power note (Assumed: same traffic and baseline): detecting a 7% relative lift on 3.1-3.3% conversion at 80% power, two-sided 5%, needs roughly 103,000 per arm. 28 days at about 13,400 visitors/day gives about 187,000 per arm. Revenue power cannot be computed without its variance.

## What would change it
- **To extend instead:** the mismatch is traced to a cause independent of visitor behaviour and arm (for example, a symmetric counting filter), and corrected data is balanced. Then run the original test to 28 days, treating the day-9 look as spent.
- **To ship:** a clean split, the full horizon, and an interval for net revenue per visitor whose lower bound clears a margin set in advance by growth and finance, with guardrails within limits.
- **To drop:** the clean rerun shows net revenue per visitor below that margin, or refunds/churn/support beyond limits.
