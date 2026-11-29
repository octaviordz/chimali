# FIDO2 transport service stop-disconnect failure diagnostic — candidate 3b

## Candidate and implementation identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- Temporary device-test source SHA-256 `F093364FD8FF33885A72823213344CA2639DF3BC2E6744AF61083B7F780F49F4`; archived below and removed after execution. No product source changed.
- Instrumentation APK SHA-256 `BDA54705315A6F2F4FC145A9B4108710221703E95F80518EC785548A1A32B2D0`.

## Procedure and result

The probe initialized the real `Fido2Initializer` and its configured writers, then started the actual service with a synthetic `Fido2Transport` whose connect call succeeded. After the service entered its active state, the probe sent the actual `ACTION_STOP` intent; the synthetic transport's disconnect returned a failure containing a unique marker.

The service emitted the fixed `Transport disconnect failed` warning. The test verified that it reached the newly appended app-private log and process-filtered Logcat, and that the marker and `password=` text were absent from both destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2/API 29 | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-stop-failure-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `0A648E527D02189B160D8CB7242682C9291F632779429147FE72AB8C39C8D839`) |
| Android 15/API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-stop-failure-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `D0B8E46F149C8B7596BDCF4044F2A78F2AD79781FF0C21F54FB44C34E733F0C5`) |

Sanitized private-writer and product-Logcat excerpts are retained in `candidate-3b-t122-transport-stop-failure-api29-api35-20261124/api29-sanitized-output-excerpts.txt` (SHA-256 `9C073337603D22C23B83AA9DAA8D118919BA178457DA3CA89D0A83E1EE88FE73`) and `.../api35-sanitized-output-excerpts.txt` (SHA-256 `52BA15D4B8BB559A3412CE0792707CBED352D2E26FFB1C881B618A62202F9EB4`). The excerpts contain only the fixed disconnect-failure record and test capture; marker checks passed on-device.

## Scope limits

This verifies one successful synthetic connect followed by an `ACTION_STOP` disconnect failure through the actual service and configured writers on the two named cohorts. It does not establish real transport/Bluetooth behavior, successful disconnect, permission or sticky-restart behavior, API/OEM variation, release/R8 or production signing, or service-path rotation/fallback. T122 remains open and unchecked.
