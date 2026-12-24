| id | parent_id | originating_round | mechanism | evidence_state (basis / support) | confidence | reachability | priority | status (adjudication / disposition) |
|---|---|---|---|---|---|---|---|---|
| F-01 (L-1, C-1, M-1) | - | 1A | revoke() writes only the DB (:15-16); cached hit (:6-8) keeps authenticating up to 3600 s from the cache write | Observed / Source-Checked | High | path direct in one process; deployment unknown | P0 | Accepted / Action planned |
| F-02 (L-2, C-2, M-2) | - | 1A | lookup suspended at :9 resumes after revoke and writes the pre-revocation user at :12, even if eviction is added | Inferred / Source-Checked | High permitted; occurrence unknown | needs concurrency and pre-revoke read delivered late | P1 | Accepted / Action planned |
| F-03 (L-3, C-5, M-3) | - | 1A | process-local CACHE (:3) is not reached by revocation in another process or outside revoke() | Inferred / Source-Checked | High mechanism | Unknown | P1 | Accepted / Action planned |
| F-04 (L-4, M-4, part C-6) | - | 1A | fixed 3600 s TTL (:12) ignores a shorter token expiry | Inferred / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-05 (L-5, M-5, part C-6) | - | 1A | cached user snapshot (:8, :12) hides account disable or role reduction | Inferred / Source-Checked | Medium | Unknown | P1 | Accepted / Action planned |
| F-06 (L-6, M-6, part C-8) | - | 1A | entries never evicted or bounded; None result (:10-11) leaves stale entry; memory grows with valid tokens seen | Observed / Source-Checked | High | reachable; impact unknown | P2 | Accepted / Action planned |
| F-07 (L-7, M-8, part C-8) | - | 1A | raw bearer tokens retained as dict keys (:12) | retention Observed, exposure Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-08 (L-8, M-9, part C-9) | - | 1A | wall-clock expiry; backward clock step extends acceptance (:5, :7, :12) | Inferred / Source-Checked | Medium-High | Unknown | P2 | Accepted / Action planned |
| F-09 (C-4) | - | 1A | whether fetch_user_by_token rejects revoked/expired tokens is unshown; if not, removing the cache does not fix revocation | Assumed / Source-Checked | Low that defective | Unknown | P1 | Accepted / Unresolved (gate) |
| F-10 (C-7) | - | 1A | cache keyed by token only, not by db; cross-db (tenant) acceptance if one process serves several | Inferred / Source-Checked | Medium mechanism | Unknown | P2 | Accepted / Action planned |
| F-11 (M-10) | - | 1A | same mutable user object returned to all callers; one request's mutation visible to later ones | Inferred / Source-Checked | Low-Medium | Unknown | P2 | Accepted / Action planned |
| F-12 (part C-9) | - | 1A | expiry stamped after the lookup returns, so staleness is measured from later than the DB read | Inferred / Source-Checked | Medium | Unknown | P2 | Accepted / Action planned |
| F-13 (M-7) | - | 1A | no negative caching or throttling in this code; every unknown token costs a DB call (:9) | Inferred / Source-Checked | Medium | Unknown (upstream limits unknown) | P2 | Accepted / Deferred |
| F-14 (L-X3, M-X3) | F-09 (related, separate) | 1B | a lookup started after revoke returns may still see pre-revocation state (replica, DB-layer or gateway cache) | Assumed / Source-Checked (snippet shows no guarantee) | Low that defective | Unknown | P1 | Accepted / Unresolved (gate) |
| F-15 (M-11) | - | 1B | R-1 moves all authentication onto fetch_user_by_token; capacity, latency, outage behavior unknown (risk about the proposal) | Inferred / Source-Checked | High load shifts; impact Unknown | Unknown | P2 | Accepted / Unresolved (gate) |
| F-16 (L-9) | - | 3 | R-1 removes now/CACHE and may break callers or tests (risk about the proposal; :3, :5) | Inferred / Source-Checked | High if such users exist | Unknown | P2 | Accepted / Action planned |

History (1B):
- F-02: appended from L-2: a patch evicting only after `await db.revoke_token(token)` leaves the entry live if that call commits and then raises or is cancelled. L-X2: the race needs a lookup begun while T was absent or expired (a live hit returns at :6-8 without suspending).
- F-03: per M, the process-local dict (:3) is Observed; multi-process deployment and outside revocation paths remain Inferred/Assumed. Curlytron accepted "occurrence unknown" for F-02.
- F-10: stays conditional; keying by the db object is not a safe implied fix (L-X5).
- F-13: upstream question only; no negative cache (C-X1).

Remediation proposals (not findings): R-1 remove the positive cache (L, C-3, M; preferred by all three, Proposed). R-2 if a cache is required: owner-defined max revocation delay, then a short TTL as stated bound or an authoritative version check per hit (Proposed).

History (3): F-01: old processes keep their own CACHE, so a mixed fleet or rollback still accepts revoked tokens (G-E). F-15: :9 shows no lookup timeout (G-D).
