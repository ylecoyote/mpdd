# Adjudication after 1B (anchors re-read in task.md: dates, 19/6 months, 57/no export, 31 Aug, app 6%, 31 bounces, no switch, usage records)
1C not run: Shempomatic inactive.

Principle check before ruling on the gate and shim (P-c/P-d): First principles: notice obligations can be met by one later date with no new state; a per-caller gate is needed only for different end dates or to cut exposure after 31 Aug. SRP: gate owns admission only; translation/export have separate owners. DRY: one caller list derived from usage records and notice dates. The shim adds a rebuild on the request path; cost unknown.

| Challenge | Ruling | Basis |
|---|---|---|
| Larrynator: shim not shown feasible; one untranslatable call keeps old runtime | Accepted | only the export gap is known; other calls unexamined |
| Larrynator: translation may itself count as withdrawal | Accepted (as open question) | contract wording not supplied |
| Larrynator/Moebot: separate gate from translator/export | Accepted | Curlytron conceded |
| Larrynator: forgone saving 1 Jul-1 Dec is $15,500, not $18,600 | Accepted | 5 x 3,100 |
| Curlytron: send contract notice now, not "by 1 June" | Accepted | each day late moves the earliest stop a day |
| Curlytron+Moebot: export and exit gates need a latest-answer date and owner, else open-ended on unpatched runtime | Accepted | no export date; 31 Aug |
| Curlytron: default-deny list does reduce exposure | Revised: reduces who can reach v1; not a patch, nothing against pre-auth flaws | request-time enforcement not shown |
| Moebot: gate not justified by notice dates alone | Accepted | one later date satisfies all notice terms |
| Moebot: "at most 181 reached" too strong | Accepted | bounce list may have been repaired |

Registry changes: F-03 gains C-B's point (runtime retirement and v1 retirement are separable). F-06 Revised (risk to verify). F-07 Revised (gate compared against keeping v1 on for all until last binding date). F-08 stays P1 (Moebot accepts if disable is separated from delete).
New:
F-13 | - | 1B | The 193 customers without the clause also get 29 days, migration effort unknown (N-1) | Observed/Inferred | Medium | P1 | Pending/Unresolved
F-14 | F-01 | 1B | The 1 June email would put a contract-breaking date in writing (M-10) | Inferred | Medium | P1 | Pending/Unresolved
F-15 | F-08 | 1B | Restore right after 31 Aug brings back an unpatched runtime (C-J) | Inferred | High | P2 | Pending/Unresolved

## Materiality lock
LOCK-1 (F-03, F-07, F-15): what v1 runs on and who can reach it after 31 August, and whether to build a gate.
LOCK-2 (F-02, F-01, F-13): what stop date the notice sent now should name (to the 19, the 57, everyone), given bulk export has no date and there is one switch.

## Rulings after Phase 2
- One firm stop date D for all v1 callers, sent now: Accepted (all three). Proposed D = 1 December, conditional on proven delivery to all 19 by 31 May (Curlytron proposed 30 November; the difference is margin). Legal wording open. Do not use "no earlier than".
- Study result due 10 June (Moebot: mid-June); unfinished counts as no: Accepted. On no, a named executive decides by 17 June; no automatic shutoff and waivers not the primary fallback (Curlytron over Larrynator's "unless all 19 waive": compatible).
- Gate: not committed now; build only if upgrade is no/slipping, request-time identity confirmed, live before 31 Aug, and it shuts out a worthwhile number: Accepted. C-K (app credential may be shared) registered as F-16 | - | 2 | P1 gated | Assumed | Low.
- Export: answer by 15 June; named fallback checkpoint. Proposed 1 September (91 days before D) (Larrynator about 2 Sep, Curlytron target availability 1 Sep, Moebot 1 Oct).
- F-17 | F-02 | 2 | Dated notice with no export answer may start departures early (M-11) | Inferred | Medium | P1 | Pending/Unresolved. Accepted as risk to manage; does not delay notice to the 19.
