# FIDO2 transport service retry failure diagnostics — candidate 3b

## Candidate and implementation identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Temporary `androidDeviceTest` source SHA-256 `7478FF4C82F0FD5C40C0DD08828408107E76828D4478E203F4A7F18C7FE0D77C`; it is archived with this report and was removed after execution. No product source changed.
- Instrumentation APK SHA-256 `8AC0263CD22DEA3166AA1E97793A7A3B55F48B58670238AA74514D70E6DABA50`.

## Procedure and result

The probe initialized the real `Fido2Initializer` and its private-file/Logcat writers, then started the actual `Fido2TransportService` with a test-only `Fido2Transport`. The synthetic transport returned a failure containing a unique marker from both `connect()` and retry `disconnect()`.

The test exercised the initial `ACTION_START` connect failure followed by `ACTION_RETRY` cleanup failure and retry reconnect failure. It asserted that all three fixed messages appeared in the newly appended private log and process-filtered Logcat, and that neither the marker nor `password=` appeared in either destination.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2/API 29 | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-retry-failure-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `0D961286435813C59246D624C39B5F0FF6AE75A9F7316109FD0230C2A8895CA6`) |
| Android 15/API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-retry-failure-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `141E7C378260434D2CEB7FB8471FE374073441942E85105DAABD95DEE82066C7`) |

Sanitized private-writer and product-Logcat excerpts are retained in `candidate-3b-t122-transport-retry-failure-api29-api35-20261124/api29-sanitized-output-excerpts.txt` (SHA-256 `85422AF682E7ADCC797ABA1BCBA538E6D3238C4F47108F607413B1E79C483CA2`) and `.../api35-sanitized-output-excerpts.txt` (SHA-256 `63846F979C5AC91C6D317791B3F631F1C4EFD34D1F6836D95F12B4DE0DA59A62`). Both excerpts show the three fixed messages; marker checks passed on-device.

## Scope limits

This verifies only the synthetic initial-connect, retry-cleanup and retry-reconnect failures through the actual started service and configured writers on the two named cohorts. It does not verify real transport/Bluetooth behavior, success paths, stop/permission/service-restart behavior, API/OEM variation, diagnosticRelease/R8 or production signing, or service-path rotation/fallback. T122 remains open and unchecked.
