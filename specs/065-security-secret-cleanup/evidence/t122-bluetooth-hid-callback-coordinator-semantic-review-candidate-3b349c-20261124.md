# Bluetooth HID callback coordinator semantic log review — candidate 3b

## Scope and method

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, candidate source SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
- Reviewed all 43 active Logger code lines listed by the candidate diagnostic source census against the exact candidate source. This is an implementer-side source review, not independent acceptance and not runtime evidence.

## Result

The messages are fixed operation/state labels except for these bounded values: the `registered` Boolean, whether `pluggedDevice` is present, the Boolean result of a stale-device disconnect, and `data.size` for SET_REPORT/interrupt payloads. The log calls do not interpolate Bluetooth addresses, device names, report bytes, RP IDs, exception objects, or exception messages. The disclosure assessment is source-level only; it does not establish whether Boolean/state/timing metadata is acceptable under every product policy.

Retained runtime evidence currently exercises the diagnostic snapshot and SET_REPORT callback paths through the configured writer on API 29 and API 35, with synthetic host/payload markers absent. It does not exercise every callback, real Bluetooth profile behavior, release routing, or writer rotation/fallback for this source. Therefore the per-source disposition remains Limited and overall T122 remains open.

## Cross references

- `evidence/t122-bluetooth-hid-callback-coordinator-configured-api29-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-set-report-configured-api29-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-set-report-configured-api35-candidate-3b349c-20261123.md`
- `evidence/diagnostic-source-census-candidate-3b349c-20261123.md`
