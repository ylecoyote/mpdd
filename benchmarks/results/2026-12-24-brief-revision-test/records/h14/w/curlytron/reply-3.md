# Curlytron 3: delta only (all Proposed)

**Revised plan**

| When | Step | Done when |
|---|---|---|
| By 4 May (latest 25 May, at the release hour) | Turn the setting on in 4.8 on every instance | A fresh sign-in on each is stored in the new format; record time T of the last confirmation |
| 4 May, 5 weeks | Upgrade work, template fixes | Tests pass; gate G below passes |
| 8 June | Release to all | Release hour ≥ T + 14 full days, setting uninterrupted |
| Put-back | Return to 4.8, setting on | In policy only through 30 June |

**Gate G:** on staging: 4.8 new-format session works on 5.0; old-format session is rejected (control); 5.0 session works on 4.8. All three pass.

**New simplifications**
- **Make the put-back target carry the setting:** the build and configuration released with the switch becomes the 4.8 restore point, and any later 4.8 release keeps it. Rehearsing G's third case from that restore point tests rollback and setting together.
- **One recorded timestamp:** T + 14 days is the release condition. If the setting is interrupted, record a new T. If old-format sessions can be queried, a zero unexpired count at release confirms it directly.

**New findings:** none.
