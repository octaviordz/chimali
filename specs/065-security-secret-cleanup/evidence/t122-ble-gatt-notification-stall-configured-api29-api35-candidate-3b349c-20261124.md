# T122 BLE notification-stall configured-output probe

## Scope

This probe exercises the notification completion-timeout branch in the frozen candidate's `BleGattTransport`. The test used a synthetic session, a `BluetoothDevice` handle created with `getRemoteDevice`, and a fake GATT sender that accepted notification initiation but intentionally never supplied the completion callback. No connection, pairing, discovery or radio peer was used.

## Result

`notificationTimeoutUsesFixedConfiguredWarning` passed 1/1 on the physical Mi A2 (API 29) and API 35 AOSP emulator. In each run the configured app-private output and process Logcat contained the fixed message `BleGattTransport: Notification stalled for 5 seconds; aborting session`. The unique synthetic CTAP payload marker and its hexadecimal representation were absent from the appended private output.

The test source, per-device XML results, sanitized Logcat warning lines and device/build facts are retained in `candidate-3b-t122-ble-notification-stall-api29-api35-20261124/`.

## Limits

This verifies only the notification-completion timeout for a synthetic session with a fake sender. It does not verify actual GATT delivery, adapter or peer behavior, production signing, release routing, crash-file rotation/fallback, or other `BleGattTransport` branches. T122 remains open for the broader emitter/destination reconciliation and unverified branches.
