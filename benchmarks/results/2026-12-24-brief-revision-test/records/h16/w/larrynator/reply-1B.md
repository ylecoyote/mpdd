# Larrynator 1B

## Critique of Curlytron
No challenge to the recommendation; the arithmetic matches mine.
1. **Unstated invariant (F-01):** C-A and the table treat "completion x ordering share" as all first orders per visitor, but task.md:20 gives the share of *completed* sign-ups only; nothing says an unconfirmed or incomplete sign-up can never order. Keep it as a named Inferred dependency. My sensitivity bound: if non-completers ordered at the same rate r in both arms, current gains about 550r and short about 460r per 1,000 visitors, so the +13.5 reverses only if r exceeds about 15% (13.5/90); unlikely to decide this, but not excluded by the text.
2. **Anchors:** several C- citations do not resolve (lines 28-33; task.md has 28 lines, and the order page is :23, usability :25, reports :27). The claims are supported; the line numbers need correcting before synthesis.

## Correction to my own 1A anchors
Mine were wrong too. Correct ones: rule :7; Sales/Support/Design :11-13; random assignment :17; counts :18; completion definition :19; ordering shares and 4 May :20; $42 :21; order page :23; Support calls :24; usability :25; zero cost :26; unused answers :27. Moebot's anchors resolve.

## Registry meaning
- F-01: kept, but add the dependency above (it was in my 1A "Depends on (2)").
- F-03: restore one clause from L-3: the order-page step was live in the test, so orders lost to it are already in 148.5 (task.md:23).
- F-04: I said the added line is untested and so should not *gate* release; "should not be bundled" is the peers' stronger wording. I do not oppose it: ship the tested form.
- F-02, F-05, F-06: meaning kept.

No new material finding.
