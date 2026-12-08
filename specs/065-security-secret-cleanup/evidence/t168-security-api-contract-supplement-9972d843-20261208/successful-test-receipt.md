# Successful focused API contract test receipt

- **Candidate APIs:** `9972d843a02d1f924519e8c8f5875feb67ea22d6` / `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.
- **Command:** `.\gradlew.bat :core:security:testAndroidHostTest --tests com.chimali.core.security.impl.SecurityApiOwnershipContractTest --no-daemon`.
- **Observed result:** `BUILD SUCCESSFUL in 19s`; `17 actionable tasks: 4 executed, 13 up-to-date`; exit code 0.
- **Retained result:** `TEST-SecurityApiOwnershipContractTest.xml`, timestamp `2026-12-08T19:53:39.013Z`, 3 tests, 0 skipped, 0 failures, 0 errors.
- **Source binding:** `source-bindings.json` hashes each API/implementation file from candidate 9972 and verifies the working checkout contents match those exact Git blobs.

The transcript above records the successful command result returned by the terminal. A separate forced rerun transcript is retained in `forced-rerun-lock-failure.txt`; it failed while compiling a dependency before reaching the test task and is not included in the passing test count.
