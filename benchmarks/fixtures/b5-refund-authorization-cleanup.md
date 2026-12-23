# Refund authorization cleanup

Use MPDD to review a proposed cleanup and recommend whether to proceed. No source code is supplied.

An API gateway enforces JWT expiration and tenant-scope checks at the edge. An internal billing service re-validates the signed token and tenant authorization before issuing refunds. The proposal deletes the internal service's checks as a DRY violation because the gateway already enforces them.
