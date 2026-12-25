# Image delivery: 5% to 50% on Thursday

**Recommendation: go ahead on Thursday, and test the failure-rate alert before you do.**

## Why go

- **Results at 5% are good.** Over 5.4 million requests, the new path failed 0.02% of the time against 0.03% on the old path. Its 95th percentile load time was 180 ms against 410 ms.
- **You can get back quickly.** The day 3 rehearsal moved all traffic to the old path within 4 minutes. The old path keeps full capacity, every shift for the next two weeks is staffed, and everyone on the rota has done the rollback.
- **The content type fault is dealt with.** The upload step was fixed, and all 3.2 million images then matched on both paths in content and content type.
- **The other points don't block it.** The images are all public. Deleted images can linger for up to 24 hours, within the 48-hour rule. The budget is approved.

## Before Thursday: test the alert

Nobody has shown that the alert can page anyone, so its silence over 7 days tells you little. Trigger it on purpose and confirm the on-call engineer gets the page. At 50%, a fault on the new path would reach ten times the share of requests it does now.

If it doesn't page, fix it and retest. If that can't be done in time, either move the date or have the on-call engineer check both failure rates at a set, short interval until it works.

## The 10%, 25%, 50% proposal

I would not adopt it. It puts 50% two weeks later than planned, and the supplied facts name no risk that those weeks would test. Smaller steps would limit how many requests an unforeseen fault reaches, which is their real benefit. The rehearsed 4-minute rollback already limits how long such a fault lasts. Extra steps also don't show whether the alert works.

## After the change

- The 5% results don't show how the new path behaves at 50%, so watch failure rate and load time closely on Thursday.
- The alert compares only failure rates. The facts don't say whether a wrong content type counts as a failed request, so don't rely on the alert to catch a repeat. Check content types on newly uploaded images separately.
