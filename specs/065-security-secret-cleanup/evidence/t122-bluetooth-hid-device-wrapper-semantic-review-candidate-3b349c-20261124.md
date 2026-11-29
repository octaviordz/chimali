# Bluetooth HID device wrapper semantic log review — candidate 3b

## Scope and method

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, candidate source SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Reviewed all 44 active Logger code lines in the frozen candidate and enumerated interpolated values. This is implementer-side source review, not independent acceptance and not runtime evidence.

## Result

Dynamic log fields are bounded control-flow or size metadata: API-level capability, attempt counters, timeout/retry durations, Boolean framework outcomes, and malformed report byte count. Other messages are fixed labels. No Bluetooth address, device name, report contents, RP/account identifier, or exception object/message is interpolated into Logger calls. The source review does not determine whether every timing/control-flow field is acceptable under all operational logging policies.

Existing configured-device probes cover selected initialization, invalid-address, no-adapter, paired-connect, unregister, receiver-cleanup and proxy-close failures on API 29/API 35. Registration retry/timeout/callback variants, other lifecycle paths, release routing and writer rotation/fallback are not established by this source inspection and remain UnVerified.

## Cross references

- `evidence/t122-bluetooth-hid-device-wrapper-invalid-address-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-no-adapter-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-paired-connect-failure-branches-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-unregister-permission-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-close-receiver-failure-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-close-proxy-permission-configured-api29-api35-candidate-3b349c-20261123.md`
- `evidence/t122-bluetooth-hid-device-wrapper-initialize-permission-configured-api29-api35-candidate-3b349c-20261123.md`
