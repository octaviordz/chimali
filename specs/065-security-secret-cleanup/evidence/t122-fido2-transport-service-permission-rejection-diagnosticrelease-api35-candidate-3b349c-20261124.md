# FIDO2 transport service permission rejection in diagnosticRelease — candidate 3b

## Candidate and build identity

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Target: non-debuggable, R8-minified and resource-shrunk `diagnosticRelease`, isolated diagnostic package and development signing. The test-only provider made the service branch callable; this is not normal product package/signing evidence.
- Exact command, APK hashes, R8 mapping digest, device build identity, test source and reports are retained in `candidate-3b-t122-fido2-permission-diagnosticrelease-api35-20261124/`.

## Procedure and result

On the API 35 Android ATD emulator, the test recorded whether the diagnostic target had `BLUETOOTH_CONNECT`, revoked that permission, asserted it was denied, then invoked the actual service's `ACTION_START` path. A normal service start allowed the permission-rejection branch to stop without Android's foreground-service promotion deadline. The test restored the permission in `finally` if it had been granted before execution.

The test passed 1/1 on API 35. The fixed warning `Bluetooth permissions are unavailable; stopping transport service without a foreground restart` appeared once in the configured app-private writer and zero times in the target process Logcat. The synthetic marker and `password=` were absent from both observed destinations. The Mi A2/API 29 cohort was skipped because `BLUETOOTH_CONNECT` runtime permission does not apply before API 31.

The first development attempt used `startForegroundService`; Android raised `ForegroundServiceDidNotStartInTimeException` after the service returned without foreground promotion. That attempt was discarded. The retained passing run uses `startService` and its test report is the evidence cited here.

## Limits

This verifies one synthetic permission-rejection path on an API 35 AOSP emulator. It does not establish physical API 35 or OEM behavior, ordinary product APK reachability/signing, sticky restart, service termination or notification removal, real Bluetooth, writer rotation/fallback, or iOS. T122 remains open.
