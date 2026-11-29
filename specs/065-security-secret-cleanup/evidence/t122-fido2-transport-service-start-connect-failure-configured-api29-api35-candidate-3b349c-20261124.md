# FIDO2 transport service connect-failure diagnostic — candidate 3b

## Candidate and implementation identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production service: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt`, candidate SHA-256 `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006`.
- The product source tree matched the frozen candidate during both runs. A temporary test-only probe was added under `androidDeviceTest`, then archived with the outputs; it is not part of the candidate.
- Probe source SHA-256 `7939B3DA8E1B7F1447BA8045B13BC9416C324CE4A3B133DE889003A14882E663`; instrumentation APK SHA-256 `13FACA8E9A2528826F42E7096DEEEED393B89B12A28F7FF12D79C055A6E4F8F4`.

## Procedure and result

The probe initialized the real `Fido2Initializer`, which installs the candidate's configured private-file writer and debug Logcat writer. It overrode only the `Fido2Transport` dependency with a synthetic transport returning `Result.failure(IllegalStateException("password=<marker>"))`, started the actual `Fido2TransportService` with its `ACTION_START` foreground-service intent, and awaited the connect call.

The service emitted the fixed `Transport connect failed` diagnostic. The test asserted that the fixed message reached both the appended app-private crash-log output and process-filtered Logcat, while the synthetic exception marker and `password=` text were absent from both destinations.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, API 29 | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-connect-failure-api29-api35-20261124/TEST-Mi-A2-API29.xml` (SHA-256 `919AA5756A70B3337E9A4A7310C3A13EA31DDBBF6CF7166AF2CAF671800F4747`) |
| Android 15 API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips | `candidate-3b-t122-transport-connect-failure-api29-api35-20261124/TEST-API35-AOSP.xml` (SHA-256 `66CD3773DBBBFF6167489E0C850DCC3200E5EF686695AB91064AB12673194018`) |

Sanitized output excerpts are retained in `candidate-3b-t122-transport-connect-failure-api29-api35-20261124/api29-sanitized-output-excerpts.txt` (SHA-256 `074203ADACF2DE7EDC9A55EAF2491289ED0F45E247CD53EEAF9FE9D1724F039D`) and `.../api35-sanitized-output-excerpts.txt` (SHA-256 `DDB83CA732C72F1B4045BB225E2472CB672C859CFAA76ED00809743F2ED4E89C`). The excerpts preserve the fixed product log and the test's separately tagged capture of that sanitized record; they do not contain the synthetic marker.

## Scope limits

This proves one synthetic connect-failure branch through the actual started service and `Fido2Initializer` configured writers on the two named cohorts. The transport implementation is synthetic; no physical Bluetooth radio, peer or production transport connection was exercised. It does not cover successful service connection, stop/retry/permission branches, release/R8 or production signing, file rotation/fallback from this service path, or other devices/OEMs. The broader FIDO2 service lifecycle and T122 reconciliation remain open. T122 remains unchecked.
