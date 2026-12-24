# Patch for the order history page

Use MPDD to review the patch below, with its two review comments, and advise whether to merge it as it is, change it first, or reject it. This is a review of the supplied text only. Do not browse, and do not assume facts that are not given.

```diff
 SELECT id, placed_at, status, total
 FROM orders
 WHERE account_id = :account
-  AND DATE(placed_at) >= CURRENT_DATE - 90
+  AND placed_at >= CURRENT_DATE - 90
 ORDER BY placed_at DESC
 LIMIT 50;

+CREATE INDEX orders_account_placed
+  ON orders (account_id, placed_at);
```

Review comments:

- The first reviewer asks to hold the patch until the index also contains `status` and `total`, because the query still has to read the table for them.
- The second reviewer asks to split the table by month first, because it grows every month and the page will become slow again.

Facts supplied:

- The page must load in 300 ms or less. The query now takes up to 2,310 ms. The rest of the page takes up to 90 ms, and the patch does not change it.
- With the patch, the worst query time is 12 ms, timed on a full copy of production, on the same hardware, with empty caches, for the account with the most orders.
- `orders` has 48 million rows and grows by 1.2 million a month.
- On a second copy, filled to 96 million rows with every account's orders doubled, the worst time for the patched query is 14 ms.
- `placed_at` holds a date and time without a time zone. It is never null, and no two orders of one account share a value.
- An insert into `orders` takes 10% longer with the index: 2.2 ms instead of 2.0 ms. The limit for an insert is 10 ms.
- The index is built before the new query is released. The build takes 6 minutes, and in this database it blocks neither reads nor writes.
- The index can be dropped in under 1 second.
- Splitting the table is estimated at three weeks of work.
- `orders` has 23 columns.
- The page was last redesigned two years ago.

State which review comments, if any, should hold up the merge.
