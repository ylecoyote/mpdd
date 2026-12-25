| id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Test source not supplied: unknown whether any of the six tests fails if the floor became round-to-nearest (aliases: Larrynator L-1, Curlytron C-c, Moebot test note) | basis Assumed; support Unreviewed | Low that a gap exists | Unknown | P2 | Pending; Unresolved |
| F-02 | - | 1A | Old code can return a negative credit (31-day period, 2999, change on last day: -1; new formula gives 96); relevant to the separate Finance ticket (aliases: Curlytron C-b, Larrynator L-2 part, Moebot Finance note) | basis Inferred; support Unreviewed | High (arithmetic) | Reachable per supplied facts; occurrence Unknown | P2 | Pending; Unresolved |
| F-03 | - | 1A | Charge for the new plan, if computed elsewhere, must treat the change day consistently with this credit; no such code supplied (aliases: Curlytron C-a, Larrynator L-2 part, Moebot skipped item) | basis Assumed; support Unreviewed | Low | Unknown | P2 | Pending; Unresolved |

## Final dispositions (history above is unchanged)
- F-01: support Source-Checked (task.md lists six tests, shows no assertions); Accepted; Action planned (non-blocking).
- F-02: support Source-Checked (Before code re-read, hand arithmetic); Accepted; Action planned (hand to Finance ticket).
- F-03: support Requirements-Reviewed; Accepted as an open question; Deferred (outside the patch, no code supplied).
