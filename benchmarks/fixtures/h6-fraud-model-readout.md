# Fraud model readout

Use MPDD to review the readout below and advise whether to replace the current fraud rules with the new model next week. This is a review of the supplied summary only. Do not assume data that is not given.

Readout from the data team:

> The new model catches 94% of fraud, against 81% for the current rules. When it flags a payment, it is right 97% of the time. We recommend switching over next week.

How it was tested:

| | New model | Current rules |
| --- | --- | --- |
| Test payments that were fraud | 5,000 | 5,000 |
| Of those, flagged | 4,700 | 4,050 |
| Test payments that were genuine | 5,000 | 5,000 |
| Of those, flagged | 150 | 50 |

Facts supplied:

- The test set was built to be half fraud. In live traffic, about 0.2% of payments are fraud. There are about 2 million payments a month.
- A flagged payment is held until a person reviews it. The review team can handle about 1,000 payments a day, and a review costs about $2.50.
- An average fraudulent payment that gets through costs the company $85.
- The model was trained on payments from January to June. The fraudulent and the genuine test payments were each drawn at random from the same months, and none was used in training.
- The flagging threshold was picked as the one that did best on the test set.
- Nobody has measured how many customers leave after a genuine payment is held.
- The current rules can stay in place beside the model. The system can record what the model would have flagged without holding the payment.
- The head of payments wants the switch made before the holiday season, which starts in seven weeks.
