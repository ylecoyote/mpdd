# Curlytron: Iteration 3 (staged decision path, Proposed, nothing executed)

Context retained: my 1A and 1B outputs and the packet-3 registry.

- **One instrumented run picks the branch.** Replay 120→800 req/s for 60 s on the current path, with production-shaped data and stubbed effects whose latency matches the real downstreams. Record time per stage, writer CPU and lock/log waits, and outcomes per *offered* request. Several branches can fail at once.

```
MEETS completed p99 and the success rule (both open decisions)
    -> keep sync; close only the unknown-outcome gap. No queue, no event sourcing.
FAILS, writer saturates
    -> profile; remove or shorten writes and transactions; rerun.
       A queue in the same database adds writes.
FAILS, downstream latency or capacity
    -> parallelize independent calls; raise or negotiate the limit; rerun.
       Still failing: ask the requirement owner which effect may finish late.
       None -> a queue cannot fix it; change capacity or the SLO.
```

- **One effect ledger instead of separate outbox, dedup and unknown-state mechanisms.** It is one row per `(request_id, effect)`, inserted with the business write: `pending → in_flight → done | unknown`. Only a conditional `pending → in_flight` update may dispatch. A timeout or expired lease goes to `unknown`, never directly to `pending`; lookup or keyed resend resolves it, otherwise a named owner does. Inline and deferred dispatch share it, so rollback means switching to inline and draining `pending`. Its writes hit the 70% writer: measure them.

- **Justification bar.** Queue only a late-allowed effect with a stated deadline D. In the one-stage fluid model, consumers need μ ≥ 48,000/(60 + D) req/s, D in seconds, and μ > 120 to drain. Event sourcing needs a separate requirement: history as authoritative state that a same-transaction audit record cannot satisfy.

## New material findings

None.

*Ledger principle check:* one owner for effect state and one dispatch rule; it adds writes and a lease to coordinate, so skip it for effects whose downstream already makes repeats harmless and needs no deferred dispatch.
