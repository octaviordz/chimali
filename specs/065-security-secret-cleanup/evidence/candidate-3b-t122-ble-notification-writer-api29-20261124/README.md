# Candidate 3b BleNotificationWriter configured-output probe — Mi A2/API 29

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt`, candidate SHA-256 `2F3B4C21CFA5C8675E12A700C128C0DA99D3F4FE0EF2C5641695148FF79F5996`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Target: `com.chimali.diagnosticdebug`; isolated, debuggable `diagnosticDebug` package. Instrumentation: `com.chimali.diagnosticdebug.test`.
- Result: instrumentation passed 1/1. All eight `BleNotificationWriter` messages were observed in target-process Logcat. The warning/error messages reached the configured app-private writer; the two DEBUG messages were absent there as expected for its severity threshold.
- Synthetic-only exercise: fake sender, packet and callback/exception markers. No Bluetooth adapter, host, or GATT peripheral was used. Raw, Base64, uppercase-hex, callback, and exception markers were absent from Logcat and private output.
- Limits: debug/test routing only; this does not establish release R8/signing/reachability, real GATT delivery, rotation/fallback, or other OEM behavior. Earlier API 29/API 35 probes remain in the consolidated T122 report. T122 remains open.

## Retained files

- `probe-source-instrumentation.kt` — exact temporary instrumentation source; removed from the app test tree after the run.
- `instrumentation-output.txt` and `gradle-build.txt` — test and build results.
- `configured-output-logcat.txt` and `configured-output-private-log.txt` — sanitized configured-destination excerpts.
- `device-build-facts.txt`, `sha256-build-artifacts.txt`, and `artifact-hashes.txt` — cohort and digest records.
