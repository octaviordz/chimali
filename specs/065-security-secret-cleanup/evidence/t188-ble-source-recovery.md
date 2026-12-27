# T188 BLE source snapshot recovery

All 17 source entries in these three historical manifests match raw Git blobs at the recorded candidate paths. Use `git show <commit>:<candidate path>` to recover each packet snapshot and verify its SHA-256 against the original manifest. This verifies source recovery only. It does not rerun the device tests or change their dispositions.

## t188-ble-discovery-peer-897239a-20261218

Commit `897239ae0506e24270d73831433656299e7b2a46`, tree `9a963dd28b52e6f5d1ca1aad656bb681686474c1`.

| Packet snapshot | Candidate path |
| --- | --- |
| `source/feature/fido2/src/androidDeviceTest/AndroidManifest.xml` | `feature/fido2/src/androidDeviceTest/AndroidManifest.xml` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleDiscoveryPeerDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleDiscoveryPeerDeviceTest.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` |

## t188-reconnect-04afa4c-20261218

Commit `04afa4ca0975e0b218744989d800b4b2d386498a`, tree `072af7bc4a921aa6e0df1a59bbb48a2b6781f1c2`.

| Packet snapshot | Candidate path |
| --- | --- |
| `source/feature/fido2/src/androidDeviceTest/AndroidManifest.xml` | `feature/fido2/src/androidDeviceTest/AndroidManifest.xml` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectPeerDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectPeerDeviceTest.kt` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` |

## t188-reconnect-0b13944-20261218

Commit `0b139441ec979d312f070d50bc5c48bc1b2038aa`, tree `99852c63a4aacb6b9f6d125a8f028a2142a23471`.

| Packet snapshot | Candidate path |
| --- | --- |
| `source/feature/fido2/src/androidDeviceTest/AndroidManifest.xml` | `feature/fido2/src/androidDeviceTest/AndroidManifest.xml` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectPeerDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectPeerDeviceTest.kt` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleReconnectStressDeviceTest.kt` |
| `source/feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBleAdvertiserDiscoveryDeviceTest.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleFraming.kt` |

## Physical-device packet inventory

Both the discovery and first reconnect review archives passed SHA-256, ZIP CRC and all internal manifest checks. The [discovery Java version receipt](t188-ble-discovery-peer-897239a-20261218/java-version.txt) is byte-identical to the reconnect receipt and matches both manifests. The [discovery cleanup receipt](t188-ble-discovery-peer-897239a-20261218/restore-and-cleanup.txt) records restoration of the Nokia Bluetooth setting and removal of both temporary test packages. The reconnect cleanup is documented in its [attempt history](t188-reconnect-04afa4c-20261218/attempt-history.md). The original device preflight and postflight files include device-specific identifiers and stay in the local packets. The archive checks were historical evidence verification only.
