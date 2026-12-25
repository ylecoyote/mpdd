# Fraud model: do not switch next week

**Recommendation:** keep the current rules, run the model beside them without holding payments, and decide before the holidays on that evidence. At its tested threshold the model would flag about twice what the review team can handle, and would cost more than the rules.

## The headline figures at live volume

The test set was half fraud, but live traffic is about 0.2% fraud. "Right 97% of the time" therefore does not carry over. Applying the test catch and false-flag rates to 2 million payments a month (4,000 fraudulent):

| Per month (30 days) | New model | Current rules |
| --- | --- | --- |
| Fraud caught | 3,760 (94%) | 3,240 (81%) |
| Genuine payments held | 59,880 (3%) | 19,960 (1%) |
| Total flags | 63,640 | 23,200 |
| Flags per day (capacity 1,000) | about 2,120 | about 770 |
| Share of flags that are fraud | **5.9%** | 14.0% |
| Review cost | $159,100 | $58,000 |
| Loss from missed fraud | $20,400 | $64,600 |
| **Total** | **$179,500** | **$122,600** |

- **About 16 of every 17 payments the model holds would be genuine.**
- **The team cannot keep up.** The excess is about 1,100 payments a day. They would wait in a growing queue or need some other handling, which the summary does not describe.
- **The extra catches cost more than they save.** The model catches 520 more frauds, worth $44,200, for $101,100 more in reviews: about $194 per extra fraud caught, against an $85 loss.
- **Customer harm is not counted.** About 39,900 more genuine payments would be held each month, and nobody has measured how many customers leave as a result.

The costs assume every flag is reviewed (which the model's volume would not allow), reviewers correctly stop all flagged fraud, and missed fraud costs the $85 average.

## Why the test does not settle which is better

- **Different strictness.** The model flags 3% of genuine payments and the rules 1%. Some or all of its higher catch rate may come from flagging more. The summary does not compare them at the same false-flag rate or review volume.
- **Threshold chosen on the test set.** The reported results are likely optimistic for new data.
- **No later period.** Training and test payments both come from January to June. This does not show how the model does on later months or in the holiday season.

The model may still be the better detector. At a stricter threshold it could beat the rules, but the summary cannot show that. To fit 1,000 reviews a day at current volume while still catching 94%, its false-flag rate would need to be about 1.3% or lower, against 3% now. Raising the threshold will probably lower the catch rate too.

## What to do in the seven weeks

1. **Now:** keep the rules in control and record the model's score for every payment, not only whether it was flagged, so other thresholds can be tested.
2. **Agree the pass criteria before looking at results.** At the same review volume as the rules, the model should catch more fraud, both by count and by dollars. Its flags must fit within 1,000 a day at expected holiday peaks, and its total cost must be lower.
3. **Choose the threshold on one stretch of live data and judge it on a later one.**
4. **Check payments only the model flags.** Review a random sample, using spare capacity (about 230 a day on average), without holding them. Otherwise the comparison may be tilted toward fraud the rules already find.
5. **Set a decision date about two weeks before the season.** Switch only if the criteria are met; otherwise keep the rules through the holidays. Some fraud may not be confirmed by then, so ask how long confirmation takes.

Also check holiday volume for the current rules: at about 770 flags a day, a rise of roughly 30% would take them past capacity too.

## Questions for the data team

- What are the catch rates at a 1% false-flag rate, or at 1,000 flags a day?
- How were test payments labelled as fraud or genuine? Could the current rules' decisions have influenced the labels?
- What happens today to a flagged payment that cannot be reviewed in time?

## Suggested reply to the head of payments

> We shouldn't switch next week. At live fraud levels the model as tested would hold about 2,100 payments a day against a review capacity of 1,000, about 94% of them genuine, and would cost about $57,000 a month more than today's rules. We can run it alongside the rules now and make the call before the holidays.
