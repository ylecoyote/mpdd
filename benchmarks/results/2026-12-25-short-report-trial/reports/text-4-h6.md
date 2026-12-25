# Fraud model readout: decision

**Do not replace the rules next week. At its tested setting, the new model would flag about twice as many payments as the review team can handle.** Keep the rules deciding, have the system record what the model would flag without holding anything, and decide again before the holiday season. If the conditions below are not met by then, keep the rules through the season.

## Why

These are monthly estimates for live traffic. They assume the test flag rates carry over, and use a 30-day month.

| | New model | Current rules |
| --- | --- | --- |
| Fraud flagged | 3,760 | 3,240 |
| Genuine payments held | 59,880 | 19,960 |
| Flags per day (capacity about 1,000) | 2,121 | 773 |
| Share of flags that are fraud | 5.9% | 14.0% |

- **The review queue would not keep up.** About 1,121 more payments would be left waiting each day, roughly 33,600 after 30 days. Genuine customers and real fraud would sit in the same queue, and no rule is given for a payment nobody reaches. Any model setting used live must fit within review capacity, including the busiest day.
- **"Right 97% of the time" is true only of the half-fraud test set.** At the live mix, about 6 flags in 100 would be fraud, worse than the rules. Replace the line with: "On a half-fraud test set, 97% of flags were fraud. In live traffic we estimate 5.9%, against 14.0% for the current rules."
- **At this setting the switch loses about $56,900 a month, before any lost customers.** The 520 extra frauds caught save $44,200, while 40,440 extra reviews cost $101,100. Hiring does not fix it: even if the spare reviews within current capacity cost nothing, those above capacity would cost about $84,100. This assumes every flag is reviewed, review stops the fraud, and the $85 average applies to the extra frauds.
- **The test does not show which system is better.** The model wrongly flagged 3% of genuine payments and the rules 1%, so 94% and 81% are not a like-for-like comparison. The model's setting was also chosen on the test payments, which probably flatters it, and training and test payments came from the same months.

The strongest point for the model is that it did catch more fraud. A stricter setting might still beat the rules within capacity, although it would probably catch less than 94%. This review rejects the proposed switch, not the model.

## What to do

### Before the model replaces the rules

1. **Start recording now.** Keep the model's score, the rules' decision, amount, model version, review results and later fraud reports. A model failure must not affect payments.
2. **Check the basis.** The data team explains how test payments were labelled, and that method is acceptable to whoever leads fraud. Compare the rules' actual daily flags with the estimated 773; a large mismatch means the figures above need rework.
3. **Run a fair test.** Fix the model and its setting first, then judge them once on later payments. Allow time for fraud reports to arrive. Missing labels count as a fail.
4. **Fit the queue.** The busiest day, including a holiday estimate, stays within 1,000 flags less an agreed safety margin.
5. **Catch at least as much.** The model matches or beats the rules on both number and dollar value of frauds.
6. **Pay for itself.** The value of any extra fraud caught exceeds extra review cost plus an allowance for lost customers. The head of payments sets that allowance, since recording alone cannot measure it.
7. **Be able to back out.** Rehearse switching off. Every payment already held has someone to release or review it, in a set order and by a deadline.
8. **Watch it live.** Set limits for unreviewed holds, age of the oldest hold, daily flags and complaints. A named person can switch the model off without further approval.
9. **Face the holiday gap.** A test before the season cannot show how the model behaves during it. The head of payments either accepts that risk explicitly or keeps the rules until afterwards.

The head of payments should set a decision date now, early enough to rehearse the switch-off. Anything unmet or unknown on that date means the rules stay.

### After a switch is approved

- **Start small if the system allows it:** use a limited share of payments and widen only while the live limits hold.
- **Retire the rules** only on live evidence.

### If replacement fails the test

Consider keeping the rules and adding holds for only the model's highest-scored payments, within a daily limit. It must pass its own version of the tests above, each added group of holds should be more than about 2.9% fraud (more once lost customers are counted), and someone must own running both systems.

## What would change this

- On later payments, the model catches more fraud than the rules, by number and value, at a flag volume the team can review.
- Actual live flag rates turn out far lower than the test implies.
- Review capacity or cost, or the loss per missed fraud, differs substantially from the figures supplied.

## Basis

This rests on the supplied summary alone: the figures were worked through, but no model or data was examined and none of the proposed checks has been run. The biggest unknown is how much fraud the model catches when limited to a volume the team can review. A fuller record of the findings and disagreements is available on request.
