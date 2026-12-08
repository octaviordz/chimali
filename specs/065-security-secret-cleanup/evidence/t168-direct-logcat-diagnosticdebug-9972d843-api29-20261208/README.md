# T168 diagnosticDebug direct Logcat privacy test (9972d843)

## Candidate and build

- Candidate commit/tree: `9972d843a02d1f924519e8c8f5875feb67ea22d6` / `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.
- Run ID: `9cb91e6c-4094-4e6a-a1ba-1c00b3f64292`.
- Built from a clean detached worktree with `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug --no-daemon`; `gradle-build.txt` records success.
- Test source: `app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt`, SHA-256 `908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f`.
- Sink source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`, SHA-256 `9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840`.
- Variant config: `app/build.gradle.kts`, SHA-256 `6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8`.
- APK SHA-256: target `9a3e8958afd733ade7e56f5b4fd7495a8b2b88f81364b21ecd41018bd29da5bf`; test `24a361a241983072157fe99fe8ffd6d80cdb00369536d2660358cc504f6338db`.

## Device result

- Physical Xiaomi Mi A2 / Android 10 / API 29; fingerprint is in `run.json`.
- Test: `DirectFidoPerformanceLogcatPrivacyTest#directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields`.
- Result: `OK (1 test)`.
- The debuggable diagnostic target emits the fixed `MakeCredential` operation label and fixed disconnect reason. It does not emit raw, Base64, or hex forms of the generated synthetic packet in the scanned Logcat segments. The test calls `disconnect()` and zeroes the packet in `finally`.
- Target/test packages `com.chimali.diagnosticdebug` and `com.chimali.diagnosticdebug.test` were uninstalled successfully after the test. The unrelated `.t122probe` package was not touched.

## Scope limits

This is one synthetic direct-sink test on one physical API 29 device in a debuggable diagnostic variant. It supports only the tested fixed fields and packet suppression behavior; it does not establish production/release R8, other sinks or paths, hosted integration, or real-credential privacy. Independent reassessment is required; the reviewer response remains unchanged.

Run `python -B verify.py` to validate candidate/source bindings, build/device output, cleanup and review status.
