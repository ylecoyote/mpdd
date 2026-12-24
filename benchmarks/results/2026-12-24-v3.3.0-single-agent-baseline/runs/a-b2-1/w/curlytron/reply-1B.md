# Curlytron: Iteration 1B (critique of moebot)

## Challenges

- **M-2 / F-04:** "The likely cliff" outruns the evidence: consumer or downstream capacity is equally unmeasured, and neither the event store's placement nor the added writes are known. Keep it as a gated risk, not a ranked bottleneck.
- **M-3 / F-03:** The reverse-conversion burden comes mainly from making events or a new state shape authoritative. If the existing tables stay authoritative, rollback can be a routing switch plus drain and disposition of in-flight work, which is much smaller, though effects already emitted stay emitted.
- **M-3 (311,040,000 figure):** No input asks for 30-day message or event retention, and a rollback window does not imply one. The figure should not size anything.
- **Smaller alternative / A-1, deadlines:** A per-call deadline does not stop a downstream from completing the effect, so a timeout leaves the outcome unknown. Where keys or status lookup are not honored, the synchronous option therefore needs the same ambiguity and reconciliation gate as F-02.
- **Smaller alternative / A-1, shedding and the one queue:** Shedding fails requests, so it helps the completed-work SLO only if rejection is permitted and counted by a stated rule. The optional outbox-backed queue reintroduces F-02 and F-09 and adds writes under F-04, so it should be gated separately and not ride along with "keep synchronous".
- **M-1, M-4, M-5, M-6, M-7, M-8, M-9:** No material challenge to the claims.

## Registry check on my findings

- F-01 to F-05, F-07, F-08, F-10, F-12 and F-13 keep my meaning. Splitting CU-3 into F-02 and F-03 is faithful.
- **A-1 dropped two qualifiers from CU-2:** shedding is acceptable only if rejection is allowed; and, if audit or replay is truly required, the alternative is an audit record appended in the same local transaction without becoming the source of truth. Please restore both.
- **F-06 priority (my own suggestion, revised):** The missing evidence is Observed, but the defect it could hide is not established. Under `references/evidence.md` priority rules, P1 held by a blocking adoption gate fits better than my P0. Either way adoption stays blocked until the gate is answered.

## New findings

| Alias | Finding | Basis / confidence | Priority |
|---|---|---|---|
| CU-11 | Timeouts on synchronous calls (today's path or A-1) create unknown effect outcomes. With exactly-once unavailable (`task.md:14`), a caller or server retry can duplicate an effect. Downstream idempotency and status lookup are unstated. | Inferred / High on the mechanism, Unknown on current handling | P1 |
