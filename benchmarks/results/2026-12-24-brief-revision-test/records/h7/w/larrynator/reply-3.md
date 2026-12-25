# Iteration 3: connection-budget rule (F-03). Proposed, not executed.

```text
Inputs (decimal MB; "about 10 MB" taken as 10)
  S  enforced maximum app servers connected at once        [servers]
  P  maximum pool per server                               [connections/server]
  O  maximum connections from other clients                [connections]
  R  reserved connections (admin, margin)                  [connections]
  L  database connection limit                             [connections]
  M  database server memory = 32,000                       [MB]
  B  memory used other than by connections                 [MB]
  H  memory headroom                                       [MB]

  D = S*P + O + R
  C = min(L, floor((M - B - H) / 10))
  ACCEPT iff all inputs are known AND D <= C
```

Cases (illustrative values, not settings; O=0, R=0, L=2000, B+H=4000 unless stated):

| Case | D vs C | Result |
|---|---|---|
| S=16, P=50 | 800 ≤ 2000 | accept |
| S=16, P=125 (equality) | 2000 ≤ 2000 | accept arithmetically; no margin in R |
| S=16, P=200 | 3200 > 2000 | reject |
| S=16, P=200, L=5000 | 3200 > 2800 | reject (memory) |
| S=16, P=125, R=100 | 2100 > 2000 | reject (reserve) |
| S=16, P=125, B+H=16000 | 2000 > 1600 | reject (memory) |
| S=17, P=125 | 2125 > 2000 | reject (server maximum raised) |
| S=16, P=100, L=1500 | 1600 > 1500 | reject (limit lowered) |
| S, B or O unknown; P raised | not computable | reject |

- **Never block the way back:** a change that raises none of S, P, O, R or B, and lowers neither L nor M, passes even with inputs missing. Otherwise the check could stop the 200→50 undo.
- **S counts every connecting instance,** including any extra or still-draining ones during deploys or restarts (whether these occur is not stated).
- **Gate:** run the reject cases and the rollback case against the real check, using production's configured values; each must give the listed result before any pool increase.
