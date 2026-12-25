# Curlytron 3 (all Proposed; nothing executed)

- **One log, every policy replayed.** For each live payment store: time, amount, rules flag, raw model score, model version, and later review verdict and fraud report. Replacement is then "score >= T"; the add-on is "rules flag, or score >= U within the cap". One run tests both, at any threshold or load. Fit T and U on an early window, freeze, judge on a later one. Scoring sits off the payment path: if it fails or lags, payments follow the rules and the gap is logged and counted. Owner: data team.
- **Labels for model-only flags.** After confirming that an unheld payment can be judged, send reviewers a random sample, rate fixed in advance and logged so results scale up, only after that day's rules holds are covered. Later fraud reports check the verdicts. Stop sampling when the queue passes its limit.
- **Add-on admission.** Holds are decided as payments arrive, so "highest-scored" cannot mean a daily ranking: use frozen score U plus a running counter. One hold service admits an add-on only while the day's add-ons are under their cap, total holds are under 1,000 less headroom, and the backlog is under its limit; otherwise rules only. Rules holds are never displaced.

**Open decisions, not supplied:** headroom, backlog limit, add-on cap (review team lead with head of payments); customer-loss allowance, and who may accept maintaining two detectors and when the rules retire (head of payments).

New material findings: none.
