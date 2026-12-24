# Curlytron, Iteration 3 (delta only)

Proposed, not implemented or verified.

- **Parse `metadata` in one place only.** Writers set `currency` from what they know at order creation, not by re-reading the two keys. The key decoder lives only in the historical and repair job, and is retired after acceptance. A named business owner versions its outcomes (USD, pilot code, UNRESOLVED) and test vectors. UNRESOLVED stays NULL, is listed with order ID and rule version, and holds NOT NULL.
- **Use one job for backfill and re-comparison (F-08a, F-13).** It walks checkpointed key ranges. It fills only with `WHERE currency IS NULL`. A non-NULL value that disagrees with the decoder is listed, never overwritten, and the owner decides it. Rerun it after the last old writer is gone, before release, and after any rollback. It pauses at a lag threshold below 30 seconds. It does not prove the rule is complete; F-04's independent list is still needed.
- **A literal `'USD'` in a writer needs attestation.** It is acceptable only if that writer's owner attests it cannot create pilot orders, with the attestation recorded beside the rule. Any later pilot evidence on its rows stops release. Identifying those rows is Unknown until the batch SQL is read.

No new findings.
