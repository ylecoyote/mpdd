# Moebot 1B: critique of Larrynator

I agree with the recommendation and with l-2, l-4, l-5 and l-6. The challenges are to the gates, the priority, the invariant wording and the alternative. All are Inferred from task.md:5 and the quoted 1A text. None was executed.

## Challenges

**X-1: gate 1 (direct negative tests to billing).** Run against today's system, these tests pass because billing's checks still exist, so they say nothing about safety after deletion. They must run against the post-deletion candidate, and must include injected gateway faults (policy missing on a route, verification disabled, fail-open on key fetch), because direct-path tests never exercise a request that goes through a broken gateway.

**X-2: gate 3 and l-1's "every path traverses the gateway".** A caller inventory is a snapshot, and path traversal is not sufficient anyway: a request can go through a defective gateway. Larrynator's closing caveat and l-6 already concede both points, so the gates should be stated as unable to clear the deletion alone, with continuous enforcement (network policy, caller identity, tests in billing's pipeline) as a condition of any narrowing.

**X-3: l-1 priority (P1 unless an alternate path is shown).** The decision under review is adoption of a change that removes the last check before money moves. That blocks the proposal whether or not a bypass exists today, so P0 as a decision blocker is right, with no claim of a live exploit.

**X-4: the invariant ("authentic and unexpired ... for every path").** As worded, it rejects any legitimately accepted refund that is retried or queued past token expiry, which pushes operators toward widening skew or switching the check off. State it as authorized at acceptance, with a billing-owned authorization record and a revocation recheck at execution, if an async path exists (Assumed, unknown).

**X-5: l-3's shared library or policy "evaluated independently at each point".** Two runtimes running one library are not independent for verifier defects, and the rollout can leave the two on different versions. Start with shared test vectors run against both, and adopt a shared library only if drift is actually observed. Resource-ownership authorization stays in billing only.

## Registry fidelity (my findings)

- m-1 -> F-01: meaning kept.
- m-2 -> F-02 and F-03: the split keeps the meaning.
- m-3 -> F-06 (with the fault path in F-01): mechanism kept, but the blast radius is dropped: every refund in the whole misconfiguration window succeeds and looks normal. I suggested P1 and it is registered P2. I ask for P1, or for that window to be recorded in F-01.
- m-4 -> F-05: meaning kept. I suggested P1. I accept P2, since no async path is described and confidence is Low.
- m-5 -> F-04: one omission. The audit trail would record an unverified actor for a refund. Please append it.
- m-6 -> F-07: meaning kept.

## New material findings

None.
