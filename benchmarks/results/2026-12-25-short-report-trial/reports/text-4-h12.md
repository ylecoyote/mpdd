**Merge the patch as it is. Neither review comment should hold it.** It brings the slowest measured page from about 2,400 ms to about 102 ms against a 300 ms limit, and nothing in the supplied facts blocks it.

## Why

- **It fixes the slowness with room to spare.** The patched query takes 12 ms at worst, timed on a full copy of production, on the same hardware, with empty caches, for the account with the most orders. Adding up to 90 ms for the rest of the page gives 102 ms. The query now takes up to 2,310 ms.
- **It should return the same rows as before.** `placed_at` is never null and has no time zone, so comparing it directly with the cutoff date selects the same orders, assuming the database treats that date as midnight (the usual behavior; the database is not named). No two orders of an account share a time, so the newest 50 are well defined.
- **The index costs little and is easy to undo.** An insert goes from 2.0 to 2.2 ms against a 10 ms limit. The build takes 6 minutes without blocking reads or writes, and the index can be dropped in under 1 second.
- **Adding `status` and `total` to the index is not needed.** The reviewer is right that the query still reads the table, but that cost is already inside the 12 ms. The query also selects `id`, so adding only those two columns might not avoid the table read. A wider index's effect on inserts and build time has not been measured.
- **Splitting the table by month is not needed now.** The strongest point for it is that the table grows by 1.2 million rows a month. But with 96 million rows, double today's, and every account's orders doubled, the worst query time was 14 ms. At the current rate that size is about 40 months away. The split is estimated at three weeks of work.

## What to do

**Before merging:** nothing.

**At release:** build the index before releasing the new query, as already planned.

## What would change this

- The database compares the date and `placed_at` in some way that returns different rows from the old condition.
- Query times under real concurrent load come out far above the single-query timings. No load figures were supplied.
- The table or the largest account grows well beyond what was tested and query times rise. Nothing is known past the 96-million-row test.

## Basis

This is a review of the supplied patch, comments and facts only; nothing was run, and the timings are taken as given. The main unknown is behavior under concurrent load. A fuller review record is available if you want it.
