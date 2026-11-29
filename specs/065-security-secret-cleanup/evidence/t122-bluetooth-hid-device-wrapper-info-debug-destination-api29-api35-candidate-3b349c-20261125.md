# Bluetooth HID device wrapper paired-connect INFO destination — candidate 3b

## Candidate and procedure

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`.
- Temporary test source: `candidate-3b-t122-wrapper-info-debug-destination-api29-api35-20261125/BluetoothHidDeviceWrapperInfoDestinationT122Test.kt`, SHA-256 `946fdd80a99c24e88405da662ebdb61c88a88d435fc3bd26a3369da98ad55830`.
- Command: `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidDeviceWrapperInfoDestinationT122Test`.
- The test verified the target is debuggable and initialized `Fido2Initializer` to configure the privacy-scrubbed Logcat writer and local private writer. A synthetic bonded `BluetoothDevice` with marker-bearing address/name and a mocked `BluetoothHidDevice` returning `true` exercised `connect(BluetoothDevice)` through the paired-connect success branch. It did not access a real adapter, profile, host, permission, or Bluetooth connection.

## Results

| Cohort | Result | Retained result |
|---|---|---|
| Physical Mi A2, Android 10/API 29 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-info-debug-destination-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `04eb7ea54b3bf6768beaff62b0269d80bf0333c2805ee76d499dec8d6a75c93e`) |
| AOSP ATD emulator, Android 15/API 35 | 1/1 passed; no failures, errors, or skips | `candidate-3b-t122-wrapper-info-debug-destination-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `3e1d59b9434bacccf29b83fbdfec16a580db8295e6c81737054285409747115e`) |

The assertions confirmed that the fixed INFO message `connect(paired device) initiated: true` reached both the app-private log and process-filtered Logcat. The synthetic device identity marker was absent from both destinations. `assertion-summary.txt` (SHA-256 `45eb0fc939dfdb4746d30c567e30b7e4e0f600b7e65bbf9784496a0fa6a75c38`) retains the passed assertions; raw Logcat is not retained. Test APK identity and device/build facts are in `build-and-device-facts.txt` (SHA-256 `390ec518c17171c4bf2e74550a1418670b74df2fc36ab8b7f033c4cb281a474c`); the exact command is in `command.txt` (SHA-256 `9d642ade2028287774ffb526ce58b807b45f2f14706850ca39702eeb30cf936e`).

## Interpretation and limits

This verifies one paired-connect INFO event through configured debug/test destinations. It does not verify the non-debuggable release-derived INFO route, unmodified production R8/signing, actual Bluetooth behavior, other wrapper branches, rotation, fallback, physical API 35/OEM behavior, or overall T122 completion. The temporary test source was removed from the frozen candidate checkout after archiving; no product source changed. See the separate no-adapter WARN release-derived result in `t122-bluetooth-hid-device-wrapper-release-warning-private-destination-api29-api35-candidate-3b349c-20261125.md`.
