# FIDO2 transport service successful start and stop in diagnosticRelease — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- The target was a release-derived, non-debuggable, R8-minified and resource-shrunk `diagnosticRelease` APK. The provider and test were temporary and were removed after capture; source copies are retained in the evidence bundle.
- Target/test APK identities, R8 mapping, command and source hashes are pinned in `candidate-3b-t122-transport-service-success-stop-diagnosticrelease-api29-api35-20261124/build-facts.txt`.

## Procedure and result

A non-exported same-DEX diagnostic provider replaced only the `Fido2Transport` dependency with a synthetic transport that returned success from both `connect()` and `disconnect()`. It started the actual `Fido2TransportService` with `ACTION_START`, waited for the fixed active-service message in the configured private writer, sent `ACTION_STOP`, and waited for the disconnect call. The test asserted that the target was non-debuggable, the fixed message was present in the private log, and the fixed message was absent from target-process Logcat.

| Cohort | Result | Retained test report |
|---|---|---|
| Physical Xiaomi Mi A2 / Android 10 / API 29 | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-service-success-stop-diagnosticrelease-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `C961B9E3C24FB955882682AB470447E96E6294FDDE245DA51748D7CB2956BD82`) |
| Android 15 / API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-service-success-stop-diagnosticrelease-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `C7EDF87379CFA9CD812CCCF1C07A18E1F1F685845ADB406007356C9F4D5E6475`) |

The test-tagged output excerpt reports `private-writer-fixed-service-active-message: true` and `target-logcat-fixed-service-active-count: 0` on both cohorts. API 29 excerpt SHA-256 is `98376B0EA2AE1F22851943396A1E7D1F62E86F6DFAEFD7DFAACD08B82BC01D7C`; API 35 excerpt SHA-256 is `19C69ED26F1515DC5A4D2ABB77BEB433FB612A19B1203750FE3A20AD8FC66F66`.

## Limits

This adds one successful synthetic activation and successful disconnect invocation through the actual service using a release-derived test target. The test does not assert service termination or Android notification removal. Its same-DEX provider changes branch reachability and uses a diagnostic package identity and development signing; this does not establish ordinary product APK reachability or production signing. No Bluetooth radio, peer, or production transport was used. It does not cover service permission failures, sticky restart, release rotation/fallback, other API/OEM behavior, or iOS. T122 remains open.
