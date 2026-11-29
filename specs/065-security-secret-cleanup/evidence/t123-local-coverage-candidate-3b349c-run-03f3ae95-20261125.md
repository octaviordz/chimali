## Candidate 3b local coverage attempt — T123 — 2026-11-25

- **Candidate:** `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Coverage harness:** separate clean harness commit `df6b7fe052b50d8807bc88d47b64d3fbf12eb4bb`, which corrects source census handling for variant Android test source sets. Product source and candidate revision remain unchanged.
- **Device profile:** API 35, x86_64 Android ATD AOSP emulator. The physical Mi A2/API 29 was rejected at preflight because policy minimum is API 35; no API 29 coverage tests ran. ASUS hardware is not required by this coverage policy.
- **Exact procedure:** `pwsh -NoProfile -File tools/coverage/capture.ps1 -RepositoryRoot <clean 3b349c worktree> -SourceRevision 3b349c903db7fa495133d29e71d9ebc802980ef0 -Purpose Candidate -TargetRevision 99b2dd619625be9ac84f52e2fc976e83ea6dc6d8 -HarnessRoot <clean df6b7fe0 harness worktree> -DeviceSerial emulator-5554 -OutputRoot D:\octav\coverage-evidence\sec065-T123-20261125`. The capture invokes `hdkHostCoverage` and `hdkCoverageAnalyze` with the pinned harness and policy-derived FIDO test exclusions.
- **Device results:** FIDO2 Android device suite: 87 cases, 63 passed, 24 failed, zero errors/skips. Twenty Compose cases failed because the Activity had already set content; two UI assertions failed; one synthetic credential-ID fixture failed Base64URL validation; one notification cleanup assertion failed. The exact JUnit XML and sanitized failure summary are retained in the evidence bundle.
- **Collection result:** **Incomplete**. Android/Gradle could not pull a FIDO2 latency JSON because the host output path was not a directory; the Gradle task failed. No canonical aggregate report, valid production inventory, retained execution data or complete JUnit collection was produced. The generated zero counters are not a valid measurement. `tools/coverage/verify.ps1` emitted a FAIL/Incomplete decision because required reports and JUnit/execution artifacts were missing.
- **Device cleanup:** Cleared only the isolated `com.chimali.shrunk` test-app data after the failed run. No active notification entry remained for `com.chimali.fido2.test` or `com.chimali.shrunk`; production package `com.chimali` remained installed.
- **Hosted integration:** Not run. The authorized hosted-runner waiver remains in force; no runner was activated.
- **Limit:** T123 remains unchecked. The local gate did not pass or produce a complete coverage result. Any repair to the test suite or harness behavior must be followed by a fresh candidate-bound run; this attempt is preserved only as failure evidence.

Supporting artifacts are in `evidence/candidate-3b-t123-coverage-run-03f3ae95-20261125/`.


