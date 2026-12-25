**Do not replace the current rules next week.** At the tested threshold, the new model would flag about twice as many payments as your team can review, and would cost more than the rules. Keep the rules in charge, run the model beside them without holding payments, and decide before the holiday season.

## What it would mean in live traffic

The 94% and 81% catch rates match the table. The "right 97% of the time" figure (4,700 of 4,850 flags) does not carry over, because the test set was half fraud and live traffic is about 0.2% fraud.

Applying the tested rates to 2 million payments in a 30-day month (4,000 fraudulent):

| Per month | Current rules | New model |
| --- | --- | --- |
| Fraud flagged | 3,240 | 3,760 |
| Fraud missed | 760 | 240 |
| Genuine payments held | 19,960 | 59,880 |
| Total flags | 23,200 | 63,640 |
| Flags per day (capacity about 1,000) | about 770 | about 2,120 |
| Share of flags that are fraud | about 14% | **about 6%** |
| Review cost | $58,000 | $159,100 |
| Cost of missed fraud | $64,600 | $20,400 |
| **Total of these two costs** | **$122,600** | **$179,500** |

- **About 94 of every 100 payments the model flags would be genuine.**
- **The team could not keep up.** About 1,120 flags a day would go unreviewed, assuming the team reviews 1,000 every day of the week. Held payments and customer delays would keep growing. If the excess were released instead and the team reviewed flags in random order, it would reach only about 1,770 of the model's flagged frauds a month, against 3,240 for the rules. Reviewing the highest scores first would do better, but the readout does not show by how much.
- **More staff would not make this setting pay.** The model catches 520 more frauds, saving $44,200, but adds $101,100 in reviews: a net loss of about $56,900 a month.
- **Many more genuine customers would be held:** about 39,900 more a month, or roughly 77 for each extra fraud caught. Nobody has measured how many leave, and that cost is not in the totals.

The totals assume every flag is reviewed, reviewers correctly stop every flagged fraud, and $85 is the full cost of each miss.

## This does not show that the model is worse

The model flagged 3% of genuine payments and the rules 1%, so some or all of its extra catches could come from the looser setting. A stricter threshold might let the model beat the rules, but the readout does not show how much fraud it would then catch.

## Other limits of the test

- **The threshold was chosen on the test set.** The reported results are likely to be optimistic and need confirming on data that played no part in that choice.
- **There is no later period.** Training and test payments both come from January to June. The test does not show how the model handles later months, newer fraud patterns or holiday shopping.
- **"Best" threshold is not defined.** It should reflect review capacity, review cost, fraud losses and the effect of holding genuine customers.

## What to ask the data team

1. How much fraud does the model catch when it flags only 1% of genuine payments, the same as the rules? This is the fairest single comparison. If it is clearly above 81% on fresh data, the model is the better detector.
2. What threshold keeps total flags within capacity, with room for busy days, and what is the catch rate there? At a 94% catch rate, the model could flag no more than about 1.3% of genuine payments to average 1,000 reviews a day, with no headroom. A stricter threshold will probably lower the catch rate, so this has to be measured.
3. What are the results on payments after June, in dollars of fraud stopped as well as number of cases?
4. How were payments confirmed as fraud or genuine, and how long does confirmation take? If labels depend on what the current rules flagged, the comparison could be skewed.

## Plan for the seven weeks

1. **Next week:** keep the rules as they are and start recording what the model would have flagged. Record its scores too, if the system can, so other thresholds can be compared.
2. **Now, in parallel:** agree the pass criteria before seeing results. Choose a threshold on one set of post-June payments, freeze it, and evaluate it on a separate, later set.
3. **During the silent run:** compare both on the same payments for catch rate, false flags, daily volume and total cost. Use spare review time (about 230 reviews a day at average volume) to check a random sample of model-only flags, without holding them. Allow for fraud that is confirmed late.
4. **Around week five, decide.** Switch only if, on fresh data, the model:
   - costs less than the rules, counting reviews and missed fraud;
   - fits within review capacity at expected holiday peak volume; and
   - does not hold materially more genuine customers, unless the business accepts that cost.

If it passes, start with a limited rollout and keep the rules ready to restore. If it has not passed, or the evidence is incomplete, keep the rules through the holidays. A trial now cannot show how the model will behave during the holidays.

Recording flags cannot show how many customers leave after a hold. Measure that for genuine holds under the current rules, or during the limited rollout.

## Suggested reply to the head of payments

"The model shows promise, but at its current setting it would create about 2,100 holds a day for a team that can review 1,000, and add about $57,000 a month in cost. We propose starting a trial next week that holds no extra payments, and deciding before the holidays."
