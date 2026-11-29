# T122 BleNotificationWriter source-to-evidence review

## Candidate and source identity

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Reviewed source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt`.
- Candidate source SHA-256: `2f3b4c21cfa5c8675e12a700c128c0da99d3f4fe0ef2c5641695148ff79f5996`.
- The census lists eight active Logger calls, at lines 78, 91, 97, 148, 266, 297, 326 and 347. All eight were inspected in source context.

## Value review

| Line | Diagnostic | Values emitted | Source assessment |
|---:|---|---|---|
| 78 | Keepalive suppressed during response delivery | Fixed literal | No request or packet data. |
| 91 | Coalesced keepalive in queue | Fixed literal | No request or packet data. |
| 97 | Queue capacity exceeded | `totalQueuedBytes`, `packet.size`, and `maxCapacityBytes` | Numeric queue sizes only; no packet contents or identifiers. `maxCapacityBytes` is derived from the configured message size and fixed overhead. |
| 148 | GATT notification send failed | Fixed literal | No device, packet or exception details. |
| 266 | Notification timed out | `NOTIFICATION_TIMEOUT_MILLIS` | Fixed implementation timeout (5,000 ms), not measured user activity. |
| 297 | Failed to initiate GATT notification | Fixed literal | No device, packet or exception details. |
| 326 | GATT notification initiation failed | Fixed literal | The caught exception is not interpolated. |
| 347 | Delivery callback failed | Fixed literal | `runCatching` does not interpolate or rethrow exception details in this diagnostic. |

No active message interpolates payload bytes, host addresses/names, credential/RP/account identifiers, or exception text. The queue-overflow message exposes packet and queue lengths, which are bounded transport metadata rather than packet content.

## Evidence alignment

- `t122-ble-notification-writer-failure-configured-api29-api35-candidate-3b349c-20261123.md` covers synthetic `SecurityException` during initiation and a failed notification acknowledgment; their fixed messages and stall callbacks were observed in configured private output on API 29/API 35.
- `t122-ble-gatt-notification-initiation-failure-api29-api35-candidate-3b349c-20261124.md` covers a sender returning `false`; the fixed writer initiation error and transport stall warning appeared in configured private output and process Logcat on both cohorts, and raw/hex markers were absent.
- `t122-ble-gatt-notification-stall-configured-api29-api35-candidate-3b349c-20261124.md` covers the missing completion callback timeout and fixed transport stall warning. Its evidence does not claim the writer's timeout-level error was retained in every destination.

The added `t122-ble-notification-writer-queue-timeout-callback-api29-api35-candidate-3b349c-20261124.md` probe supplies configured debug/test observations for keepalive suppression/coalescing, queue overflow, delivery-callback exception, and the missing-completion timeout on physical API 29 and API 35 AOSP. Together with earlier synthetic initiation/acknowledgment probes, all eight Logger call sites have runtime observations through configured debug/test destinations; DEBUG messages are Logcat-only while the warning/error messages also reach the private file. Tests assert the synthetic payload/exception marker is absent. Synthetic sender boundaries remain; no real GATT delivery or production release/R8/signing, rotation/fallback, OEM, or native logging claim is made. T122 remains open.
