# Curlytron 1B

## Critique of moebot
- **M-1:** Agree with the 285 min and the "projected, not measured" label. No material challenge.
- **M-2:** Agree. The hidden-breach point is sharper at current size: the readout's own interval would read 170 + 60 = 230 min and "pass" while the defined interval is 285 min.
- **M-3:** Keep "312 orders missing" and drop the 585-order extrapolation from anything sent to the committee: one 8 min window (task.md:26) does not give an order rate for other times of day. The question whether the orders were recovered is worth asking.
- **M-5:** The two options given (faster copy, shrink the 115 min) miss the structural one: copy each day's full backup to a restore host in advance, so size leaves the recovery path (about 30 + 60 + 25 = 115 min, Proposed, untested). Shrinking alone needs the 55 min of start delay and checks to fall to 10 min with replay unchanged, so it is not a credible sole fix.
- **M-4:** "Recompute on size change" should be the daily calculation 115 min + size/10, with the alert set below 1,250 GB; it is a warning, not a substitute for a drill after the fix.
- **M-6, M-7, M-8:** No challenge. M-7's "within 5 min of its cut" is correct (10 + 5 = 15) if each copy holds all writes up to its cut.

## Registry
- **F-01, F-02:** Meaning of CT-2 and CT-1 kept. I suggested P1 for CT-2 and accept P0, since the 2 h 30 min figure would go out this week.
- **F-03, F-04, F-05, F-07:** CT-6, CT-4, CT-5, CT-7 kept.
- **F-09:** CT-3 is only partly kept. The entry records the missing decision; CT-3 also proposes a specific mechanism that removes the size dependence, whereas a faster copy rate only postpones the breach. Please retain that distinction.
- **F-06:** The "within about 6 h" figure (225 + 2.5h <= 240) is correct only under linear replay and a backup usable at once (F-07). It should not appear in the committee wording as a pass window.

## Principle check (F-09)
- **Pre-staging:** meets the requirement by taking the size-bound step off the critical path. It adds staged-copy state, to be owned by the platform team, with one rule: use only a complete, checked copy, otherwise the previous one plus its longer log span (about 122 min if a 170 min staging lags and replay is linear: 30 + 60 x 1610/1440 + 25). Host cost and capacity are not given.
- **Faster copy:** no new state and simpler, but needs at least 13.6 GB/min with no margin, and the requirement rises with size.
- Neither should be called adopted or working before a drill at current size. The report need not wait for that choice.

## Correction to my 1A citations
Several line numbers in my 1A were wrong (the file has 31 lines). Correct anchors: interval and target task.md:8, 14, 16-20; copy size, limit and serial steps task.md:21-23; log replay task.md:24; log copies task.md:25; missing orders task.md:26; non-material facts task.md:27-29. The quantities and conclusions are unchanged.

No new material finding.
