# Phase 3: curlytron (delta only; all Proposed, nothing run)

- **One frozen list drives everything.** After queueing starts, run P-1 and save the unmatched IDs (with customer and month) before the first insert; never overwrite it on a retry. It is the load input, the back-out list, and the source of the expected invoice lines (count x $0.02, total $29,800). Step 2 runs unchanged and must equal those lines; any mismatch means no invoices go out.
- **Failure responses.** Pre-load counts wrong: insert nothing, release the queue, investigate. Load fails partway: insert only saved IDs still absent, or delete saved IDs that are present. Choose well inside the 48-hour queue limit (a full second load needs 4 hours).
- **On the resume ruling (accept, one condition).** "Recorded list" must mean this pre-insert list, not a log written as rows go in, because a log can lag a crash and miscount inserted rows; the check that can actually catch trouble is matched IDs outside the list = 910,000.
