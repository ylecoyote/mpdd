# Larrynator, Iteration 3 (all Proposed; none executed)

- **Invariant (F-01):** with age(e) = days since the recorded event, entry e may be deleted only if age(e) > R(type). R(Application) = R(Web request) = R(Build) = 30; R(Payment access) >= 365. An entry exactly R days old is kept. If the system expires in batches or ages from ingest time (both unknown), it must err toward keeping.
- **Order (F-04):** set and read back R(Payment access) >= 365, and confirm every payment access source writes to that type, *before* any 30-day value or global default takes effect. If any check fails, payment data stays under the current 365-day setting and the cut does not activate.
- **Transition on 1 February (F-02, F-06):** entries with 30 < age <= 365 in the three cut types become deletable at once: 335 days x (260 + 110 + 26 = 396 GB/day) = 132,660 GB (132.66 TB), unrecoverable. Payment access entries with age <= 365 deleted: 0. A later return to a longer period restores nothing; full depth rebuilds only from data still held, one day per day.

## Gates (all before 1 February)
- **G1 (F-01, F-04):** effective periods read back as 30 / 30 / 30 / >= 365; routing check passes; if a deletion preview exists (unknown), it lists no payment access entry with age <= 365. Fail: do not activate.
- **G2 (F-02):** a person with authority over incident risk, with security team input, accepts 30 days for Application and Web in writing or sets a longer R. Fail: hold the Application and Web cut.
- **G3 (F-06):** security team confirms no open or under-review matter needs older Application or Web entries, or export is completed and checked readable. Fail: delay the cut for the affected type.
