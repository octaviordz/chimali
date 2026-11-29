# T122 BleGattTransport CTAP failure diagnostic evidence — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt`, SHA-256 `5BAD4400D3951551A121BF4B2841711927909294FD87D1E9DA028553BA787039`.
- Temporary exact-candidate instrumentation source: `evidence/candidate-3b-t122-ble-gatt-transport-ctap-failure-api29-api35-20261123/configured-probe-source.kt`, SHA-256 `95EF5DAD49ECB036A3BE9345DC4B8AD3B4CD4FC9EA526C72DE50AD44B1525AF7`.
- Probe admits a synthetic GetInfo CTAP-over-BLE message to a test session and injects a synthetic exception from `RawCtapOperation`. No device, peer or Bluetooth radio is used. It verifies the configured private log receives the fixed CTAP failure diagnostic and omits the exception marker.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 instrumentation test passed. XML SHA-256 `1ACEBE69225E184E6C0BD6C0C0D6BA69277FEE4A50332EAA646797D87781FFDB`; filtered Logcat SHA-256 `8588A26D9452D312ACE27C6824803F162F3531D4E511B6A802AA8F3FBC544432`.
- Android 15/API 35 AOSP emulator: 1/1 instrumentation test passed. XML SHA-256 `C0D682EE074BE4F2199467FA2799499B222480FAF68B423E322D551875B22553`; filtered Logcat SHA-256 `EB9D806B23FA5C39CE12AAB4513C52623C930817F68D8EA6394E9D479DEA952F`.
- Both Logcat captures show the fixed `BleGattTransport: CTAP operation failed; returning CTAP2_ERR_OTHER` message and the bounded `GetInfo` diagnostic label; the synthetic exception marker is absent. The no-device notification path also emitted its fixed initiation/stall messages.
- Limits: synthetic handler failure and test-only session only. A real CTAP implementation/credential, active peer, GATT transport, successful response delivery, release routing, rotation/fallback and OEM behavior were not exercised. T122 remains open.
