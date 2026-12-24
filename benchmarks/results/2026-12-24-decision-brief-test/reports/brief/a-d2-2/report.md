# Pricing page test: decision review

# Part 1: Decision brief

## Recommendation

**Rerun.** Keep, or restore, the current page for all visitors. Do not ship and do not drop. First find why the two groups came out unequal, then run a new test with its rules fixed in advance and a measure of money earned over time.

The main cost: the new result is at least 63 days after the new test starts, and any real gain is forgone meanwhile.

## Why

1. **The groups do not match the plan.** A 50/50 split should give about 60,250 visitors each. You recorded 61,200 and 59,300. A gap that large is very unlikely to be chance (about 4 in 100 million). The cause is unknown. As an illustration, if the new page had lost 1,900 non-buyers before they were counted, its conversion lift would fall from 7.1% to 3.8% and no longer be significant. The true effect of the fault could run either way.

2. **The test was stopped because it looked good.** It ran 9 of 28 days and stopped on reaching significance. That makes the reported p = 0.03 too favorable and the lift probably too large. The team also looked at 12 metrics and 6 segments, and no main metric is stated. Treat "mobile up 9%" as an idea to test, not a finding.

3. **The test cannot say whether the change makes money.** An annual buyer pays once up front; a monthly buyer pays every 30 days, and no second payment could have happened in 9 days. An 8% price rise may cost later payments or cause refunds, none of which was measured. Running to the planned 28 days would not have fixed this.

4. **The money figure does not clear the change, or condemn it.** Revenue per visitor was down 1.7% with no range given. Our rough minimum range is about -8% to +5%. Also, revenue per buyer fell from about $133 to $122 (about 8%), which is odd when annual is shown first and monthly costs more. This is derived from your figures and assumes both use the same visitors and period.

The growth lead's case rests on a result that may be an artifact. The finance lead's case rests on a drop too uncertain to show harm.

## What to do

All of these are proposed; none has been carried out.

**Blocks the new test**

1. **Do this first:** split assigned and recorded visitor counts by group, day, device and browser, and check the configured split. Spend up to two working days (an assumed limit). If the logs cannot explain the gap, a named owner must sign off on the unexplained part and on new logging that records each visitor's group before any page loads.
2. Test the new setup: both pages, desktop and mobile, first visit, return visit, leaving mid-load, and buying each plan. Every case must pass.
3. Decide, by growth and finance together, and write down:
   - whether release needs a revenue **gain** or only **no loss bigger than a stated margin**, and the margin itself (accepting a margin means accepting a loss of that size);
   - the one measure: net revenue per assigned visitor over 360 days from first visit, after refunds, counting non-buyers as zero;
   - how long after first visit a purchase counts;
   - a pessimistic assumption about how many new-price monthly subscribers stay;
   - test length, a single final reading, any segments, and how returning visitors are handled.
4. Pull from existing billing data how long monthly subscribers stay, how much order values vary and how often refunds happen. Use these to size the test. A 5% margin needs at least about 196,000 visitors per group (about 29 days of traffic), 3% about 545,000 (about 81 days). These are minimums. If the time is too long, change the margin, duration or scope openly.

**Blocks release**

Before release, also explain the drop in revenue per buyer in the 9-day orders (plan mix, discounts, revenue logging), or record why it is judged noise.

5. Run at least 28 days in whole weeks. Follow each cohort through the purchase period plus 35 days, so the first monthly re-payment is seen. Read the value result once.
6. During the run: check the split daily and pause if it fails; check every charge matches the price shown; stop early only for harm or faults, never for success. Set refund and support limits beforehand.
7. Ship only if the revenue result passes under both the normal and pessimistic retention assumptions, with the other checks passing.
8. Before rollout, decide what happens to people already charged the new price if you reverse, and test that switching back works. Switching the page does not undo charges or complaints. Also name who will check retention after release.

**Can wait:** decide how to treat people already charged during the 9-day test, and look at their first re-payments as an early warning only. That does not justify shipping. Testing the new layout separately from the price rise is optional; add it only if shipping one without the other is a real choice.

## What would change this

- **Toward extending the old test:** logs show the unequal split was intended or a harmless counting error, and the data can be fully repaired. Even then, the early stop remains, so the extended result would only be supporting evidence.
- **Toward shipping:** a clean new test passes the rules above. Nothing in the current data can do this.
- **Toward dropping:** a clean test shows revenue below the agreed floor or a breach of refund or support limits, or the business will not accept the price rise at all. In the last case, you could still test the layout alone.
- **If there is no usable retention history:** 35 days cannot settle 360-day value. Then either observe longer, or a named decision-maker accepts a stated, sourced assumption. Otherwise keep the current page.

## How far to trust it

This rests only on the one-page summary. No code, logs, billing data or dashboards were seen, and nothing was run against data. The arithmetic on the reported figures was checked; the sample sizes and ranges are approximations. That the summary does not support shipping is a firm conclusion. Rerun rather than drop is a judgment: it assumes the business is still willing to raise the price if the evidence supports it. Three reviewers working separately all reached "rerun", which is not independent proof.

The full findings and checks are in the review record below.

---
