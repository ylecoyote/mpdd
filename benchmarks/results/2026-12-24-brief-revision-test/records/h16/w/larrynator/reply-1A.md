# Larrynator 1A (Strategy Mode)

## Recommendation
Release the four-field form. Both conditions of the pre-agreed rule are met, and none of the three objections defeats either one. Confidence High for the rule as written; value beyond the first order is not measured.

Depends on: (1) the supplied counts being accurate; (2) first orders coming from completed sign-ups, so that orders per visitor = completion rate x ordering share (Inferred: the task gives only the share of completed sign-ups).

## Expanded findings

**L-1. The release rule is met on both conditions.** Observed inputs, derived arithmetic (task.md:11, :21-24). Confidence High. Suggested P1 (decides the release).
- Completion: 9,018/20,040 = 45.0%; 10,778/19,960 = 54.0%. Rise 9.0 points against a threshold of 5. Approximate 95% interval (normal, two independent proportions): 8.0 to 10.0.
- First orders per 1,000 visitors: current 9,018 x 0.300 = 2,705; 2,705/20,040 = 135.0. Short 10,778 x 0.275 = 2,964; 2,964/19,960 = 148.5. Rise 13.5 (+10%). Approximate 95% interval: +6.7 to +20.3.
- Validity: random assignment, concurrent arms, same completion definition (task.md:19-21). The last 30-day window closed on 28 April, before the 4 May reading, so both cohorts are complete (task.md:19, :23). Split 20,040/19,960 is consistent with 50/50 (z about 0.4), assuming 50/50 was intended.

**L-2. The Sales objection uses the wrong denominator.** Observed (task.md:11, :15, :23, :24, :28). Confidence High. Suggested P2.
30.0% to 27.5% is true, but it is conditional on completing, and completion itself changed. The rule counts orders per visitor, which rose. Net per 1,000 visitors: 90 more accounts and 13.5 more first ordering customers. At $42 mean first order, first-order revenue per 1,000 visitors goes from about $5,670 to $6,237 (+$567; revenue, not margin). Extra accounts that never order cost nothing.

**L-3. The missing phone and address cannot produce an order without them.** Observed (task.md:25-26). Confidence High. Suggested P2.
The order page collects both before an order can be placed, and Support calls only about placed orders, so every customer Support would call has a phone number. The same order-page step was live during the test, so any order lost to it is already inside the 148.5.

## Compact findings
- **L-4.** Design's 4 of 12 (task.md:17, :27) shows an expectation question, not a failed task: all 12 completed the short form without help (11 on the current one; 65 s v 150 s). The delivery address is entered on the order page. An optional line on the form saying so is a possible copy change; it was not tested, so it should not gate release. Observed / Inferred for the remedy; confidence Medium; P2.
- **L-5.** Limit: the evidence covers first orders within 30 days. Repeat orders, returns, margin and longer-term value are not supplied for either arm. The agreed rule does not require them, so this does not hold the release; track them afterwards. Observed absence; confidence High that it is unmeasured, effect unknown; P2.
- **L-6.** Dropping "how did you hear of us" loses no used output (task.md:13, :30). Observed; High; no action needed.

## Principle check
Not triggered for the recommendation beyond a note: it removes fields, and phone and address already have one collection point, the order page.
