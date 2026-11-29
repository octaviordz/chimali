# T122 BleGattTransport unavailable-Bluetooth diagnostic evidence — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt`, SHA-256 `5BAD4400D3951551A121BF4B2841711927909294FD87D1E9DA028553BA787039`.
- Temporary exact-candidate instrumentation source: `evidence/candidate-3b-t122-ble-gatt-transport-unavailable-api29-api35-20261123/configured-probe-source.kt`, SHA-256 `F1538965EE9472CE042E00CBC6632CE6E7B5F88C3730AF3B2087FD80ACA5957D`.
- Probe invokes the transport's internal unavailable-Bluetooth handler with a synthetic `SecurityException`; advertiser and GATT interfaces are fakes. No Bluetooth radio, peer, GATT service or CTAP operation is used. It verifies the fixed recovery state, advertising stop and private configured-log output.
- Physical Xiaomi Mi A2, Android 10/API 29: 1/1 instrumentation test passed. XML SHA-256 `6A83B8F2C281368473802339CB58F73A7021B3D5ADE2DAD517D95E47241BEA32`; filtered Logcat SHA-256 `565E8E3A265FC458F1EB3CDB16C06C144CD984EAADAA546D49A8C989E86281BC`.
- Android 15/API 35 AOSP emulator: 1/1 instrumentation test passed. XML SHA-256 `E2FCBD2EB12B2D875D9D399E92BADC5AE58314147D91A4C88A7408168F709E83`; filtered Logcat SHA-256 `9A89E598ADF84DE87750ED69B3E5CE99C1F64E6614457DB5AA91BD88A9F85306`.
- Each Logcat capture contains `BleGattTransport: Bluetooth became unavailable during an active BLE session`; the synthetic exception marker is absent. The test also asserts the recovery message is `Bluetooth is off; restore Bluetooth and retry` and advertising stops once.
- Limits: directly exercises the injected handler branch, not actual adapter shutdown or a live BLE session. Other transport diagnostic branches, release routing, rotation/fallback and OEM behavior remain UnVerified. T122 remains open.
