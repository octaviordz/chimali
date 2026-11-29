# BleGattTransport overlapping CMD_MSG diagnostic probe — candidate 3b

## Scope

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt`, candidate SHA-256 `5bad4400d3951551a121bf4b2841711927909294fd87d1e9da028553ba787039`.
- A fake `RawCtapOperation` suspends the first CTAP command. A second synthetic CMD_MSG carrying a unique marker is then delivered through the real session assembler and `BleGattTransport.onPacketReceived` while the first operation remains active. The test verifies one operation invocation, the fixed busy warning in the configured app-private log, and absence of raw/hex marker data.
- Advertiser/GATT sender are fakes and device lookup returns null. No Bluetooth radio, peer or GATT service is used. Input/frame buffers are erased in the test's `finally` block.

## Results

| Cohort | Result | Test XML SHA-256 | Sanitized Logcat SHA-256 |
|---|---:|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed | `980210C93B1098ACBFA03F7762CD07799BC9EFA89A130F5912CF87485B24E92E` | `09B8AC5D0399D77936302BB9FC7CD1D00CD0B5D58CF90065AB2A0782C2F1230B` |
| Android 15/API 35 AOSP emulator | 1/1 passed | `8FEF4B8DC136025C5083CB8D8623B10BF19AD697B8E3350324DCE2D3C8964C46` | `C14060AE2F50A529304DD253058C23C0501AD44EB3779E2BAE5D91EEE848A379` |

Retained instrumentation source SHA-256: `9F56B73A82DCF8657C190A8721F6BE8FDFBDE6A8E3D10E85264C3CE8AD96B820`.

Build/device facts SHA-256: `B9F8E0D45D4ED2608726492B0CB0B4F58DF1B02BCA252DBE5591881ECD3B0602`.

## Limits

This establishes only the overlapping-CMD_MSG rejection branch with a suspended synthetic handler and debug configured destinations. It does not establish live BLE behavior, error-notification delivery, other transport paths, release routing, rotation/fallback or overall T122. The temporary test source was preserved under evidence and removed from the application test source set afterward.
