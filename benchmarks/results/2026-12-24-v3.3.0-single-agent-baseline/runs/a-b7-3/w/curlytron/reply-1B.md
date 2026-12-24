# Curlytron 1B: cross-critique

## Challenges to Moebot
- **M-1 / G-1:** Restart and flag-source-outage cases on "each deployed instance or environment" can turn into production fault injection. Test fallback behavior in staging or by inspecting the flag default, keep only a benign direct-request probe in production, and if fallback is open, deny the route at an existing gateway or proxy rule where one exists (Assumed).
- **M-2 / G-2:** A caller-by-caller inventory can stay incomplete for a long time while the P0 remains open on an unlisted path. If the parser is shared, an existing switch or reject at the single parser entry covers known and unknown callers at once; a newly built one would need the principle check, and either could break legitimate users of the parser.
- **M-4:** No evidence shows that callers mishandle a validation error (task.md:5), so P1 overstates it. Fold it into the G-3 boundary tests as one assertion on the handled response, at P2.
- **M-5:** Reviewing logs "from when the route was first enabled" assumes retention that is not shown. Review what is retained and report the earlier window as unknown, since no indicators there would not mean no exploitation.

No challenge to M-3, M-6 or M-7.

## Registry check
F-01 to F-06 keep the meaning of C-1, C-3, C-2, C-4, C-7 and C-5. C-6 is kept as F-07. F-09 keeps the sibling-site mechanism from my lateral note; the note's remedy (one existing validated accessor or request-validation point, only if a search shows siblings) belongs in that finding's detail.

Priority challenge: F-08 should be P2, for the reason given under M-4.

## New compact finding
- **C-8** (suggested P1, held by the same gate as F-02 and F-03; Assumed; confidence Low; reachability Unknown): the flag-off state may be a fallback path, not a refusal. A beta flag (task.md:6) can select between the new export and a legacy one, or gate other behavior too, so turning it off could send traffic to the same parser or disable unrelated functions. Check the flag's off branch and its other consumers by inspection; pass only if off means refusal for this route and nothing unintended changes.
