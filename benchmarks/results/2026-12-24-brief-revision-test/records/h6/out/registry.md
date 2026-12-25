# Finding registry (after 1A)
Columns: id | parent_id | originating_round | mechanism | evidence_state | confidence | reachability | priority | status
(aliases: L = Larrynator, C = Curlytron, M = Moebot)

| id | parent | round | mechanism | evidence_state | conf | reach | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 (L-1, C-1, M-1) | - | 1A | At the tested threshold, live flags are about 63,640/month (2,121/day) against about 1,000/day review capacity; held payments pile up (about 1,121/day) | Inferred / Unreviewed | High | Assumes test rates transfer | P0 | Pending / Unresolved |
| F-02 (L-2, C-1, M-2) | - | 1A | "Right 97% of the time" holds only on the half-fraud test set; live share of flags that are fraud about 5.9% (rules 14.0%) | Inferred from Observed / Unreviewed | High | same | P1 | Pending / Unresolved |
| F-03 (L-3, C-2, M-3) | - | 1A | At this threshold, 520 extra catches ($44,200/month) cost 40,440 extra reviews ($101,100/month): net about -$56,900/month before customer loss | Inferred / Unreviewed | Medium-High | assumes all flags reviewed, review stops fraud, $85 applies | P0 | Pending / Unresolved |
| F-04 (L-4, C-4, M-6) | - | 1A | 94% vs 81% compares false-flag rates of 3% and 1%; which system is better at equal load is unknown. Do not reject the model itself | Observed / Unreviewed | High | n/a | P1 | Pending / Unresolved |
| F-05 (L-5, C-5, M-4) | - | 1A | Threshold picked as best on the test set: 94%/3% optimistic by an unknown amount; "best" undefined and not tied to live mix, capacity or cost | Observed practice, Inferred effect / Unreviewed | High | unknown size | P1 | Pending / Unresolved |
| F-06 (L-6, C-6, M-5) | - | 1A | Training and test from the same Jan-Jun months; later months and holiday season untested | Observed scope / Unreviewed | Medium | unknown | P1 | Pending / Unresolved |
| F-07 (L-7, C-7, M-7) | - | 1A | Customer loss from held genuine payments unmeasured; genuine holds rise from about 19,960 to 59,880/month | Observed gap / Unreviewed | High | unknown size | P1 | Pending / Unresolved |
| F-08 (C-8, M-8) | - | 1A | A next-week cutover before the holiday season has no stated rollback trigger, backlog limit or owner; peak volume not supplied | Assumed / Unreviewed | Medium | unknown | P1 | Pending / Unresolved |
| F-09 (L-8, M-9) | - | 1A | Counts and one $85 average do not show the value of the particular extra frauds caught | Assumed / Unreviewed | Medium | unknown | P2 | Pending / Unresolved |
| F-10 (C-1, part) | F-01 | 1A | If only about 30,000 of 63,640 flags are reviewed in no useful order, about 1,770 of the model's frauds are reviewed, below the rules' 3,240 | Inferred / Unreviewed | Low-Medium | unreviewed-hold rule not supplied | P1 | Pending / Unresolved |
| F-11 (L proposal, M cheapest path) | - | 1A | In a record-only run, model-only flags on unheld payments get fraud labels only from later reports; recent weeks incomplete and labelled differently from reviewed holds | Inferred / Unreviewed | Medium | delay not supplied | P1 | Pending / Unresolved |

## Proposals (not findings)
- P-1 (all): keep the rules deciding; run the model record-only, keep scores; switch only if at a threshold fixed beforehand, on later payments, combined flags stay at or under 1,000 on the peak day and the model beats the rules (count and dollars / extra fraud x $85 > extra reviews x $2.50).
- P-2 (C-3): use spare review slots (about 6,800/month) to (a) review a sample of model-only flags without holding them, then (b) add holds only for the highest-scored model-only payments on top of the rules, capped, with a queue-limit switch-off.
- P-3 (L): now, compare the rules' actual daily flag count with the predicted 773.
