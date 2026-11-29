# T122 BaselineMeasurements debug Logcat branch — candidate 69f73b2

Date: 2026-11-27  
Candidate commit/tree: `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / `6a28c41d99581b7d54fb8af2eae30d193f449793`.

## Run identity

- Candidate T122 matrix row 8: `U-FIDO-PERF-DIRECT-LOG-OWNER-001` (`SEC065-CORE-021`), source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`.
- Target variant: `diagnosticDebug`, application ID `com.chimali.diagnosticdebug`; instrumentation package `com.chimali.diagnosticdebug.test`.
- Device: API 35 x86_64 AOSP emulator `emulator-5554`.
- Target APK SHA-256: `0360eebc2bb139613fe8a24c7f1882140032571652246bc60c2a214aa0e6be75`; instrumentation APK SHA-256: `97b9f29fe44c024c6f30afad2ae6ad3b579730047e7320a93c4f33392aaccefb`.
- Candidate `BaselineMeasurements.kt` SHA-256: `9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840`.
- Candidate test source `app/src/androidTestDiagnosticDebug/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt` SHA-256: `908ed1cf86fef7bc1d25be268d7d55c124626cf60ef0f49112dfb030aa17b31f`.
- Build command used JDK 21 and Gradle wrapper 9.6.0 with `-PchimaliTestBuildType=diagnosticDebug`; `:app:assembleDiagnosticDebug` and `:app:assembleDiagnosticDebugAndroidTest` succeeded.
- Test `directPerformanceLogcatSinkEmitsOnlyFixedOperationAndTimingFields`: **1/1 passed**, process exit code 0.
- Raw instrumentation output: `evidence/candidate-69f73b2-t122-direct-performance-api35-20261127/direct-fido-performance-logcat-run-b.txt`, SHA-256 `62e6b562b15323a536c5c947a2018858f6d6d00465dc88b821c8f591783690b1`; verified by adjacent `SHA256SUMS.txt`.

## Assertions and limits

The instrumentation exercised the `isDebug == true` path by starting and completing a synthetic `MakeCredential` measurement, attaching a synthetic packet response, and confirming the fixed operation label reached PID-scoped Logcat. It asserted the raw synthetic packet, Base64 representation and hex representation were absent. The disconnect path emitted the fixed `incomplete=true reason=disconnect` record and likewise omitted all three marker forms. A `finally` block disconnects measurement state and zeros the packet byte array.

This is candidate-69 debug-variant emulator evidence for the true/debug branch. It uses test signing and an isolated debug package, and reads only 500 PID-scoped Logcat entries. It does not establish release behavior, production signing/destination, API 29 hardware, live HID, or other emitters. The direct test class also exists under the diagnosticRelease source set, but that variant was not run with this debug-asserting test. Reviewer disposition remains pending.

Both test-specific packages were uninstalled after the run. No real credential or secret material was used.
