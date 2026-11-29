# T122 lookup trace sink host probe — 2026-11-23

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt`, SHA-256 `3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4`.
- Temporary test harness, retained separately: `t122-probe-sources-candidate-3b349c-20261123/AndroidLookupTraceEventSinkT122ProbeTest.kt`, SHA-256 `6eb3c07d4eb00520d32444304dd2f20d4480b7a199db1c152a294b2165d05c74`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.util.performance.AndroidLookupTraceEventSinkT122ProbeTest'`.
- Environment: Windows; Gradle 9.6.0; JDK 25; JVM host. One temporary host-test source was added for the probe and removed after the run. No product source was changed; the frozen candidate worktree is clean at the commit above.
- Result: 1 test passed, 0 failures/errors/skips. The in-memory Kermit capture verified exact `ChimaliT062` mapping and terminal messages with a synthetic process-session UUID and numeric operation/lookup cookies. The messages contained only the asserted event, correlation and status fields, with no throwable.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.util.performance.AndroidLookupTraceEventSinkT122ProbeTest.xml`, SHA-256 `94cdc008b0468e68c8bd945b9cee2cef93d58db2f276e59de5e2b9389cac6d37`.
- Source context: production `BaselineMeasurements` creates the process session from a random UUID and assigns fixed operation cookies. The probe intentionally verifies that the process-scoped correlation value is emitted as designed; it is not credential, RP or wallet material.
- Disposition: Host-only, limited for the exercised mapping and terminal paths. The probe uses an in-memory writer and direct sink calls; Android Logcat routing, async trace behavior on-device, and other terminal/failure paths remain Unverified. T122 remains open.
