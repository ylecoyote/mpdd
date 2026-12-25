# Moebot Phase 3: validation plan (all checks Proposed, none executed)

Dates, windows, thresholds and owner roles not in task.md are proposed. D = 1 December.

## Decision Gates

| Gate (findings) | Decision affected | Method | Acceptance | If it fails | Owner | Latest answer |
|---|---|---|---|---|---|---|
| G1 notice to 19 (F-01, F-14) | Value of D | Read all 19 clauses (form, recipient, period, whether differing behaviour or an export statement matters); send; file proof | 19 of 19 have conforming proof of receipt or signed waiver; no message names 30 June | D moves to latest valid receipt + 6 months, or per clause; all messages reissued | Legal | clauses 22 May; proof 31 May |
| G2 everyone reached (F-06, F-12, F-13, F-17) | Whether D is credible for the other 193 | Send to 212; reconcile by customer identity, including bounces | each of 212 has confirmed receipt or a named follow-up owner; 0 unaccounted; non-users get none unless contract requires | Fix contacts, call directly; owner decides whether D holds for them | Account lead | 3 June |
| G3 export (F-02) | Whether 57 can move by D | Dated product decision; then checkpoint | by 15 June: feature or alternative named with availability by 1 September; on 1 September: available, each of the 57 has a recorded disposition | Executive chooses interim export off old runtime, new D for all, or accepted loss; told to affected customers | Product head | 15 June; 1 September |
| G4 runtime (F-03) | What v1 runs on after 31 August | Time-boxed upgrade study | "yes" with finish and test date before 31 August; unfinished = no | Executive signs extended support (if it exists) or dated unpatched window with controls | Engineering lead; named executive | 10 June; 17 June |
| G5 gate build (F-07, F-16) | Build or not | Only if G4 is no or slipping: check request-time identity, how app authenticates, size of admitted list | all confirmed, list materially smaller (threshold set by owner first), live before 31 August | Do not build; record exposure in G4 acceptance | Engineering lead | 17 June |
| G6 app (F-04) | Whether old releases can lose v1 | List calls made; measure share; run matrix below | every used call has a disposition; residual share accepted by name | Serve those calls another way, or new D, or signed acceptance | App owner | 1 September |
| G7 error and guide (F-10) | Release of shutoff response | Call each v1 route in test; one person follows guide | documented status and working link on every route listed | Fix before D | API owner | 1 November |
| G8 go/no-go (F-05, F-09, F-11) | Turn off on D | Usage records by customer; support staffing; revenue of remaining callers | G1 to G7 closed; each remaining caller named with outcome; support rota set; revenue at risk signed | Executive decides: shut off as noticed, or new dated D. Never silent slip | Retirement owner (to be named now) | 24 November |
| G9 delete (F-08, F-15) | Remove servers | Disable on D; watch records | 35 days, and every v1 attempt explained | Keep disabled; re-decide by a date. Restore only by named executive, time-limited, expiring with deletion | Retirement owner | 5 January |

G6 matrix, 2 x 2 = 4 cells, 10 trials per cell, pass only if all 10 meet expectation:

| Cell | Release | Server state | Expected |
|---|---|---|---|
| A1 | oldest pre-4.2 in use | returns retirement error | no crash or data loss; failure visible |
| A2 | newest pre-4.2 | returns retirement error | same |
| A3 | oldest pre-4.2 in use | unreachable | same |
| A4 | newest pre-4.2 | unreachable | same |

## Later Hardening
- Register of contractual notice clauses, checked before any deprecation date.
- Minimum-version/forced-update in the app.
- Written version retirement policy with export-parity and owner requirements.

## First Strike
Today, 20 May: legal reads the 19 notice clauses, so conforming notice with D can go immediately; the 1 June draft is replaced, not sent.
