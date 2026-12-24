# Image delivery rollout

Use MPDD to advise whether the team should move product images from 5% to 50% on the new delivery path this Thursday, as planned. This is a review of the supplied facts only. Do not assume facts that are not given.

The new path serves product images through a content delivery network. The old path serves them from the application servers. A flag sets the share of requests that each path gets.

Results after 7 days at 5%:

| Measure | New path | Old path |
| --- | --- | --- |
| Requests served | 5.4 million | 102.6 million |
| Failed requests | 0.02% | 0.03% |
| 95th percentile load time | 180 ms | 410 ms |

Facts supplied:

- All product images are public. None is specific to a customer.
- On day 3 the team turned the flag back to 0% as a rehearsal. All traffic was on the old path within 4 minutes. They then returned to 5%.
- The old path keeps its full capacity until two weeks after the new path reaches 100%.
- On day 5 the team found 14,000 images that the new path served with the wrong content type. They fixed the upload step and then compared the content and the content type of all 3.2 million images on both paths. There were no differences.
- An image that is deleted can stay visible on the new path for up to 24 hours. The company's rule is that removed images disappear within 48 hours.
- An alert compares the failure rates of the two paths every 5 minutes and pages the on-call engineer. It has not fired. Nobody has tested that it does.
- Every on-call shift for the next two weeks is staffed. Everyone on the rota has done the rollback.
- At full traffic the network is quoted at $1,900 a month. The servers it replaces cost $2,600 a month. The budget is approved.
- One engineer proposes to go to 10%, then 25%, then 50%, with a week at each, "to be safe".
