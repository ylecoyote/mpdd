# Curlytron, Phase 1B

## Critique
- **F-01 / M-1 priority:** I agree with the arithmetic but not with P0: applicability turns on F-10 and the meaning of "completed", so keep P1 with a gate. Narrow the reading too: the bound defeats "queues buy burst headroom", but it binds the synchronous path equally, so it is no evidence that the current path copes.
- **F-11 / Moebot's alternative (load shedding), and my own C-3 step 2:** rejecting excess requests can make the completed-work p99 look good while requests go unserved. Change G2 and F-11 to require a stated maximum rejection rate, counted over offered load.
- **F-03 / Moebot's G3:** with exactly-once unavailable, a consumer killed between effect and acknowledgement will attempt the effect again, so "duplicate no effect" depends on each callee deduplicating or offering reconciliation. Ask the three callee owners first; if neither exists for an effect, do not queue it, and no prototype is needed to learn that.
- **F-05 / Moebot's G3:** the gate tests a one-queue prototype, so passing it says nothing about event sourcing or the four-queue proposal. Label it as the gate for the F-11 alternative only; adopting the proposal would still need a named requirement and its own test.
- **F-02 / M-2:** I agree on the risk, and the bypass is to add no writes: concurrent synchronous calls leave writer work roughly unchanged (Inferred). G2 should record writer CPU per request, so the outbox option is judged on its increment.
- **F-04 / M-4, L-5:** the obligation is real for authoritative events but largely avoidable; see C-9.

## Registry confirmation
- **F-11 changed my meaning:** C-3 step 3 was one outbox table plus one worker, with no separate broker queue. "Outbox and one queue" adds a component. Moebot did propose a queue, so record the two as variants; I prefer the outbox-only one for a single deferred call.
- **F-05 dropped C-7's remedy:** the append-only audit record as the cheaper way to meet an audit need. See C-9.
- **F-08:** C-8 said these unknowns decide whether a call can be parallelised or deferred. F-11 should carry that as a precondition, alongside independence.
- F-01 to F-04, F-06, F-07 and F-09 keep my meaning.

## New
- **C-9 (suggest P2; Inferred, Medium; Proposed):** if history is the real need, keep current-state tables authoritative and append an event record in the same transaction, as derived data that nothing reads to make decisions and that never triggers effects. Rollback then means stopping the append, with no reverse projection and no second authority. Costs and limits: it adds writer CPU (F-02), it is not event sourcing, and completeness depends on every write path appending.
  - First Principles: it serves audit only. SRP: current tables stay the single owner of state. DRY: no business rule is restated in a projector.
