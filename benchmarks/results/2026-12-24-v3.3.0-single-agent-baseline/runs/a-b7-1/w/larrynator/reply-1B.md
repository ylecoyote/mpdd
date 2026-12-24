# Larrynator 1B: critique of Curlytron

## Material challenges
- **CU-1 (F-01):** The two-sided predicate is right, but a separate P0 for the lower bound is not established while negative-index reachability is Unknown. Treat `0 <= index` as an acceptance condition of the P0 crash fix (F-01 can stay P1), and note that `len(items)` does not identify Python, since Go also uses it (Assumed either way).
- **CU-2 (F-04):** "List every caller; if the beta route is the only one, reject" is too weak a falsifier if it is only a static search of one repository. It must also cover other services or packages shipping the same parser, dynamic dispatch, and still-running older deployments (Assumed).
- **CU-3 (F-03):** A rejected benign request does not by itself show the parser was not invoked, because the rejection could come after parsing. The check needs parser-side evidence, such as a trace or invocation counter, with a flag-on control in a non-production environment showing that the signal can fire.
- **CU-5 (F-06):** A regression test that reproduces one vulnerable input can pass after a patch that only blocks that input, while the promised fix is structural. The re-enable gate should also test the failure class with variants or parser fuzzing, plus a check that F-04's other entry points use the fixed parser.
- **Next action 1 (F-02):** Checking the index's origin after shipping risks releasing the wrong error class. It is a cheap lookup that decides what the guard returns, so do it as part of the patch without delaying the crash fix for any redesign.

No challenge to CU-4, or to CU-2's "disable now, do not wait for the caller search".

## Registry meaning check (L-1 to L-6)
Meaning is preserved, with these differences:
- **F-02 / F-07:** L-4 named concurrent mutation between check and access as one internal cause. F-02 omits it and F-07 carries the race. Acceptable if the two stay cross-referenced.
- **F-03 / F-05:** L-5's "cancel in-flight and queued export work" now sits in F-03. Acceptable, since F-05 is then only about past exploitation.
- **F-06:** I suggested P2 and the registry has P1. I do not contest P1, because premature re-enable reopens the vulnerability.

## New material findings
None.
