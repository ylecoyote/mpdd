# Moebot: Iteration 1B (critique of Larrynator)

Source-only; nothing executed. Line numbers are app/auth_cache.py.

## Challenges

- **L-1 / F-01, L-2 / F-02:** Concede both, including that `CACHE.pop` alone leaves the :9 to :12 window open.
- **L-1 invariant:** "Once `revoke` returns, `authenticate` must not return a user" is too strong: with no cache at all, a call already suspended at :9 can still return the pre-revocation user after `revoke` (:16) finishes. State it for calls that *begin* after `revoke` returns, or the preferred fix fails its own invariant and the gated-fetch check expects the wrong result for the in-flight call (only the following call must be `None`).
- **Remediation 1, "removes L-1, L-2, L-4, L-5, L-6":** The token-expiry and user-state part of L-4 is removed only if :9 enforces or reflects them from a source that sees committed writes (F-04), so that check is a precondition of adopting the fix, not a side item.
- **Remediation 1, cost:** "One DB read per request" understates the operational change: every authentication now depends on DB latency and availability, where cached users currently ride through a blip. I still recommend removal, but the rollout needs a peak auth rate against DB headroom check and an explicit fail-closed decision on DB errors.
- **Remediation 2:** A revocation generation captured before :9 is another piece of process-local state: it cannot see other processes or other revocation paths, and if bumped only after `revoke_token` returns it is skipped on commit-then-raise or cancel. On First Principles, SRP and DRY it duplicates validity authority the DB already owns; do not offer it as a ready recipe without a measured need and a shared version checked on every hit.
- **L-5 / F-07:** Switching to `time.monotonic` is harmless but moot if the cache is deleted; do not let it become a separate patch that makes the cache look repaired.

## Registry check

Meaning of M-1, M-2 (F-02, F-03, F-12), M-3, M-6 and M-7 is kept. Two basis changes to report:
- F-05 / F-06: I registered M-4 as **Inferred** (confidence Medium); the registry shows Assumed. The fixed TTL (:12) and unchanged stored object (:8) are in source; only the existence of expiry and user attributes is assumed. I accept the split if that distinction is recorded.
- F-10: my M-5 had raw-token keys Observed and impact **Inferred**; the registry says Assumed exposure. No objection to the weaker label.

## New entry

- **M-8** (suggested P2; basis Inferred; confidence Medium; concerns the proposed removal): Deleting the cache moves all authentication traffic, including repeat valid tokens, onto `db.fetch_user_by_token` (:9). Capacity and latency headroom are Unknown; an overloaded DB would turn into auth-wide failures. Gate the rollout on a load check; this does not justify keeping the current cache.
