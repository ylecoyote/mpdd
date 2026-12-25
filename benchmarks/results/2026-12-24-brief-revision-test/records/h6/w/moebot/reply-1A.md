# Moebot 1A (Strategy mode; source: task.md only)

Recommendation: do not replace the rules next week. Keep the current rules deciding, run the model in record-only mode, and re-decide before the holiday season. This rests on the supplied figures plus the assumptions stated below.

Working base (Inferred; assumes test hit and false-flag rates carry to live traffic, 30-day month): 2,000,000 x 0.2% = 4,000 fraud and 1,996,000 genuine payments a month.

| Per month | New (94% / 3%) | Current (81% / 1%) |
| --- | --- | --- |
| Fraud flagged | 3,760 | 3,240 |
| Genuine flagged | 59,880 | 19,960 |
| All flags | 63,640 | 23,200 |
| Flags per day | 2,121 | 773 |
| Share of flags that are fraud | 5.9% | 14.0% |

## Expanded findings

**M-1. The review queue breaks on day one (suggest P0; Inferred, High confidence).**
- Anchor: "can handle about 1,000 payments a day"; new-model flags are 63,640 / 30 = 2,121 a day, 2.1 times capacity. Current rules: 773 a day.
- Failure: flagged payments are held until reviewed, so about 1,121 more holds a day are left waiting, about 7,800 after one week and 33,600 after 30 days. The queue does not drain while volume stays at this level. A backlog holds genuine customers' money (about 94 of every 100 flags are genuine), and real fraud waits in the same queue.
- Blast radius: all flagged customers, not only the extra ones, unless the queue is prioritised (not stated). Any holiday volume rise would worsen it (Assumed: volume rises then).

**M-2. The 97% figure does not describe live operation (suggest P0; Observed arithmetic, High confidence).**
- Anchor: 4,700 / (4,700 + 150) = 96.9% holds only on a half-fraud set; "In live traffic, about 0.2%".
- Failure: 3,760 / 63,640 = 5.9%, about 1 flag in 17 is fraud, not 97 in 100. Anyone who staffs, budgets or writes customer messaging from "right 97% of the time" is wrong by about 16 times. The readout also omits that false flags triple (1% to 3%).
- Blast radius: the adoption decision itself, plus staffing.

**M-3. At this threshold the extra catches cost more than they save (P1; Inferred, Medium-High).**
- Anchor: $2.50 per review, $85 per missed fraud.
- Extra fraud caught: 520 a month x $85 = $44,200. Extra reviews: 40,440 x $2.50 = $101,100. Net about $56,900 a month worse, about $194 of review per extra fraud stopped, before any customer loss (unmeasured).
- Assumes reviewers stop every flagged fraud and that $85 applies to the extra frauds caught. This also assumes all flags get reviewed, which needs more than double the current capacity.
- Consequence: hiring to clear the queue does not rescue this setting.

## Compact entries

- **M-4** (Observed): "threshold was picked as the one that did best on the test set", so 94% / 3% are optimistic by an unknown amount; "best" by what measure is not stated, and on a half-fraud set it need not be best at 0.2% with a capacity limit. A threshold must be chosen on separate data against live mix, review capacity and cost.
- **M-5** (Inferred; size Unknown): train and test come from the same January-June months, so nothing shows performance on later months or the holiday season, when fraud and buying patterns may differ.
- **M-6** (Observed gap): the comparison is at different false-flag rates, so it does not show the model is better than the rules at equal review load. It may well be: a higher threshold could beat 81% at 1% false flags, but no curve was supplied. This is the measurement that could reverse "no" into "yes"; do not reject the model itself.
- **M-7** (Observed): customer loss from held genuine payments is unmeasured, and the new setting would hold about 39,900 more genuine payments a month.
- **M-8** (Assumed risk): the deadline (holiday season, seven weeks) invites a cutover at the worst time to learn about queue failure. No rollback trigger, backlog limit or owner is stated.
- **M-9** (Unknown): fraud counts are not value. Whether the model catches the expensive frauds cannot be told from counts and one average.

## Cheapest path (Proposed, not executed)
Record model scores alongside the rules (the facts say the system supports it), for about 4 weeks of the 7. Keep scores, not only flag yes/no, so thresholds can be replayed. Pass to switch only if, at the chosen threshold on payments after the threshold was fixed: (a) combined daily flags stay at or under 1,000 on the peak day, with headroom the owner sets; (b) it catches more fraud than the rules at that load, by count and by dollars. Limit to state plainly: payments that the rules do not hold and the model would have flagged get their fraud label only when a loss or dispute surfaces, so recent weeks will be incomplete at decision time. If the data cannot mature in time, keep the rules through the holidays. A held-out re-test of the threshold on newer data can start now.

No remediation principle check needed beyond this: record-only scoring uses an existing capability and adds no new decision authority. Running both as blocking rules would add to the queue and is not proposed.

Inspected: all of task.md. Not inspected: model, data, review process; none supplied.
