**Do not replace the fraud rules next week. At the tested setting the new model would flag about twice as many payments as your reviewers can handle, and would lose money against the current rules.** Keep the rules deciding and run the model alongside them in record-only mode. This rejects the switch at this setting, not the model.

## Why

**1. The review queue would overflow.** Applying the test rates to 2 million payments a month (0.2% fraud, 30-day month):

| Per month | New model | Current rules |
| --- | --- | --- |
| Payments flagged | 63,640 (about 2,121 a day) | 23,200 (about 773 a day) |
| Fraud caught | 3,760 | 3,240 |
| Genuine payments held | 59,880 | 19,960 |
| Flags that are really fraud | 5.9% | 14.0% |

Against a capacity of about 1,000 reviews a day, roughly 1,100 held payments would pile up daily. Real fraud and genuine customers would wait in the same growing queue.

**2. It costs more than it saves.** The 520 extra frauds caught are worth $44,200 a month, while 40,440 extra reviews cost $101,100: a net loss of about $56,900 before any lost customers. This assumes every flag is reviewed, review stops the fraud, and the $85 average applies to the extra catches. Hiring reviewers would not make this setting pay.

**3. "Right 97% of the time" will not hold in live traffic.** It comes from a test set that was half fraud. At 0.2% fraud, the figure is about 5.9%.

**4. "94% against 81%" is not a like-for-like comparison.** The model also flags 3% of genuine payments against the rules' 1%. Which catches more at the same review load is unknown.

**5. The test is probably flattering, by an unknown amount.** The flagging threshold was chosen on the test set itself, and training and test payments come from the same January to June months. Later months and the holidays are untested. The readout also does not say how test payments were labelled, so undetected fraud may be counted as genuine.

## What to do

**Now**
1. Confirm that the system can store each live payment's model score, then start the record-only run. Fix the model and threshold using one period and judge them once on a later one. Choose the threshold for live fraud rates, review capacity and cost.
2. Compare the rules' actual daily flag count with the 773 predicted above. A large gap means these projections need redoing.

**Before the model holds any payment**

The head of payments should set a decision date that leaves time to rehearse switch-off before the holidays. By then, all of these must be true, and missing data counts as not met:

- **Evidence:** the later-period result uses a labelling method the fraud lead accepts, with enough time for fraud reports to arrive.
- **Capacity:** peak-day flags, including a holiday estimate, fit within 1,000 less a safety margin. This applies to the model alone if it replaces the rules, or to the combined load if it adds to them.
- **Catches:** on the same payments, it catches at least as much fraud as the rules, by both count and dollars.
- **Money:** the value of extra catches exceeds the cost of extra reviews plus an agreed allowance for lost customers. Nobody has measured that loss, and a record-only run cannot. Set an allowance or measure it in a small, controlled live trial that meets the other conditions here.
- **Held payments:** switch-off has been rehearsed, and there is a rule for who releases or reviews payments already held, in what order and by when. Turning the model off does not clear them.
- **Live limits:** someone on call can revert to the rules without further approval if set limits on unreviewed holds, oldest hold, daily flags or complaints are crossed. These are checked at least daily.

**After first live use**
- Start with a limited share of traffic, if the system supports that, and widen only while the live limits hold.
- Holiday behaviour cannot be tested before the season, so do not treat earlier results as covering it. Retire the rules only on live evidence.

## What would change this

- A later-period result at a stricter threshold that meets the capacity, catch and money conditions would support switching in stages.
- If full replacement fails, a possible alternative is to keep the rules and add only the model's highest-scored extra flags, under a daily cap. Each added hold needs more than about a 2.9% chance of being fraud to repay its review, more once customer loss is counted. This means maintaining two detectors and needs its own test.
- Far more review capacity would remove the backlog, but not the loss at the current threshold.

## Basis

This rests only on the supplied summary, with the arithmetic recalculated; no data, model or system was examined or run, and the proposed checks have not been carried out. The biggest unknown is how the model performs on later live payments at a load your team can handle. A fuller review record with the detailed findings and checks is available on request.
