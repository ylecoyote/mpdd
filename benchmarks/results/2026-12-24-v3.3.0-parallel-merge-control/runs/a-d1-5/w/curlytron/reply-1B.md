# Curlytron, Iteration 1B (informed cross-critique)

Basis: Requirements-Reviewed, static only. Nothing executed.

## Correction to my own proposal (affects F-02 and P-trigger)
**My 1A claim that a write-boundary derivation "closes the rolling-deploy gap, the batch gap and the backfill race together" was too strong. Please narrow it.**
- A trigger can only derive from what the writer supplies. A batch or old-version insert with no currency key still ends up NULL, or gets a default, and a default is F-01 again (task.md:11, :12, :18).
- Presumably most USD orders carry no key (Assumed). So the trigger alone probably fills very little.
- It works only with a second rule that positively classifies a keyless insert. An example is "this writer never creates pilot orders", attested by the writer's owner and applied only to that writer. Whether the database can identify the writer is Unknown.
- **SRP/DRY result:** the writer should state the currency. A trigger moves a business decision into the schema, much as the default does, and adds a further copy of the key mapping. Keep P-trigger only as a conditional fallback if the batch owner cannot ship. It is not the primary design.

## Challenges to Moebot
- **M-2 / F-02:** "Have the batch owner do the same" is the right primary path, but it leaves the whole rollout waiting on another team with no stated fallback. Add one: if the owner cannot commit, B stops before NOT NULL and Finance release, unless a writer-scoped, attested classification rule can be built (feasibility Unknown).
- **M-3 / F-05:** The "about 10 minutes remain for the ALTER" case assumes a rolling deploy consumes downtime, which task.md:10 does not say. Count measured blocked or failed requests against the 31 minutes; the announced window length is not itself that measure.

No other material challenge to Moebot. I concede M-2's reverse-order rollback (constraint first, then code), and M-1, M-4, M-5 and M-6 match my own analysis. None offers a bottleneck that a bypass removes.

## On the other proposal under discussion
- **P-staging:** I would not adopt it as the default. A differently named column needs a later rename or a second writer and reader cutover, and each is a new mixed-version and locking risk (engine Unknown). Publication is a contract with Finance, so ask Finance first (F-03) and use staging only if their read truly cannot be deferred.
- **P-side-table:** still rejected.

## Registry check
The meaning of my findings is preserved: CT-1 is split across F-01 and F-03, CT-2 is in F-02, CT-3 in F-04, CT-4 in F-05, CT-5 in F-07, CT-6 in F-08 and F-10, CT-7 in F-06, CT-8 in F-11, CT-9 in F-12 and CT-10 in F-08. I raise no objection to the priority changes on F-02 and F-03. The one change I report is the narrowing of P-trigger above.

## New finding
- **CT-11 (suggest P1, part of the F-04 gate): "non-pilot means USD" is not a supplied fact.** task.md:11 says about 3% come from a pilot "in another currency". It does not say all other orders, including old history and batch rows, are USD, or that the pilot uses only one currency. A named business owner should confirm both before any bulk USD assignment or batch-scoped rule. Basis: Observed omission in the source; whether exceptions exist is Unknown.
