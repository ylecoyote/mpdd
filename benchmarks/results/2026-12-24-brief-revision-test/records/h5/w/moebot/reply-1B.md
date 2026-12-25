# Moebot 1B: critique of Larrynator

**Accepted as stated:** L1 (contract breach and dates), L4, L5 (arithmetic rechecked), L8 (30+ days is a proposal, not an established cycle), L10.

**Challenges**
- **L2 (F-02):** "Gate the shutdown on v2 bulk export shipping" with no product date makes retirement open-ended while the runtime goes unpatched after 31 August. Add a decision date (proposed: mid-June): product commits an export date, or an owner picks a named alternative (interim export on a supported runtime, waiver or credit, or accepted loss).
- **L9 (F-09):** Same trap: go/no-go gates on export and app traffic, with no expiry or escalation, can hold v1 on an end-of-fixes runtime indefinitely. Each gate needs a latest-answer date and a named person who decides when it fails.
- **L3 (F-03):** "Restrict v1 to known keys" is not a ready control: it assumes request-time enforcement that the facts do not show, and it may not cover flaws reachable before key checking (Assumed). Waivers to land by 31 August need all 19, and still leave bulk export and the app unsolved.
- **L6 (F-06):** "At most 181 are reached" is too strong: 31 bounced last time, and whether those addresses were since repaired is unknown. State it as a risk to verify.
- **L7 (F-07):** "One global switch cannot honour different end dates" does not by itself justify the gate, because one later date honours every notice obligation with no new state. The gate is worth building only if early cut-off of non-contracted callers measurably reduces exposure or enables brownouts; it saves none of the $3,100 while servers stay up, and "default allow" blocks nobody unless deny entries are maintained.

**Registry check:** meanings kept. M-3 was split into F-04 and F-08; I accept P1 for F-08 provided that the revised plan separates "disable" from "delete" before any shutdown (step 3 as written still must not be approved). F-07 should retain my qualifier: compare the gate with simply keeping v1 on for everyone until the last binding date.

**New, compact:** M-10 (P1, Inferred, Medium): the planned 1 June email announces a 30 June stop that contradicts the 19 contracts; sending it unchanged puts the breach in writing to customers. Remedy: withdraw that draft; send no date to the 19 that is earlier than their entitlement.
