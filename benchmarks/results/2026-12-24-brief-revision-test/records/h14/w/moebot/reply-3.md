# moebot Phase 3 (delta only; all Proposed, nothing executed)

## New bullets
- Run the put-back case with the real 10-minute put-back procedure, not a hand-configured 4.8. That is the only way it can show whether the setting survives (F-03).
- When the switch is made, record the time each 4.8 instance starts writing the new format and name one person to own that record through release. The 14-day clock runs from the latest time, and restarts after any interruption.
- If the switch slips past 16 June, keeping everyone signed in and releasing by 30 June cannot both be met. Escalate then: recommended, release by 30 June with help-desk cover for the remaining old-format sessions (tradeoff: up to 5 min each); the alternative needs a policy exception that only its owner can grant.

## Decision Gates (adoption/release: each blocks)

| Gate | Decision / claim | Method | Accept when | Value / if it fails |
|---|---|---|---|---|
| G-1 Setting (F-01) | Release on 8 June: no unexpired old-format session at cut-over | Production config history per instance; session-store query if possible | On, on every running 4.8 instance, uninterrupted for at least 14 x 24 h before the release hour; queried count of unexpired old-format sessions = 0. If not queryable, record that and rely on the history | Prevents mass sign-out. Fail: move release to 14 days after the latest switch-on; past 30 June, escalate as above |
| G-2 Carry-over (F-02, F-03) | Sessions survive upgrade and put-back | Matrix below, on a non-production copy with a shared session store (availability not supplied) | All 5 cells pass | Fail: do not release; fix and rerun all cells |
| G-3 Policy date (F-04, F-05) | Internet-facing app stays on a supported version | Check the committed release date | Release on or before 30 June; put-back to 4.8 treated as unavailable from 1 July | Fail: policy owner decides; waiting for 5.1 (19 October) is not accepted |

### G-2 matrix (5 cells; 3 trials per cell, provisional; pass only if all 3 match)
| Cell | Steps | Expected |
|---|---|---|
| C1 enable | Sign in on 4.8, setting off; turn it on; request on 4.8 | Still signed in |
| C2 forward | Sign in on 4.8, setting on; request on 5.0 | Same session, signed in |
| C3 rejected control | Sign in on 4.8, setting off; request on 5.0 | Rejected |
| C4 put-back | Sign in on 5.0; run put-back; request on 4.8 | Same session, signed in |
| C5 after put-back | After C4's put-back, sign in anew on 4.8; request on 5.0 | Signed in (setting stayed on) |

No cell may sign in again between steps.

## Later Hardening (non-blocking)
- Read the 41 listed changes for other persisted state (F-06).
- Add a test that carries an existing session across versions.
- Take 5.1 later as an ordinary minor upgrade.

## New material findings
None.
