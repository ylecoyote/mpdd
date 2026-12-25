# Larrynator 1B: critique of Curlytron

## Challenges
- **CT anchors (all findings).** Many line cites are wrong: task.md has 31 lines, yet CT cites 32-37, and e.g. 28-31 for size and copy rate, which are at task.md:22-23. The quoted values are right, so re-anchor before use: targets 14; times 16-21; sizes 22; rate 23; step dependence 24; daily backup and replay 25; log copies 26; orders 27; next step 10.
- **CT-1 reachability** ("any full restore of the latest backup") is too broad. 285 min needs a full day of logs; under linear replay (Assumed, F-06), 225 + 2.5t <= 240 for t <= 6 h after a backup, so keep the registry's "stop needing a full day of logs" (the verdict is unchanged, since the target must hold for any stop).
- **CT-2 priority P1** is too low. The 2 h 30 min figure is the number about to go to the committee and measures a different interval (task.md:8, 14), so F-01 should stay P0 independently of F-02.
- **CT-3(a)** is causally coherent (30 + 60 + 25 = 115 min), but it assumes replay can start straight from the staged copy with no further size-dependent transfer, and that the restore host survives the failure that stopped production. Neither is given, so keep it as an untested option, not the remedy.
- **CT-6** should drop the 2,400 GB extrapolation: it rests on two points and an assumed growth rate, and the decisive bound (1,250 GB) is already crossed today. "115 + size/10" is usable only as an alarm estimate, with 30, 60 and 25 min held constant.

## Remediation Principle Check
- **CT-3(a) pre-staging:** First principles: it removes the size-dependent step from the recovery path. SRP: needs one named owner of staged-copy validity and staleness (platform team proposed). DRY: not assessable from the text. It adds state, a host and a failure mode. Do not select it on this evidence.
- **CT-3(b) higher copy rate:** contains rather than removes; no new state. Debt: size bound returns with growth; needs a recorded size limit (rate x 125 min), owner, and removal or review condition.
- **Accepted now:** no technical remedy; require an owner and date for the choice (F-09). CT-4 wording is accepted.

## Registry
- F-01 to F-06 and F-08 keep the meaning of L-1 to L-7. One omission: L-2's point that the team's narrower clock gives 170 + 60 = 230 min at 1,700 GB and would still show a pass. Please attach it to F-01, as it is why the wrong interval is dangerous going forward.
- F-07: agree it stays Assumed/Low; it can only lengthen recovery.
- Correction to my own 1A cites: next step is task.md:10 (not 11); data loss evidence 14, 26-27; log copies 26; three engineers 28; guide and cost 29-30. No values or arithmetic change.

No new material finding.
