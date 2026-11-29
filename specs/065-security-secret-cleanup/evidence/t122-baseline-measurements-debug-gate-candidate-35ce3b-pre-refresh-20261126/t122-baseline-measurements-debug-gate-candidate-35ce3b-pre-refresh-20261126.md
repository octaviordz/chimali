# T122 `BaselineMeasurements` debug-only gate — pre-refresh evidence

## Scope and identity

- Source base: candidate `35ce3b6b156bb33be842a360be3e918d6972eda3` / tree `7da64e73fc857541414ff440e78f779ca88a2790`.
- This report records a dirty-worktree remediation check before a refreshed candidate was frozen; it is not evidence for a later commit.
- `BaselineMeasurements.kt` source SHA-256: `52E6F2DD684A56DBB1742C069CC53AC06CD11D1B0F5CBE7EF9BD49A33648EEEA`.
- `BaselineMeasurementsPrivacyTest.kt` source SHA-256: `408C965F22E542294C0E345792217E6C1F4D17E4D39193D7558FF65BDB6979E6`.

## Change

Both `Log.println` calls in `BaselineMeasurements` now require `com.chimali.core.common.isDebug`. The focused privacy test checks the fixed operation label when the runtime is debuggable and verifies no direct timing records in a non-debug runtime. It also checks the disconnect diagnostic under the same runtime condition.

## Verification

- Host: Windows; Gradle 9.6; JDK 21.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest' --no-daemon`.
- Environment: isolated `GRADLE_USER_HOME=C:\cov\gradle-home-sec065-r2`, `TEMP/TMP=C:\cov\temp-sec065`, `JAVA_TOOL_OPTIONS=-Djava.io.tmpdir=C:\cov\temp-sec065`.
- Result: 2 tests, 0 failures, 0 errors, 0 skipped; `BUILD SUCCESSFUL`.
- JUnit XML: `TEST-BaselineMeasurementsPrivacyTest.xml`, 798 bytes; SHA-256 `52BB7C654B5700C0F3D8F810C33A560235115729A935C3FBA365D8D473C31443`.

## Limits

This verifies the host test's runtime-conditional output contract only. It is not a diagnosticRelease or production-signed runtime observation, an R8 destination check, or independent review of the changed row. The row 8 direct-sink remediation must be included in a refreshed candidate and the changed disposition independently reassessed before T122 can close. Other open T122 gates remain unchanged.

