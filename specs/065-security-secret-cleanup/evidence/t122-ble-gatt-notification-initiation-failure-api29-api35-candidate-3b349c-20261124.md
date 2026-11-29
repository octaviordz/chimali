# T122 BLE notification-initiation failure probe

## Scope

This probe exercises `BleNotificationWriter` when the GATT sender immediately rejects notification initiation. It used a synthetic session and a `BluetoothDevice` handle created with `getRemoteDevice`; the fake sender returned `false`. No connection, pairing, discovery or radio peer was used.

## Result

`notificationInitiationFailureUsesFixedConfiguredWarnings` passed 1/1 on the physical Mi A2 (API 29) and API 35 AOSP emulator. Both configured app-private output and process Logcat contained the fixed writer error, `BleNotificationWriter: Failed to initiate GATT notification`, followed by the transport warning, `BleGattTransport: Notification stalled for 5 seconds; aborting session`. The synthetic raw and hexadecimal payload markers were absent from the private output.

The test source, per-device XML results, sanitized Logcat lines and device/build facts are retained in `candidate-3b-t122-ble-notification-initiation-failure-api29-api35-20261124/`.

## Limits

This verifies only immediate initiation rejection using a synthetic session and fake sender. It does not verify Android stack behavior with a real peer, actual notification delivery, production signing, release routing, crash-file rotation/fallback or other BLE failure branches. T122 remains open.
