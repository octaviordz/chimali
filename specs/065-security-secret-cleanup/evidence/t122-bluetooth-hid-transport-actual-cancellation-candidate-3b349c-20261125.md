# Bluetooth HID transport actual caller cancellation — candidate 3b

## Candidate identity

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, SHA-256 `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488`.
- Probe source: SHA-256 `B5F3B18EB21BD1C4F85A5B337727E951A82D707307467A92E619711589E6F7D0`.
- Android device-test APK: SHA-256 `97F92A617A26E74077C0B63A46AD2181AA9B750FEDC88190666B2B22EDBF2F36`.

## Procedure and result

Ran `:feature:fido2:connectedAndroidTest` filtered to `BluetoothHidTransportActualCancellationT122ProbeTest`. Unlike the earlier probe that threw a synthetic `CancellationException` without cancelling its caller, this probe cancelled the actual caller `Job` while candidate `BluetoothHidTransportImpl.connectDevice()` was awaiting the mocked wrapper's `initialize()` call. On both cohorts, the caller job remained cancelled. The transport caught the cancellation through its `IllegalStateException` path in `connect()`, returned the fixed `Fido2Exception.TransportException("Failed to start HID transport")`, and `connectDevice()` emitted its fixed `Bluetooth HID host connection failed` diagnostic. The cancellation message marker was absent from configured private output and process Logcat.

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed (3.100 s) | `candidate-3b-t122-bluetooth-hid-actual-cancellation-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `DC8B6E713C1B5508D174BA3FFA8089A41CD7F360E7323CAC905A0245632A1B8D`) |
| Android 15/API 35 AOSP emulator | 1/1 passed (2.311 s) | `candidate-3b-t122-bluetooth-hid-actual-cancellation-api29-api35-20261125/TEST-API35-AOSP-emulator.xml` (SHA-256 `A324FCA342999B1DA4C357123463D00FC4C103038FB5A71E85DA5B919FADB36C`) |

Sanitized output excerpts: `candidate-3b-t122-bluetooth-hid-actual-cancellation-api29-api35-20261125/sanitized-output-excerpts.txt` (SHA-256 `947474238722D9017E13E93AB42D22E44847B15CD2F3027D0E6FF67CB171A468`). Probe source is retained at `candidate-3b-t122-bluetooth-hid-actual-cancellation-api29-api35-20261125/BluetoothHidTransportActualCancellationT122ProbeTest.kt` (SHA-256 `B5F3B18EB21BD1C4F85A5B337727E951A82D707307467A92E619711589E6F7D0`).

## Limits and source-trace note

The wrapper and suspended `initialize()` operation were synthetic; no Bluetooth adapter, profile acquisition, host or radio was exercised. This confirms the candidate transport's cancellation catch and fixed diagnostic outputs through test-process configured writers. It does not establish real profile cancellation, release/R8 behavior, fallback or every caller's handling. Source tracing found `Fido2HomeViewModel.connectDevice()` launches the suspend call and does not inspect its returned `Result`; cancellation still marks that coroutine job cancelled. The test does not exercise the view model. This is implementer-side evidence, not independent acceptance; T122 remains open.
