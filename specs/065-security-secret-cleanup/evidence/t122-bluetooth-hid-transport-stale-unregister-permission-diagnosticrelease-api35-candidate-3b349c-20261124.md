# Bluetooth HID transport stale-unregister permission failure — candidate 3b

## Candidate and build identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488`.
- Throwing cleanup call site: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt`, candidate SHA-256 `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f`; `registerApp()` invokes `hid.unregisterApp()` at line 518 and only catches `IllegalStateException` at lines 520–522.
- The isolated `diagnosticRelease` target was non-debuggable, R8-minified and resource-shrunk. It used a diagnostic package and development signing. APK and mapping hashes are retained in `candidate-3b-t122-bt-transport-stale-unregister-diagnosticrelease-api35-20261124/build-and-device-facts.txt`.
- A diagnostic-only exported provider is required for the separate AndroidTest package. Its source, the instrumentation test, merged manifest and class-mapping excerpt are retained in the bundle. No product source or manifest was changed.

## Procedure and observed outcome

The probe revoked `BLUETOOTH_CONNECT` on API 35 and invoked the actual `BluetoothHidTransportImpl.connect()` method using a fresh `BluetoothHidDeviceWrapper` to avoid sharing Application-startup state. The profile request proceeded. In `BluetoothHidDeviceWrapper.registerApp()` stale-registration cleanup, the platform threw `SecurityException` from `BluetoothHidDevice.unregisterApp()`. The wrapper's `try` catches `IllegalStateException` only, so the exception escaped through `BluetoothHidTransportImpl.connect()` rather than becoming its expected `Result.failure` path. The assertion checked only sanitized stack class/method names to identify `unregisterApp`; it did not retain or expose the exception message.

The API 35 test passed 1/1 with zero failures, errors or skips. It also asserted that neither the wrapper `getProfileProxy` permission label nor `Bluetooth HID transport connection failed` appeared in the configured private writer or target-process Logcat, and that `password=` was absent. This is positive evidence of a missing-diagnostic/uncaught-exception branch, not evidence that this permission path is handled safely.

| Cohort | Result | Retained XML |
|---|---|---|
| Android 15/API 35 AOSP ATD emulator | 1/1 passed; zero failures, errors or skips; observed uncaught stale-unregister exception and no two fixed diagnostics | `candidate-3b-t122-bt-transport-stale-unregister-diagnosticrelease-api35-20261124/TEST-API35-AOSP.xml` |
| Physical Xiaomi Mi A2/API 29 | 1 test, zero failures/errors, 1 skip because the runtime permission applies from API 31 | `candidate-3b-t122-bt-transport-stale-unregister-diagnosticrelease-api35-20261124/TEST-Mi-A2-API29.xml` |

## T122 disposition and limits

This adds a real runtime permission-denial observation for the wrapper/transport path to the existing configured-writer source evidence. It identifies a gap: stale `unregisterApp()` can throw before either the wrapper's `registerApp()` permission diagnostic or the transport's fixed failure diagnostic is emitted. The probe does not establish a correction, production signing/package reachability, ordinary app initialization behavior, physical API 35/OEM behavior, real Bluetooth peer behavior, or rotation/fallback. API 29 cannot exercise this API 31+ runtime permission branch. Other wrapper/transport Logger call sites and destinations remain only as covered in the per-source register; T122 remains open.

Exact command, device facts, test source, provider, merged manifest, hashes and mapping excerpt are in the bundle. The XML validates the asserted outcome; the source assertions define the checked private-file and target-PID Logcat observations.
