# T122 candidate-e703 changed test-source and capture audit

## Result

Compared the reviewed e4 test-source blobs with candidate e703 and the exact candidate-e703 Feature 058 capture (`360623b6-ee54-4bfc-9f16-30d54583fb6e`). Two T122-relevant test sources changed since e4 and both have passing e703 suite reports in that full capture:

| T122 matrix row(s) | Candidate-e703 test source | e4 → e703 test-source blob | Candidate-e703 result |
| --- | --- | --- | --- |
| 10, 12 | `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt` | `e2358836…` → `8f1c8455…` | `com.chimali.security.ConfiguredFidoDiagnosticPrivacyTest`: 2/2 passing; report SHA-256 `5a86d130c3adf195ff5f69e0e98624489a8196a0129a6d46b9ce0a562b2055ad` |
| 13 | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt` | `7c823218…` → `fa6a349e…` | `com.chimali.fido2.service.Fido2AuthNotificationPrivacyDeviceTest`: 2/2 passing; report SHA-256 `18b7bd3c56ba743983d477142ced6f85f9d3e230d949ca1558636b5fa30c94ff` |

The source itself shows the configured-writer suite submits synthetic marker values through the configured logger and checks the target process's private-file/Logcat behavior. The full-capture report is from the `shrunkDebug` instrumentation workload; its 2/2 result alone does not establish the release branch or production signing. The notification suite creates synthetic notification content and checks the redacted public version and cleanup; its API 35 AOSP-emulator result does not establish physical/OEM lock-screen retention behavior.

The direct `BaselineMeasurements` Logcat test has two source-set variants. The `diagnosticDebug` source is unchanged from e4 (Git blob `b835984b1646ec5e551c99c90ac620ee03240c86`); the `diagnosticRelease` source changed from that blob to `c2f71e5ee44142d7c8d3cb5e23df667b0d4a2811`. Both exact e703 variants were separately instrumented on API 35 and passed 1/1. APK/source hashes and logs are in `candidate-e703-t122-direct-logcat-api35-20261128/`.

## Files and verification

- `t122-e703-changed-test-source-capture-map.csv` records e4/e703 source blobs, e703 source SHA-256, relevant matrix rows, suite/run, outcome counts, report path and report digest for both full-capture suites and the two direct-Logcat variants.
- `t122-e703-changed-test-source-capture-verification.txt` records the verifier result.
- `verify-t122-e703-changed-test-source-capture.ps1` checks both clean candidate identities, the exact Git blobs/source hashes, full-capture XML report hashes/results, and direct-Logcat instrumentation source/report pins.

This is candidate/source/test identity and execution evidence only. It does not decide whether the assertions cover every T122 emitter/destination/failure outcome. The independent reviewer accepted carry-forward to e703 with limitations; see `t122-source-equivalence-and-candidate70-logcat-review-candidate-e70363d9-20261128.md`. Live HID, physical/API 29 behavior, production signing/runtime, and remaining destination coverage remain open. No tests were run to create this cross-reference; it reuses retained candidate-e703 capture artifacts.
