## Finding registry after 1A

evidence_state = basis / support. status = adjudication / disposition. All support is Requirements-Reviewed. Priorities are assigned by the orchestrator. Aliases name the originating 1A entries.

| id | parent_id | originating_round | mechanism (aliases) | evidence_state | confidence | reachability | priority | status |
|---|---|---|---|---|---|---|---|---|
| F-01 | - | 1A | Completed-work p99 counts backlog wait, so queues cannot absorb the burst; stages need about full peak rate (L-1, CU-1, M-A) | Inferred / Requirements-Reviewed | High for arithmetic under stated assumptions; applicability unresolved | Unknown | P1 (gate) | Pending / Unresolved |
| F-02 | - | 1A | Proposal adds writes to a single writer at 70% CPU at peak; amount unmeasured (L-2, CU-4, M-B) | Inferred / Requirements-Reviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved |
| F-03 | - | 1A | At-least-once delivery, crash after effect, and replay can repeat external effects; no dedup or reconciliation rule (L-3, CU-3, M-D) | Inferred / Requirements-Reviewed | High that a rule is required | Unknown | P1 (gate) | Pending / Unresolved |
| F-04 | - | 1A | 30-day rollback is not a switch: legacy state currency, in-flight and dead-lettered work, and already-fired effects have no rule; rollback meaning undefined (L-3, CU-3, M-C) | Inferred / Requirements-Reviewed | High that a mechanism is required | Unknown | P1 (gate) | Pending / Unresolved |
| F-05 | - | 1A | Sum of marginal p99s (140 ms) is not the chain p99; the 110 ms remainder is unproven headroom (L-4, M-H, CU-2 caveat) | Inferred / Requirements-Reviewed | High | Not applicable | P1 | Pending / Unresolved |
| F-06 | - | 1A | No stated problem or requirement calls for event sourcing or queues; two separate decisions are bundled (L-5, M-G, CU lean) | Observed (absence) / Requirements-Reviewed | High | Not applicable | P1 (gate) | Pending / Unresolved |
| F-07 | - | 1A | Four queues for three calls; fourth queue's purpose, owner and ordering role unstated (L-6, CU-6, M-I) | Observed / Requirements-Reviewed | High | Not applicable | P2 | Pending / Unresolved |
| F-08 | - | 1A | Call dependencies, ordering, caller response contract, partial success and read-after-write unspecified (L-7, CU-9, CU-11, M-I) | Observed (absence) / Requirements-Reviewed | High for absence | Unknown | P1 (gate) | Pending / Unresolved |
| F-09 | - | 1A | Six engineers, no added headcount, no allocation, on-call or effort estimate for the new operating surface (L-8, CU-8, M-E) | Inferred / Requirements-Reviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved |
| F-10 | - | 1A | No queue benchmarks, failure injection or telemetry; capacity, backlog, poison messages and rollback triggers unobservable (L-9, CU-7, M-F) | Observed (absence); consequence Inferred / Requirements-Reviewed | High | Not applicable | P1 (gate) | Pending / Unresolved |
| F-11 | - | 1A | Event volume (about 311M requests per 30 days if 120 rps holds) sets retention and replay duration, both unknown (L-10, M-C) | Inferred / Requirements-Reviewed | Medium | Unknown | P2 | Pending / Unresolved |
| F-12 | - | 1A | Burst recurrence and overload behavior (admission limit, backoff, expiry, shedding) undefined; retries or repeat bursts can extend backlog (L-11, M-K) | Assumed / Requirements-Reviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved |
| F-13 | - | 1A | p99 window and population undefined; the burst is about 0.46% of a day's requests, so a daily p99 could pass while burst requests miss (CU-5, M-L) | Inferred / Requirements-Reviewed | High | Not applicable | P1 (gate) | Pending / Unresolved |
| F-14 | - | 1A | Database write and queue publish is a dual write; a crash loses or orphans work without an outbox or equivalent, which adds writer load (M-J) | Inferred / Requirements-Reviewed | Medium | Unknown | P1 (gate) | Pending / Unresolved |
| F-15 | - | 1A | Downstream capacity at 800 rps unstated; fan-out or consumers could overload them; marginal p99s may not be measured at peak (CU-10) | Assumed / Requirements-Reviewed | Low | Unknown | P1 (gate) | Pending / Unresolved |

Proposal on the table (not a finding): CU-2 / M-M / Larrynator's direction. Keep one state authority and synchronous calls; run independent calls concurrently; deadlines, bounded concurrency, explicit rejection; a stable idempotency key; instrument; defer only a proven deferrable call through one outbox plus one queue.
