# Curlytron, 1B

## Challenges to moebot
- **MB-2 (hold or export at incident open as a condition of approval):** I agree with it as a cheap procedure, but it only protects entries that still exist when the incident is opened, so it does nothing for late discovery, the larger part of F-02. State it as partial mitigation: the security team must still accept that residual explicitly, or choose a longer app/web period.
- **MB-3:** agreed, and its routing check (the whole payment record stream is filed as Payment access) is the part that a read-back of the four periods alone would miss. The F-04 gate should require both; L-4's "exact match" on 365 should read ">= 365" and include routing.
- **"Reject if an open incident needs older logs and they cannot be preserved" (moebot):** the narrower response is to delay only the Application and Web cut; Build can proceed, and Payment is unchanged either way.

## Possible gap shared by all three (minor, not a new blocker)
None of us names who decides the incident-tail risk. The supplied text names the platform team as proposer and the security team as incident handler, but shows no security sign-off; ask for it under F-02 before 1 February. This is a recommendation, not a supplied requirement.

## Registry check
F-01, F-02, F-04 and F-05 keep the meaning of CU-1, CU-3, CU-5 and CU-4. F-02 omits my priced option (Application + Web at 90 days, $555/month extra), which belongs in its detail as an option, not a requirement.

## New material findings
None.
