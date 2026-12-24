## Finding registry after 1A

Support "Source-Checked" means the orchestrator re-read the cited lines in task.md; it does not verify consequences or fixes. All adjudications are Pending, all dispositions Unresolved.

| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | revoke (15-16) never touches CACHE; a hit (6-8) skips the db, so a revoked token keeps authenticating until the entry's 3600 s lifetime (12) ends | Observed; Source-Checked | High | Reachable when a token is cached before revocation and reused in that lifetime; traffic unknown | P0 | Pending; Unresolved |
| F-02 | - | 1A | a fill suspended at 9 can write at 12 after revoke completes, even with eviction added to revoke | Inferred; Source-Checked | Medium-High | Unknown (db read/revoke ordering) | P1 | Pending; Unresolved |
| F-03 | - | 1A | CACHE (3) is process-local: other instances, or revocation not routed through revoke(), cannot clear it | Observed locality, Inferred impact; Source-Checked | High mechanism | Unknown (topology, writers) | P1 | Pending; Unresolved |
| F-04 | - | 1A | cached validity and user object (8, 12) ignore token expiry, account disable/deletion or role change for up to 3600 s | Inferred; Source-Checked | Medium | Unknown (db semantics, use of user fields) | P1 | Pending; Unresolved |
| F-05 | - | 1A | contracts of fetch_user_by_token (9) and revoke_token (16) are not supplied: revoked/expired handling, read consistency after revoke, partial failure | Assumed; Requirements-Reviewed | High that they are absent | Unknown | P1 | Pending; Unresolved |
| F-06 | - | 1A | no size bound or eviction; expired or revoked entries stay (7-12) | Observed; Source-Checked | High | Growth rate unknown | P2 | Pending; Unresolved |
| F-07 | - | 1A | raw bearer tokens are retained as dict keys (12), including expired and revoked | Observed retention, Assumed exposure; Source-Checked | Medium | Unknown | P2 | Pending; Unresolved |
| F-08 | - | 1A | TTL uses wall clock time.time (5, 7, 12); a backward step extends acceptance | Inferred; Source-Checked | Medium | Unknown, likely rare | P2 | Pending; Unresolved |
| F-09 | - | 1A (registered by orchestrator, not raised by a persona) | cache key is the token only (6, 12) although db is a per-call argument (5); an entry filled via one db is served to a call with another | Inferred; Source-Checked | Low materiality | Unknown (no evidence of more than one db) | P2 | Pending; Unresolved |

Aliases: F-01 = L-1, CUR-1, MB-1. F-02 = L-2, CUR-2, MB-2. F-03 = part of L-3, M-1, MB-3. F-04 = part of L-3, M-3, MB-4, MB-5. F-05 = M-2, and the unverified residual in MB and L-1 remedies. F-06 = L-4, part of M-4, MB-6. F-07 = L-5, part of M-4, MB-7. F-08 = L-6, M-5, MB-8.
L-3 was split between F-03 and F-04.
Anchor correction: MB-1 cites "12-13" for the cache-hit return; the hit path is lines 6-8.

Remediation proposals (not findings): R-1 delete the cache so every call reads the db (all three personas; CUR-3). R-2 keep a cache only if measured need, with a shared revocation signal and write-back protection, or an owner-accepted revocation lag.
