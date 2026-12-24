## Finding registry (registered after 1A)

id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
--- | --- | --- | --- | --- | --- | --- | --- | ---
F-01 | - | 1A (L-1, C-1, M-3) | Stated guard checks only the upper bound; a negative index passes it (crash, or in e.g. Python a silent element from the end) | omission Observed (task.md:5), consequence Inferred; Source-Checked | Medium | Unknown | P1 | Pending / Unresolved
F-02 | - | 1A (L-2, C-3, M-1, L-5) | Flag flip may not stop the route at runtime: startup read or caching, partial instance/region/tenant coverage, fail-open default, UI-only hiding, in-flight requests | Assumed; Requirements-Reviewed | Medium | Unknown | P1 | Pending / Unresolved
F-03 | - | 1A (L-2, C-2, M-2) | Vulnerable parser stays reachable via another route, version, caller, job or queued export | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Pending / Unresolved
F-04 | - | 1A (L-4, C-4, M-5) | Disabling does not address exploitation before the flip; no log review stated | omission Observed (task.md:6), exposure Assumed; Source-Checked | Medium | Unknown | P1 | Pending / Unresolved
F-05 | - | 1A (L-5, C-7, M-6) | No re-enable condition or flag owner stated | omission Observed (task.md:6); Source-Checked | High | Not applicable | P1 | Pending / Unresolved
F-06 | - | 1A (L-3, C-5) | "Validation error" blames the caller if index is computed internally, masking a state bug | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-07 | - | 1A (L-3, C-6, M-7) | Check-then-index is not atomic if items is shared and mutable | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-08 | - | 1A (M-4) | Callers may not handle the new validation error (crash, retry loop, 500) one frame up | Assumed; Requirements-Reviewed | Low | Unknown | P1 | Pending / Unresolved
F-09 | - | 1A (L-3 action, C lateral note) | Same unguarded indexing may exist at sibling sites | Assumed; Requirements-Reviewed | Low | Unknown | P2 | Pending / Unresolved
F-10 | - | 1A (M tradeoff note) | Disabling removes beta export for its users; they should be told | Inferred; Requirements-Reviewed | Medium | Not applicable | P2 | Pending / Unresolved

Aliases in L-/C-/M- form are Larrynator/Curlytron/Moebot 1A entries. Both proposed responses were judged sound in direction by all three in 1A.
