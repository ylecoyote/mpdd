# Larrynator, Iteration 1B (critique of curlytron)

**Recommendation unchanged: HOLD** the 15 December load; do not drop.

## Conceded
- curlytron-1 arithmetic and boundary figures check out (75 days, 750,000, $44,800 against $29,800; $15,200 if 15 Nov is also missed), and match mine.
- curlytron-3 (= P-1) removes the failure on the supplied facts and I accept it. It is falsified if the table no longer holds the original IDs, or if the match does not return 910,000, at 10,000 per day. The principle assessment is the one in my 1A: the load owns exclusion, no second rule goes into step 2, and the loader-level debt remains.

## Challenges
1. **"Two independent derivations" (curlytron-3, gate before step 3):** they are not fully independent, because both rest on the same ID equality and the same table. If an original was stored under a different or altered ID, the filter and the expected amount would err together. The 910,000 and per-day 10,000 counts, computed from the supplied facts, are the independent control and must stay a hard stop. The customer-month comparison checks the load and the job, not the matching.
2. **The fixed "unmatched = 1,490,000" gate with curlytron-5:** it is right for a first attempt only. After a partial load, a rerun of the anti-join correctly returns fewer unmatched rows, so the gate would block a legitimate resume or invite someone to waive it. The resume rule should be: inserted so far + still unmatched = 1,490,000, using a recorded load batch.
3. **curlytron-2, "any day before 5 November would have exposed the fault":** this holds for the 5 December rehearsal date, but a usage day from 5 to 14 November would have passed then and failed on 15 December. Any new rehearsal must evaluate the window as of the real load date (as moebot-2 says). My own G2 should be revised to say so.
4. **Delay claim:** correct, no challenge.

## New, compact
- **larrynator-5** (suggested P2, Assumed, Low-Medium; a condition on the rehearsal gate): the check depends on when each event *reached* the table. If the rehearsal copy restamps arrival times when it is made, every original looks recent and all repeats drop, giving another false pass. Criterion: the copy keeps the original arrival timestamps; the unfiltered control run must show repeats on 1 September.

## Registry check
F-01 to F-04 keep the meaning of my findings. F-05 does not list me as an alias, although larrynator-3 noted the missing removal procedure; that part sits in F-04. No material change.
