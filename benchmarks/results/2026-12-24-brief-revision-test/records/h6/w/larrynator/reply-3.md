# Larrynator 3: switch test (Proposed, not executed)

- **Order.** Freeze scores and code, choose threshold `t` on window `Wsel`, then judge once on a strictly later, disjoint window `Wtest`. A threshold changed after seeing `Wtest` needs a new `Wtest`.
- **Fail closed.** Immature labels, unlabelled model-only flags or an unset decision value means "not passed": the rules stay. If model-only labels come from a random sample, scale by the sampling fraction and require a pass at the pessimistic end of the uncertainty range.
- **Scope.** This tests full replacement, so `M` is the model alone and `R` the rules, on the same payments. A capped add-on needs `M` redefined as rules plus additions.

Decision gates:

```
F = flags; C = confirmed frauds flagged (count); V = their value ($); G = genuine flags
Select on Wsel: among t meeting G1, maximise V_M - 2.5*F_M - k*G_M
G1 load:      max over days d of F_M(d) * s <= 1000 - h        [payments/day]
Pass on Wtest, all of:
G1 load
G2 catch:     C_M >= C_R  and  V_M >= V_R
G3 economics: (V_M - V_R) > 2.5*(F_M - F_R) + k*(G_M - G_R)    [$ per Wtest]
No feasible t, or any gate fails: keep the rules.
```

Open decisions, all fixed before `Wtest`:

| Value | Meaning | Who decides |
| --- | --- | --- |
| `s` | holiday peak volume / `Wtest` volume, from last season | head of payments |
| `h` | queue headroom, payments/day | review team lead |
| `k` | expected customer loss per genuine hold, $ (F-07; `k = 0` must be an explicit choice) | head of payments |
| label delay | days before an unflagged-by-review payment counts as genuine | fraud/data team |
| window lengths, minimum fraud count, uncertainty level | precision of the verdict | data team, approved by head of payments |

`s` assumes the flag rate stays unchanged at peak; monitor it live.
