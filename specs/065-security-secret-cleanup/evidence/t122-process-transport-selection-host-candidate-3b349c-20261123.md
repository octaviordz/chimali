# ProcessTransportSelection diagnostics — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt`, SHA-256 `aa75d75f3463e4b795e2162b7a4df305f0174d0fcb58deec6c99a837b3a574e5`.
- Exercised candidate test source: `t122-probe-sources-candidate-3b349c-20261123/ProcessTransportSelectionTest.kt`, SHA-256 `e96d7586777fdc273405952e741e4d23de41917c12ed4e8120b8d8a99626b069`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.transport.ProcessTransportSelectionTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 18/18 passed. The preference-read failure and snapshot-timeout test captures both outcomes and excludes a synthetic preference marker and throwable. The activation failure test captures startup and cleanup failures, asserts both synthetic exception messages are absent from all records, and confirms no throwable is attached while the caller still receives the original failure cause.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionTest.xml`, SHA-256 `c3d5e18a1319179083acfb0eb2a73041702aeb6329ad4b77d260a242e6ebacfd`.
- Scope: host-only output evidence for preference-read, snapshot timeout, activation and cleanup failures. Other state transitions and configured Android destinations/physical transport behavior remain Unverified.
