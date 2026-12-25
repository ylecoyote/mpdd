**Do not switch this handler on for live payments. It can credit money that was never paid or credit one payment twice, and it may reject genuine payments. Fix it and pass the conditions below first.**

## Why

- **Failed payments and refunds add money.** The handler never reads the event type, so `payment.failed` and `payment.refunded` call `ledger.credit` like a success. A failed charge creates balance, and a refund adds the amount again instead of removing it. The customer can spend it at once.
- **One payment can be credited twice.** Checking, crediting and marking are three separate steps. Two copies arriving together can both pass the check, even in a single process. A failure after the credit but before the mark lets a retry credit again. The "seen" records are also deleted after 24 hours, while retries run for up to 3 days. This assumes `ledger.credit` does not remove duplicates itself; it is not given the event ID.
- **Genuine payments may be refused.** The provider signs the body as sent, but the handler checks a re-serialised copy. Any difference in spacing, character escaping or number format returns 401. After 3 days of retries, that payment is never credited. How often this happens depends on the provider's exact format, which was not supplied.
- **The team's test could not catch these.** It used three successful events, signed in Python by the team and each sent once.

## What to do

1. **Make the ledger apply each event once.** Give credits and reversals a permanent unique key on the event ID, written in the same transaction as the balance change. A repeat returns success without moving money. The same ID with different details raises an alert. A lock in the handler, or marking the event before crediting, is not enough.
2. **Verify the signature over the raw bytes, then parse.** Compare with `hmac.compare_digest`, encoding both values to bytes.
3. **Handle each type explicitly.** Credit only successes. Record failures without moving money. Reverse refunds through the same once-only ledger operation. Until reversal is ready, store each refund durably, with a named owner and an alert, before returning 200. Treat unknown types, invalid events, ledger rejections and ID conflicts the same way. If storing fails, return a non-2xx status.
4. **Decide the refund rules.** Cover a balance already spent, partial refunds and a refund that arrives before its payment. Ask the provider whether an event keeps its ID across retries, whether a refund's ID differs from the payment's, and whether its `amount_cents` is the refunded amount.
5. **Make failures visible.** Alert on rejected signatures, processing errors and stored events. Reconcile the ledger against the provider by event ID.
6. **Ship actions 1 to 3 together, then test that version.** Fixing only the signature would let more real traffic reach the crediting faults.

## Do not go ahead until

**Design and decisions**

- The ledger is shown to support action 1, with its duplicate and rejection results documented and its keys untouched by cleanup.
- The provider has answered the three questions in action 4 in writing.
- The business has set the refund rules. If reversal is deferred, it has also explicitly accepted that a refunded balance stays spendable until someone acts.

**Tests on the release version**

- A real provider sandbox delivery and a signed body formatted unlike Python's default are accepted. The second should fail on today's code. Altered or unsigned requests are refused.
- Each event type, including unknown ones, has the right effect on the balance. A failed store returns non-2xx.
- Each event still has exactly one effect under forced simultaneous copies (including across two processes), crashes before and after the ledger write, a slow ledger, redelivery after 25 and 73 hours, and reuse of an ID with a different amount. Repeated refunds produce one stored record or one reversal.

**Operations and release**

- Alerts reach a named owner, and reconciliation finds a deliberately missing entry and a duplicate one. Alert thresholds and how often to reconcile are still to be set.
- Actions 1 to 3 are in one release, the deployed endpoint accepts the provider's sandbox delivery, and the source of the live secret is confirmed without printing it.

If you need to stop processing after launch, return non-2xx and alert. That leaves at most 3 days to restore service or reconcile, and does not undo money already credited or spent.

## What would change this

- If the ledger cannot write a unique event key together with the balance change, action 1 needs a larger ledger change before launch.
- If refunds reuse the payment's ID, the once-only key must include more than that ID.

This review read the handler and the supplied facts. Nothing was run, and no fix was applied or tested. The code for the ledger, database, secret loading and web framework was not supplied, nor was the deployment setup. Three separate reviewers agreed on the verdict. Their proposals differed on how to answer an ID conflict; action 3 reflects my choice, and the combined design was not sent back to them. I can provide the full review record, which adds the evidence, a proposed code change, the detailed test cases and seven lower-priority points such as request size limits and secret rotation.
