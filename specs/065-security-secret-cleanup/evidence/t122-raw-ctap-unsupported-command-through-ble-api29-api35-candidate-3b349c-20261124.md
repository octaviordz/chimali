# RawCtapOperation unsupported-command diagnostic through BLE transport — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/RawCtapOperation.kt`, candidate SHA-256 `b1a391de2388bd2c948cd25ee366fd0ba0efa992609e7f00531f5bf098e873dc`.
- The test resolved the running application's `RawCtapOperation` through `ChimaliApplication`'s Koin graph, then sent an unknown CTAP command (`0x7e`) and synthetic trailing payload through a synthetic ready BLE session and the candidate `BleGattTransport`.
- Advertiser/GATT sender are fakes and device lookup returns null. No Bluetooth radio, peer, GATT service, credential or real CTAP operation is used.
- The test asserts the fixed private crash-log warning includes only the command selector, and rejects raw and uppercase-hex payload markers. The sanitized per-test Logcat excerpt shows the same bounded warning without marker content.

## Results

| Cohort | Result | Test XML SHA-256 | Sanitized Logcat SHA-256 |
|---|---:|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `5E3EE130ECA120A19038C10CBFE091AAB15801533C6A170861E2E600F72E849C` | `CE8B33C55A67893AA4EE706489615791FE0F7453C7BBC2AF38074EF251C9DF53` |
| Android 15/API 35 AOSP emulator | 1/1 passed | `EF5CC77B4DEDE48A5AC211E580BDCA88F4E8ADD303FDB9CD5F4095CD4C06F6B0` | `4C6A37B844FE1C3824C381B50955500474D073712507E5308BEE594B6A6C27C1` |

Retained instrumentation source SHA-256: `39123A5980DEB41CCD08E997785D939B19D65AB2C368398AB2E3FD5525AFD827`.

Build/device facts SHA-256: `CFA2FB581ABC0A1B649E4130EBBB929585E6B41CA1A643424D715E7217880405`.

## Limits

This adds transport-integrated evidence for the unsupported-command diagnostic in the debug configured private writer and Logcat. It covers one command selector only and does not establish actual BLE delivery, other CTAP operations, release routing, crash-file rotation/fallback, or overall T122. The temporary test source is retained under the evidence folder and was removed from the app test source set after capture.
