**Recommendation: go to 50% on Thursday as planned, provided you test the alert first.**

**Before Thursday**

Trigger the failure-rate alert in a controlled way and confirm that the page reaches the on-call engineer. Nobody has tested it, so its silence does not show that it works. If it does not page, fix it and retest. If it still does not work by Thursday, hold at 5% until it does. Having someone watch the rates by hand could cover the change itself, but not the days that follow, and the supplied facts give no deadline that makes a short delay costly.

**Why the rest supports going ahead**

- **Results:** over 7 days and 5.4 million requests, the new path failed less often (0.02% against 0.03%) and was much faster at the 95th percentile (180 ms against 410 ms).
- **Rollback:** the rehearsal moved all traffic back within 4 minutes, everyone on the rota has done the rollback, shifts are staffed for two weeks, and the old path keeps full capacity.
- **Content-type fault:** the upload step was fixed, and a comparison of all 3.2 million images then found no differences in content or content type between the paths.
- **Deletion and privacy:** a deleted image can stay visible for up to 24 hours, which is within the 48-hour rule, and all images are public.
- **Cost:** the budget is approved. At full traffic the quote is $1,900 a month, $700 less than the servers it replaces.

**The 10%, 25%, 50% proposal**

I would not adopt it. With a week at each level, you would reach 50% two weeks later than planned, and nothing in the facts points to a risk that those weeks would expose.

The tradeoff of going straight to 50% is that the new path's share rises tenfold, and the 5% results cannot show how it behaves at that volume. A problem that appears only under more load would reach more requests than it would at 10%. A working alert and the quick rollback limit that exposure.

**On the day and after**

- Agree beforehand what failure rate or load time will make you turn the flag back.
- Check load time yourselves. The alert compares only failure rates, so it will not flag slower loading.
- Check the content and content type of newly uploaded images on both paths. The alert may miss a wrong content type if those responses are not counted as failures.
