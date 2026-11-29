# BleGattTransport malformed CMD_CANCEL diagnostic probe — candidate 3b

## Scope

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt`, candidate SHA-256 `5bad4400d3951551a121bf4b2841711927909294fd87d1e9da028553ba787039`.
- Probe sends a synthetic nonempty CMD_CANCEL payload through the real session assembler and `BleGattTransport.onPacketReceived`. Advertiser and GATT response sender are fakes; device lookup returns null. No Bluetooth radio, peer, GATT service or CTAP handler is used.
- The assertion verifies the fixed warning reaches the configured app-private crash log and rejects both raw and hexadecimal synthetic payload markers. Payload and framed packet buffers are erased in `finally`.

## Results

| Device cohort | Result | Test XML SHA-256 |
|---|---:|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `0E7947FFB8241B9D8AA99CFD621B56902328080988BAC559A437B37713EA0610` |
| Android 15/API 35 AOSP emulator | 1/1 passed | `BA571BE0467EB83E8B0F86916A785D199DE4950A5B26F516F04ECEB405634B5E` |

Retained test source SHA-256: `EFA874885C86C0EE7968E1FDDA848186D1D3A8319E245C2E081FD65967A19416`.

Build/device facts SHA-256: `8F77B0C9CCE58DAD8F0ED42822B9D785ACFEF8443BF70E0AB1DA2105B8D9AD98`.

## Limits

This establishes one malformed-CMD_CANCEL branch through the candidate transport source with the initializer-configured debug/private writer. It does not exercise actual BLE, delivery of the error notification, active-peer behavior, other transport branches, release routing, rotated/fallback destinations, or OEM variation. The test source is retained as evidence and was removed from the application test source set after capture. T122 remains open.
