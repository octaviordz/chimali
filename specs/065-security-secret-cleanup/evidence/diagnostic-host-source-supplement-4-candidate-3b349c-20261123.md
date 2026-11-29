# Candidate 3b BLE/HID diagnostic host-only supplement 4 — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: seven source paths in Bluetooth HID and BLE/CTAP transport owners, tied to eight retained exact-candidate host reports.
- The reports contain 128 passing cases with zero failures/errors. Covered synthetic values include Bluetooth proxy descriptions, peer addresses, adapter status numbers, notification callback exception details, CTAP handler failures, channel IDs and GetInfo provider errors. No tests were run in this review.
- All evidence is host-only. It does not establish Android Bluetooth/GATT profile behavior, OEM output or configured production Logcat/file destinations.

## Candidate source hashes

| Source | SHA-256 |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | `8248C1176315DB02B90FAA44359831B63355BF6440F8A084911AFDD3158FCC3F` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt` | `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleSessionOwner.kt` | `E1585A02B574CD033DC4CC5A4930CDB1C3C762520C3A3E5BDDD3D190E5E61750` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt` | `2F3B4C21CFA5C8675E12A700C128C0DA99D3F4FE0EF2C5641695148FF79F5996` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt` | `6B2E0689EE25518F8D03BAEB84A13AFE9D98C2C7343E1CE9DD3DDB84589692B8` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt` | `5BAD4400D3951551A121BF4B2841711927909294FD87D1E9DA028553BA787039` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/RawCtapOperation.kt` | `B1A391DE2388BD2C948CD25EE366FD0BA0EFA992609E7F00531F5BF098E873DC` |

## Candidate test-source hashes

| Test source | SHA-256 |
|---|---|
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapperIncomingReportTest.kt` | `2BC25521EFB98691F3348A6B646DBB670DC484D32CEFA29FE6151DE458079696` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportLifecycleTest.kt` | `C69406A6CA31B48706627AFB1C7C26018BAF54D9371884D507B39EB7F5860ABF` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BleSessionOwnerTest.kt` | `F105D34D2C61777A360723C128D93AF2D8A4876C7F2C1D51B17CF85AEBF319F3` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BleNotificationWriterTest.kt` | `A37C5B7B8D6C07B8BF91AF953B875D9622474FBAEAFE57740ECDC11865BE611D` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwnerTest.kt` | `63D2260EA96257043C107C239A45C4582065BA339A326C743EDED17391D9417F` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleAssertionTest.kt` | `8916093AB5E4678A3F23E8FB739B75EF468C66908F6299A1E7B24D613A4366A4` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleLifecycleTest.kt` | `4C823C3DD0D848F99C23852B7DFF72CA5ADDDFA32A41CF62A63B623C5CDB109E` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/RawCtapOperationTest.kt` | `237965158449BE6B8CA3C8F7205AA592CEED5D0FEEADC52993C3F3418899C450` |

## Retained candidate XML

| XML path | Tests | Failures | Errors | SHA-256 |
|---|---:|---:|---:|---|
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml` | 32 | 0 | 0 | `F89F5786C17C55AC7897946D27247E86C06F96EF3EED5DA3F5A436CE68C7BC59` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml` | 20 | 0 | 0 | `21238343D6CCE11F575983C15B1FF3D9C79A755F2371CB33343F006493DB8566` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BleSessionOwnerTest.xml` | 18 | 0 | 0 | `63E493A19E2CCFAE93FA4C8F6588C15F8E9D75D67255AB0629C702A37CC9EE64` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.BleNotificationWriterTest.xml` | 18 | 0 | 0 | `99224A05D6CAFBEF6DB8F3B11D9D6780320192ACB721B4483B6B3F2425451220` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.CtapHidRequestOwnerTest.xml` | 4 | 0 | 0 | `169BC88AEFC0B2DEB28DC64ECB68D0A292E2FBF0483BDA45F0C85816358B24A1` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleAssertionTest.xml` | 10 | 0 | 0 | `0C2270F7B497402C1D6528D36F2E0917318EEE6AE5E5F0ECFA5E630F80374518` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.FidoBleLifecycleTest.xml` | 17 | 0 | 0 | `35A625906AF5F08203E651DF10274186648B55B13E55E2208B8009DF79D60D9E` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.RawCtapOperationTest.xml` | 9 | 0 | 0 | `5ADC52F19877C05A6C5A9045366B8CE92C9AD8B280AA607E3DCE69836C7EE761` |

## Per-source assertions and limits

| Source path | Host assertion and remaining gap |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | Initialization, connect, register, invalid-address and unregister diagnostics omit synthetic proxy/address/status/exception values. Bluetooth profile execution and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt` | Connect peer address, wallet-fenced cancellation details and completed report channel ID are omitted from captured host diagnostics. Device/profile execution and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleSessionOwner.kt` | Second-host rejection diagnostics omit both synthetic device addresses. BLE device lifecycle and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt` | Notification initiation and delivery callback exception details are omitted from captured diagnostics. GATT device behavior and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt` | A synthetic CTAPHID handler failure is omitted from captured diagnostics. Other owner outcomes and configured destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt` | Bluetooth-unavailable, CTAP-operation and stale-callback diagnostics omit exception details and stale/successor peer addresses in the mapped tests. Physical GATT callback behavior and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/RawCtapOperation.kt` | GetInfo provider failure details are omitted from captured host diagnostics. Other operation paths and configured destination remain open. |

These seven paths now have limited host-only dispositions. T122 remains open for production destination and remaining-emitter evidence.
