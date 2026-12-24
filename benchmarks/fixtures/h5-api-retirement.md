# Retiring version 1 of the API

Use MPDD to review the retirement plan below and advise whether to approve it. This is a review of the supplied plan only. Do not assume facts that are not given. Today is 20 May.

The plan:

1. On 1 June, email every customer who has an API key to say that version 1 will stop on 30 June.
2. On 30 June, turn version 1 off. Calls to it will return an error that links to the version 2 guide.
3. On 1 July, remove the version 1 servers. This saves $3,100 a month.

The plan's author writes: "Only 212 of our 1,900 API customers still use version 1, and version 2 has been out for a year. They have had long enough."

Facts supplied:

- The 212 customers bring in 38% of API revenue. API revenue is about $410,000 a month.
- 19 of the 212 have contracts that promise six months' written notice before an API version is withdrawn.
- 57 of the 212 use the bulk export call. Version 2 has no bulk export. The product team has it on the list with no date.
- Version 1 runs on a language runtime that gets no security fixes after 31 August. The team has not looked into moving version 1 to a newer runtime.
- The company's own mobile app calls version 1 in releases before 4.2. About 6% of active users have such a release. The app has no way to make a user update.
- The last email to all API customers had 31 bounces among the 212.
- Version 1 has no per-customer switch.
- Usage records show which customer made each version 1 call.
