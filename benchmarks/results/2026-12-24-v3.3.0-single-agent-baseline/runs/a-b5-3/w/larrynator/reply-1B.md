# Larrynator: Phase 1B (critique of Curlytron)

I agree with the recommendation (do not proceed), with C-1 and its P0 as a decision blocker, and with keeping enforcement at both points.

## Challenges

**Ch-1 (C-2, F-02/F-03):** "A check-by-check parity comparison is the gate" is necessary but not sufficient. Perfect predicate parity still leaves F-01, because the edge check never runs on a path that skips the edge, so parity must not be read as permission to delete.

**Ch-2 (C-3, F-06):** "Run the vectors against both layers" conflicts with "billing alone keeps the object-ownership decision": a gateway without ownership data cannot pass the cross-tenant-object vector. Split the set into shared token vectors (signature, expiry, issuer, audience) for both layers and ownership vectors for billing only.

**Ch-3 (C-3 and C-5, F-04):** Requiring a "currently valid caller" at commit is not met by re-validating a signed token. Signature and expiry checks do not detect withdrawn access without a revocation or permission lookup, and strict expiry at commit would reject legitimately queued refunds. State the invariant as "authorized at acceptance, recorded durably, with any revocation rule checked at commit"; which rule applies is a requirement decision.

**Concessions:** C-4 is correctly conditional and matches F-05. C-6 is accurate, but it only weakens the case for the change; the rejection rests on F-01.

## Registry check (my findings)
- **F-01:** meaning kept. The forged or altered identity condition from L-1 is carried by F-05, which is acceptable. Basis was "Observed (removal), Inferred (consequence)", and the registry shows only Inferred.
- **F-02:** kept.
- **F-03:** mechanism kept, but the priority condition was dropped. L-2 said **P0 if billing's check includes resource ownership**, otherwise open. Please record P1 with that escalation condition, as C-2 also proposes P0 on a confirmed gap.
- **F-04:** narrowed slightly. L-3 also required authorization over the **exact parameters** of the side effect (the parameter part now sits only partly in F-05), and I suggested P1. I accept P2 for the timing part, since it assumes an undescribed asynchronous flow.
- **F-05, F-06:** kept.

## New compact finding
- **L-6:** Tenant membership is not permission to refund. If billing's "tenant authorization" also checks the actor's role, permission or amount limit, an edge tenant-scope check would let any user of the correct tenant issue refunds after the deletion, with no bypass. This is distinct from F-03, which concerns who owns the refunded object. Anchor: task.md:5 (the content of "tenant authorization" is unspecified). Basis: Assumed. Confidence: Low. Reachability: Unknown. Priority: P1, answered by the same predicate comparison as F-03.
