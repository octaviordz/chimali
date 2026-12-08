# T168 diagnosticRelease direct Logcat privacy test (9972d843)

## Candidate-bound build

- Candidate commit/tree: `9972d843a02d1f924519e8c8f5875feb67ea22d6` / `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.
- Run ID: `7f2d0c03-63be-422d-8992-9d4b3f8b7cea`.
- Built from a clean detached worktree at the exact candidate using `:app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease --no-daemon`; build passed (`gradle-build.txt`).
- Test source: `app/src/androidTestDiagnosticRelease/kotlin/com/chimali/security/DirectFidoPerformanceLogcatPrivacyTest.kt`, SHA-256 `56a11542acb7513b96f22c8baa65877c135d8fb50b382b3417c3d7d153917d0e`.
- Runtime sink: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt`, SHA-256 `9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840`.
- Variant config and diagnostic sink rules: `app/build.gradle.kts` SHA-256 `6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8`; `app/proguard-rules-diagnostic-probe.pro` SHA-256 `a9c65913a980f263ceb835da89563402c0ddba85675bcbdc5a2c660d171d2721`.
- Target/test APK SHA-256: `8138d5fcd80588f49944112a8296fd9bd9854d0d54fec471c07fe5b2ee4c9bb6` / `eb6226cf93a02c39b0056fcdfed1ae62ca437d82adb18c37e2ff7fb203361798`.

## Device result

- Physical Xiaomi Mi A2 / Android 10 / API 29; full fingerprint in `run.json`.
- Test: `DirectFidoPerformanceLogcatPrivacyTest#diagnosticReleaseSuppressesDirectPerformanceLogcat`.
- Result: `OK (1 test)`.
- It verifies the target is non-debuggable and `isDebug` is false, then scans process Logcat between generated markers. The `MakeCredential` direct sink emits no operation/timing fields or raw/Base64/hex forms of a synthetic packet. The `GetAssertion` disconnect path emits no incomplete-disconnect record or packet forms. The test disconnects the measurement and zeroes the packet in `finally`.
- Both isolated packages (`com.chimali.diagnosticrelease` and `.test`) were installed and uninstalled successfully. The unrelated `com.chimali.diagnosticrelease.t122probe` package was left untouched.

## Scope limits

This supports only the direct Android Log sink assertion in this one diagnosticRelease test on one physical API 29 device. `diagnosticRelease` is devRelease-signed and uses diagnostic-only R8 rules; the evidence does not establish ordinary release/production R8 behavior, other sinks or operations, hosted integration, real credentials, or general Logcat privacy. Independent review is required; the reviewer CSV remains unchanged and this row remains Unresolved.

Run `python -B verify.py` to validate candidate/tree, source blobs, run transcripts, package cleanup, checksums and the unchanged review disposition.
