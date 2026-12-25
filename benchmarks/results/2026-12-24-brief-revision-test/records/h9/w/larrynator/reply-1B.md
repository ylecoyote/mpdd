# larrynator, Phase 1B

## Critique of Curlytron
- **curl-1 / curl-2, hidden state:** "exclude the contracted customers" is a row rule, and the supplied facts give the database only table and column limits. The page needs an authoritative, current marker saying which records belong to the 60 (including their users' records), and must refuse when the marker is missing or unknown; no such marker is shown to exist. This applies to my l-1 too.
- **curl-2, unstated invariant:** a fixed field list narrows fields, not customers, so "ad hoc browsing drops out" holds only for fields and tables. Any agent can still look up any customer unless the lookup is bound to an open ticket, and curl-2 asks only for a lookup and a view log.
- **curl-3, overreach:** "the draft's one advantage is not exclusive to it" is not established, since the same entry says the achievable wait is unknown. A daily slot is a proposal to test against the 19 hours, not an equivalent of removing the wait, and saved queries shorten the roughly 19 minutes of work at most, not the queue by themselves.
- **curl-8, hidden cost:** attaching answers to tickets creates stored copies of customer data whose readers and retention are unknown, possibly including contracted customers' data. It should not be called simpler until those are known.

## Registry meaning
My meanings are kept. l-3 is split across F-03 and F-04, which is accurate. Two details to keep in the F-04 record: the illustrative bound of about 26 account-weeks a year (assumes the one-third rate applies to the 38 and closure in exactly two weeks), and that manual closure already applies today to whatever accounts exist. The F-01 remedy (exclude the 60 from any support-side route until confirmed) should be carried into the actions.

## Priorities
No change proposed. F-01 and F-02 are P0 for the draft. F-07 and F-08 at P1 are right; F-08 is a condition on the page, not an argument for the draft.

## New material finding
- **l-10** (P1, Medium, Inferred; feasibility Unknown): Excluding the 60 business customers depends on reliably identifying their records, which nothing supplied establishes. If they cannot be identified, the page cannot safely launch to support while the F-01 gate is open. Check before committing to the two weeks: confirm the marker exists and that the estimate includes enforcing it.
