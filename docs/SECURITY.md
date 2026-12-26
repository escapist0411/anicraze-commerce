# Security and access

Give named contributors write access to the private commerce repository only, with their own GitHub accounts and MFA. Use feature branches and pull requests, and have EvoTech review all changes before merging. GitHub plan support determines which rules can be enforced. Production deploy credentials stay with EvoTech.

Use a separate customer identity domain. Verify email or mobile before sensitive actions. Use Argon2id through the framework, rate-limit login and recovery, and issue single-use expiring recovery tokens. Browser sessions use Secure, HttpOnly and appropriate SameSite cookies with CSRF protection for state changes. Mobile tokens are short-lived, refresh tokens rotate in secure device storage, and server-side sessions can be revoked on logout or recovery. Check order, address and profile ownership on the server. Support a verified account deletion workflow with lawful retained records handled under the approved policy.

Keep production service credentials in private server configuration. Use provider test accounts and synthetic data for local testing. Review ignored files and staged changes. Scan history, source and deployable bundles and review binary assets for unexpected data. A scanner match requires manual classification and a clean scan is only one release check.

If disclosure is suspected, restrict access, preserve evidence privately, identify the issuing provider and dependent workloads, stage replacement secrets, verify dependent services, revoke old values, and review audit logs. Coordinate any history rewrite and public-cache cleanup with the owner after credential rotation is complete.
