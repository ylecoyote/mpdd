# Curlytron 1A (independent; no peer output seen)

Advice: do not replace the rules next week. Keep the rules deciding, record the model's flags beside them, and re-decide before the holiday season.

Arithmetic base (Assumed: test-set catch and false-flag rates carry to live traffic; 30-day month). 2,000,000 x 0.2% = 4,000 fraud and 1,996,000 genuine payments per month. New: catch 4,700/5,000 = 94%, false flag 150/5,000 = 3%. Rules: 81% and 1%.

## Expanded findings

**C-1 (suggest P0). The switch overruns review capacity and the "97% right" claim does not survive live mix.** basis: Inferred from Observed figures; confidence High.
- Anchor: "When it flags a payment, it is right 97% of the time"; "half fraud"; "about 0.2%"; "about 1,000 payments a day".
- Chain: 97% = 4,700/4,850 at 50% fraud. Live: new flags 3,760 + 59,880 = 63,640/month (about 2,120/day), right 5.9% of the time. Rules: 3,240 + 19,960 = 23,200/month (about 770/day), right 14.0%. Capacity is about 30,000/month, so the new model exceeds it by about 33,600/month (about 1,120/day).
- Impact: held payments pile up. What happens to an unreviewed hold is not supplied. If only about 30,000 of 63,640 flags get reviewed, in no useful order, about 47% of the model's 3,760 fraud catches are reviewed (about 1,770), below the rules' 3,240. Ordering by score would change this by an unknown amount.

**C-2 (suggest P0). Even with unlimited reviewers, the extra catches cost more than they save.** basis: Inferred; confidence Medium-High.
- Anchor: "$2.50" per review; "$85" per missed fraud; table rows of flagged counts.
- Chain: switching adds 520 catches (3,760 - 3,240) x $85 = $44,200/month, and 40,440 flags x $2.50 = $101,100/month. Net about $56,900/month worse, before any customer loss (unmeasured). The extra flags are right 520/40,440 = 1.3% of the time; a review pays for itself only above $2.50/$85 = 2.9%. Hiring to clear the queue therefore does not rescue this threshold.
- Limits: assumes review stops every flagged fraud and that $85 applies equally to the fraud each system catches. This rejects this threshold, not the model.

**C-3 (suggest P1). Lateral option: the choice need not be replace-or-not. Use the model to fill the reviewers' spare capacity.** basis: Inferred/Assumed; confidence Medium for the mechanism, unknown benefit.
- Anchor: rules flag about 23,200 against about 30,000 capacity; "rules can stay in place beside the model"; "record what the model would have flagged".
- Mechanism: (1) now, record-only: rules alone hold payments; log the model's score for every payment. (2) Send a random sample of model-only flags to review in the spare slots, without holding the payment, so their truth is measured instead of waiting on later fraud reports (assumes a review can be done on an unheld payment). (3) If that shows model-only flags are right well above 2.9%, later let the rules hold as now and add holds only for the highest-scored model-only payments, up to the spare of about 6,800/month (about 220/day), with the added holds switched off if the queue exceeds a set limit.
- Impact: catches can only add to the rules' 3,240 at bounded workload. How many is unknown: overlap between the two systems' flags and precision at high scores are not supplied. Holiday volume may consume the spare slots.
- Principle check: requirement is more fraud stopped within fixed review capacity. One owner (the hold decision) must combine rule and score and enforce the cap; two independent holders would compete for the queue. Running rules and model side by side is deliberate independent detection, not duplicated policy; obligation is maintaining both, owner and retirement condition to be named (retire rules only if the model beats them at equal flag volume on live data).

## Compact entries

- **C-4** "94% vs 81%" compares different strictness: false-flag rate 3% vs 1%. The model's catch rate at the rules' 1% (or at equal flag volume) is not supplied, so which system is better is unknown. Observed; High; P1.
- **C-5** "threshold was picked as the one that did best on the test set": 94%/3% is tuned on the data that reports it, so likely optimistic. "Best" is not defined, and on a half-fraud set it need not suit 0.2% traffic. Re-pick on separate data at live mix, against cost and capacity. Observed fact, Inferred effect; High; P1.
- **C-6** Test payments are from the training months (January to June). Performance on later traffic, including the holiday season in seven weeks, is untested; fraud and genuine behaviour may shift. Observed scope, effect unknown; P1.
- **C-7** Customer loss from held genuine payments is unmeasured; monthly genuine holds would go from about 19,960 to 59,880. This adds to C-2's loss with unknown size. Record-only mode cannot measure it, since it holds nothing. Observed; P1.
- **C-8** The holiday deadline argues against a next-week cutover: seven weeks leaves room for a record-only run, and an over-capacity queue would meet peak season. Holiday volume is not supplied. Inferred; Medium; P1.
