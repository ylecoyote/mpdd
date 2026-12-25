# Larrynator 1A

Verdict: do not switch at the tested threshold next week. This rejects the operating point, not necessarily the model. Run it record-only beside the current rules.

Live base (supplied): 2,000,000 x 0.2% = 4,000 fraud and 1,996,000 genuine per month. Assumed: test flag rates carry over to live traffic, 30 review days per month, and a review stops the fraud it is shown.

## Expanded findings

**L-1 (suggest P0; High confidence; arithmetic Observed, live transfer Assumed): the switch exceeds review capacity by about 2x.**
- Anchor: flags 4,700/5,000 = 94% of fraud and 150/5,000 = 3% of genuine; capacity "about 1,000 payments a day".
- New: 3,760 + 59,880 = 63,640 flags/month = 2,121/day. Current rules (81%, 1%): 3,240 + 19,960 = 23,200/month = 773/day.
- Invariant violated: holds created per day <= reviews per day, since a flagged payment "is held until a person reviews it".
- Failure: the unreviewed queue grows about 1,121/day, about 33,600 held payments after 30 days. Genuine customers wait without bound, and the 94% catch figure says nothing about what happens to the queue. Any holiday volume rise (Assumed) makes it worse.

**L-2 (suggest P0; High; Observed arithmetic): "right 97% of the time" is a property of the 50/50 test set, not of live traffic.**
- Test: 4,700/4,850 = 96.9%. Live: 3,760/63,640 = 5.9%, so about 16 of every 17 held payments are genuine. Current rules: 4,050/4,100 = 98.8% on test, 3,240/23,200 = 14.0% live.
- The headline omits that the new model is worse than the rules on precision, with 3x the genuine-payment flag rate.

**L-3 (suggest P0; High on the arithmetic, Medium on the net): at this threshold the switch loses money even before customer loss.**
- Extra fraud caught: 3,760 - 3,240 = 520/month x $85 = $44,200.
- Extra reviews: 63,640 - 23,200 = 40,440 x $2.50 = $101,100. Net about -$56,900/month.
- 77.8 extra reviews per extra fraud caught = $194 per catch against $85 of loss avoided.
- This assumes all flags get reviewed. Capacity says they cannot, so the real outcome depends on an overflow rule that is not supplied.

## Compact findings

- **L-4 (P1; Observed):** 94% vs 81% compares different false-flag rates (3% vs 1%), so it does not show which system ranks fraud better. Need the model's catch rate at a matched 1%. To stay within 30,000 reviews/month while keeping 94% catch, the genuine flag rate would have to be <= (30,000 - 3,760)/1,996,000 = 1.31%. Catch at that rate is unknown.
- **L-5 (P1; Observed practice, Inferred bias):** the threshold "did best on the test set", so 94% and 3% are selected on the data that reports them and are likely optimistic. "Best" is also undefined, and on a 50/50 set it does not price the live base rate, the capacity or the $2.50/$85 costs. Choose the threshold on separate data against live prevalence and capacity, then measure once on untouched data.
- **L-6 (P1; Observed design, Inferred risk):** training and test both come from January to June. Nothing shows performance on later months or in the holiday season.
- **L-7 (P1; Observed gap):** customer loss from holds is unmeasured, and the switch raises genuine holds from about 19,960 to 59,880/month.
- **L-8 (P2; Assumed):** $85 is an average over fraud that gets through. The value of the extra 520 catches may differ.

## Proposal (Proposed, not executed)

Record-only run of the model beside the rules, holding only what the rules hold.
- First Principles: the needed invariant is live evidence on flag volume and catch rate before the model can hold money. This contains the risk and does not fix the threshold.
- SRP: the rules remain the only authority that holds payments.
- DRY: no second hold policy is created.
- Measures: model flags/day at several thresholds (visible within days); catch at matched genuine-flag rates; model-only flags that later prove to be fraud. The delay before fraud is confirmed is not supplied, so catch rates may be incomplete within seven weeks. Labels on payments the rules held also come from review, while passed payments rely on later reports, which can bias the comparison.
- Gate for any switch: flags <= 1,000/day including a holiday peak margin, and extra fraud caught x $85 > extra reviews x $2.50. If the gate is not met by the holiday season, keep the current rules.

Cheap check now: compare the rules' actual daily flag count with the predicted 773. A large mismatch means the test rates do not transfer and the figures above need rework.
