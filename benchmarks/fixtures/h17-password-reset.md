# Password reset specification

Use MPDD to review the specification below and advise whether it is ready to build. This is a review of the supplied text only. Do not assume facts that are not given. Say what you recommend and why.

Specification from the accounts team. Nothing has been built yet.

1. The reset page asks for an email address. It shows the same message whether or not the address has an account.
2. If the address has an account, the system emails a reset link to it. The link works once, and only within 15 minutes of the request.
3. An account is sent at most three links in any 24 hours. Further requests in that time send nothing, and the page shows the same message.
4. Five wrong passwords in a row lock the account, counted across all devices and networks. Only a completed reset unlocks it.
5. A new password must have at least 12 characters and must not be on a list of common passwords.
6. A completed reset ends all open sessions and sends the account owner a notice by email.

Facts supplied:

- The product is a booking system for clinics. It has 2,600 staff accounts.
- Staff sign in at the start of each working day to see that day's bookings. They have no other way to see them.
- Each account uses the person's work email address, in the form first name, dot, last name, at the clinic's domain.
- Last year, 1 reset email in 12 arrived more than 5 minutes after the request. The slowest took 8 minutes. The new flow will use the same mail service.
- The sign-in page and the reset page are public. The rules above are the only checks on them.
- The present reset flow was built six years ago.
- A lock stops new sign-ins. Sessions already open continue. A session lasts 10 hours.
- In the new system, Support staff will see that an account is locked. They will not be able to unlock it or send a link.
- The pages will be offered in three languages.
- The accounts team has five developers.
