# Finding registry (after 1A registration)
Columns: id | parent_id | originating_round | mechanism | evidence_state (basis/support) | confidence | reachability | priority | status (adjudication/disposition). Aliases follow the mechanism.

F-01 | - | 1A | Anyone who knows staff addresses can lock any or all accounts: 5 wrong passwords, no expiry, public unthrottled page, reset-only unlock, Support cannot act, no other way to see bookings (task.md:10,17,18,20,22,23). [l1,c1,m1] | Observed rules, Inferred abuse/Unreviewed | High | Unknown (needs staff names) | P0 | Pending/Unresolved
F-02 | - | 1A | The 3-links-per-24h cap closes the only way out of a lock: an outsider (or the user's own repeat presses) uses up the allowance; the owner then gets nothing and the same message (task.md:9,10,20,23). [l2,c1 step 4,m2] | Observed rules, Inferred sequence/Unreviewed | High | Unknown | P0 | Pending/Unresolved
F-03 | - | 1A | Recovery depends wholly on email; no assisted or fallback path for mail outage, unreachable or filtered mailbox (task.md:10,17,19,23). [l10,c2,m4] | Inferred/Unreviewed | High for the dependency | Unknown | P1 | Pending/Unresolved
F-04 | - | 1A | Nothing says a completed reset or a newer request voids other outstanding links; up to three can be live (task.md:8,9,12). [l3,c3,m6] | Observed omission/Unreviewed | High | Unknown | P1 | Pending/Unresolved
F-05 | - | 1A | "Works once" does not say what spends the link; opening (scanner, preview) or a rejected password may burn it (task.md:8,11). [l3,c3,m3] | Observed omission, Assumed effect/Unreviewed | Medium-Low | Unknown | P1 | Pending/Unresolved
F-06 | - | 1A | Per-account lock does not limit guessing spread across accounts; no per-source or site-wide limit (task.md:10,18,20). [l4,c5] | Inferred/Unreviewed | Medium (counter reset rule unstated) | Unknown | P1 | Pending/Unresolved
F-07 | - | 1A | No notice to the owner on lock, no alert on mass lock or reset spike, no stated event log (task.md:10,12,23). [l7,c6,m14] | Observed omission/Unreviewed | High | Not applicable | P1 | Pending/Unresolved
F-08 | - | 1A | Link security properties unstated: unguessable token, hashed storage, link host from configuration, not logged or leaked (task.md:8). [l9,m8] | Observed omission, Assumed vulnerability/Unreviewed | High that unstated | Unknown | P1 | Pending/Unresolved
F-09 | - | 1A | Counter semantics undefined: when "in a row" clears, whether 24h is rolling, what counts as sent, atomicity under parallel requests (task.md:9,10). [c11,m7] | Observed gap, Inferred race/Unreviewed | Medium | Unknown | P1 | Pending/Unresolved
F-10 | - | 1A | Account existence can leak despite rule 1: sign-in page lock message, or response timing (task.md:7,10,18). [l8,c4,m10] | Inferred/Unreviewed | Low-Medium | Unknown | P2 | Pending/Unresolved
F-11 | - | 1A | Password rule gaps: name/address-derived passwords pass; list unnamed/unowned; no maximum length or counting rule; three languages (task.md:11,18,24). [l5,c7,m12] | Observed omission, Inferred effect/Unreviewed | Medium | Unknown | P2 | Pending/Unresolved
F-12 | - | 1A | No cut-over plan from the six-year-old flow: old links, existing locks, existing passwords, open sessions, old entry points, rollback (task.md:5,11,21). [l6,c8,m11] | Assumed/Unreviewed | Low-Medium | Unknown | P2 | Pending/Unresolved
F-13 | - | 1A | Language of page, link email and notice unspecified; identical-message rule must hold per language (task.md:7,24). [c9,m13] | Observed omission/Unreviewed | Low-Medium | Not applicable | P2 | Pending/Unresolved
F-14 | - | 1A | Public reset page lets a script send up to 2,600 x 3 = 7,800 mails a day to staff through the shared mail service; quota unknown (task.md:9,19,20). [m5; l2 residual] | Inferred/Unreviewed | Medium | Unknown | P1 | Pending/Unresolved
F-15 | - | 1A | The reset notice goes to the same mailbox that receives the link, so a mailbox holder gets both (task.md:12,18). [c10] | Assumed/Unreviewed | Low | Unknown | P2 | Pending/Unresolved
F-16 | - | 1A | No stated response to a suspected takeover: notice gives no action, no staff role can lock, end sessions or send a link (task.md:12,23). [m9] | Observed gap/Unreviewed | High for the gap | Unknown | P1 | Pending/Unresolved
F-17 | - | 1A | Nothing says what a locked user is told at sign-in, so they may not know to reset (task.md:10,23). [l7 part] | Observed omission/Unreviewed | Medium | Not applicable | P2 | Pending/Unresolved

## Updates after 1B (originals kept above)
F-02 (1B) also: Support sees the lock but is given no view of the send cap (task.md:23). Severity depends on F-01: without a persistent lock an exhausted cap denies only a user who has forgotten the password (then P1).
F-05 (1B) also: the text does not say whether the 15 minutes is tested at link open or at password submit (task.md:8).
F-09 (1B) also: whether attempts on an already locked account count (task.md:10).
F-11 (1B) also: reuse of the old password at reset is not addressed (task.md:11).
F-14 (1B) also: a flood may delay genuine reset mail; lock notices (F-07 remedy) would be further outsider-triggered mail; F-14 and F-02 remedies must be set together.
F-18 | - | 1B | A per-source limit (proposed remedy) can shut out a whole clinic if staff share one outbound address and sign in together (task.md:16,17,20). [l11] | Assumed/Unreviewed | Medium-Low | Unknown | P1 (constraint on F-01/F-06 remedy) | Pending/Unresolved
F-19 | - | 1B | Nothing says a locked or delayed account answers right and wrong passwords alike; a difference lets guessing continue against it (task.md:10). [n1] | Assumed/Unreviewed | Low-Medium | Unknown | P2 | Pending/Unresolved

## Updates after phase 2
F-09 (2) also: a completed reset should clear the account's failure delays and send-cooldown state; the text states neither (task.md:10,12).
F-20 | - | 2 | A delay built by holding requests open ties up sign-in capacity, and per-source counter records can grow without limit (task.md:10,20). [m15] | Assumed/Unreviewed | Medium-Low | Unknown | P2 (constraint on F-01 remedy) | Accepted as remedy constraint/Action planned
F-21 | - | 2 | Link life runs from the request, so mail queued under load shortens it; the cooldown rule holds only if delivery under load stays short (task.md:8,19). [m16; curlytron, larrynator same point] | Inferred/Requirements-Reviewed | Medium | Unknown | P1 (related F-14) | Accepted/Action planned
