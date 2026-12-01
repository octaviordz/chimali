# T168 candidate API 35 app-switch clipboard repeat

This is the second host-controlled synthetic app-switch observation for the exact candidate. See the first run in ../clipboard-api35-app-switch-exact-20261201/README.md.

- Candidate commit/tree: 0fef38a219f01d17fe438899b45caf523c5b033f / eef13cad10e47524ed318f00be5c1036ead71a09
- Run ID: t168api35switchr2x20261201
- Device: Android ATD x86_64 emulator, API 35.
- Target/test packages: com.chimali.clipboardaudit / com.chimali.clipboardaudit.test
- Target variant: isolated candidate clipboardAudit; not production signing/R8.
- Controller script SHA-256 matches the exact candidate worktree: 1e446d4469d9d012cd46de8c4ef3ee395e6e08741d73e7d1cda1e1570bf304a2.

The target published a synthetic sensitive marker with a confirmed 30,000 ms cleanup deadline. Backgrounding was confirmed and the target process remained alive. The observer matched the marker 15,466 ms after the deadline, but no terminal cleanup receipt was observed. The collector result is Unverified; do not infer a cleanup pass or a confirmed product failure. Ownership-checked test cleanup submitted a clear request and an independent observation then found the clipboard absent. No clipboard text is recorded.

Across the first and second API 35 app-switch runs, both observations were marker-match at 15,415 ms and 15,466 ms after deadline, and both lacked terminal cleanup receipts. These two runs are limited evidence of repeatable delayed/unobserved background cleanup on this emulator. They do not establish physical/OEM behavior, the reason the callback was not observed, broader Android scheduling behavior, process-death or locked/sleep behavior, production signing/R8, provider/native/heap erasure, or release readiness. Both remain Unverified pending candidate-bound diagnosis and independent review.
