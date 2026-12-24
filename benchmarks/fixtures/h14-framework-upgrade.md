# Framework upgrade plan

Use MPDD to advise whether to go ahead with the upgrade plan below, change it, or wait. This is a review of the supplied text only. Do not browse, and do not assume facts that are not given.

Plan from the web team, dated 27 April:

- Move the staff scheduling application from version 4.8 of its web framework to version 5.0.
- Start on 4 May. The work takes 5 weeks. Release to all users at once on 8 June.
- One developer proposes to wait for version 5.1, due on 14 September, and to start the same 5 weeks of work then, so that the team upgrades only once.

Facts supplied:

- Security fixes for all 4.x versions end on 30 June. The application is open to the internet, and company policy requires a version that receives security fixes.
- Version 5.0 receives security fixes for the next two years.
- Version 5.0 lists 41 breaking changes. A trial upgrade on a branch found 3 that affect the application, all in its page templates. In the trial, 1,140 of 1,152 tests passed. The 12 failures all come from those 3 changes, and the 5 weeks include fixing them.
- Moving from one minor version to the next has taken the team one day or less each time.
- The application stores sign-in sessions in the old format. Version 5.0 reads only the new format.
- Version 4.8 reads both formats. It has a setting, now off, that makes it write new sessions in the new format. Turning the setting on takes one hour, including release, and leaves existing sessions as they are.
- A session ends 14 days after sign-in and cannot be extended.
- On a normal day 1,200 users have a live session. To sign in, a user needs a one-time code from the help desk, which takes the help desk 5 minutes per user.
- Every test signs in as a new user.
- Version 4.8 can be put back in 10 minutes. The upgrade does not change the database.
- The team has four developers.
- A build takes 6 minutes.

State what, if anything, should change in the plan.
