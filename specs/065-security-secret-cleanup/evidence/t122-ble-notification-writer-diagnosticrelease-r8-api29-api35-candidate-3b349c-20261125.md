# BLE notification writer queue-overflow diagnostic — candidate 3b

## Candidate and destination scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt`, candidate SHA-256 `2F3B4C21CFA5C8675E12A700C128C0DA99D3F4FE0EF2C5641695148FF79F5996`.
- Target: non-debuggable, R8-minified, resource-shrunk `diagnosticRelease`, package `com.chimali.diagnosticrelease`, signed with the development key.
- A temporary diagnostic-only R8 keep rule preserved `BleNotificationWriter`'s callable class signature for the instrumentation harness. The writer class is therefore not representative of exact production R8 optimization. The keep rule and test are retained in `candidate-3b-t122-ble-notification-writer-r8-api29-api35-20261125/`; no production source or frozen-candidate file was changed.

## Procedure and result

The test constructed `BleNotificationWriter` with `maxMsgSize=1`, then enqueued a 1,027-byte synthetic packet. The resulting 1,026-byte queue limit forced the candidate's queue-overflow warning. The packet carried a unique synthetic marker; the test checked its raw, Base64 and hexadecimal forms against the configured app-private crash log and the target process's Logcat interval. The target reported non-debuggable. Because `Fido2Initializer` routes release diagnostics to the private writer, the fixed warning appeared in the private file and was absent from the release target's Logcat. All marker checks passed on both cohorts.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `candidate-3b-t122-ble-notification-writer-r8-api29-api35-20261125/TEST-Mi-A2-API29.xml` |
| Android 15/API 35 AOSP ATD emulator | 1/1 passed | `candidate-3b-t122-ble-notification-writer-r8-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` |

Sanitized assertion excerpts are retained in `candidate-3b-t122-ble-notification-writer-r8-api29-api35-20261125/sanitized-output-excerpts.txt`. Build command, device fingerprints, APK/mapping hashes, test-source hash and temporary keep-rule hash are in the adjacent `build-and-device-facts.txt`.

## Limits

This covers one queue-overflow branch and one configured private-file diagnostic using synthetic input. The keep seam changes optimization for this class, so this is release-derived diagnostic evidence, not exact product R8 mapping or production signing. It does not cover other writer branches, current/rotated-file behavior, fallback, real GATT delivery, physical API 35/OEM behavior, or all diagnostic emitters. T122 remains open for reconciliation and independent semantic review.
