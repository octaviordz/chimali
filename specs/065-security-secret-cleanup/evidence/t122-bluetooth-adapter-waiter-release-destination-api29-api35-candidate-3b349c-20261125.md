# BluetoothAdapterStateWaiter diagnosticRelease private destination — candidate 3b — 2026-11-25

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate `BluetoothAdapterStateWaiter.kt` source hash matched the disposition register.
- Invocation: `:app:connectedDiagnosticReleaseAndroidTest` filtered to `BluetoothAdapterWaiterReleaseDestinationT122ProbeTest`, with `chimaliTestBuildType=diagnosticRelease` and serial-specific `ANDROID_SERIAL` selection.
- Results: 1/1 passed on physical Xiaomi Mi A2/API 29 and 1/1 passed on Android ATD AOSP emulator/API 35.

The probe invoked the candidate waiter reflectively through a test-only R8 keep seam. Its injected adapter supplier threw a synthetic `SecurityException` carrying a unique marker. The method returned `BluetoothAdapter.ERROR`; the fixed permission-denied warning appeared in the appended configured app-private crash log, while the marker was absent from that output. The target process Logcat contained no matching warning delta and no marker. Only sanitized assertion summaries and JUnit XML were retained; app-private log contents and raw Logcat were not exported.

This is a controlled exception-injection branch, not an OS permission denial or physical Bluetooth-adapter query. The target was non-debuggable, R8-minified, resource-shrunk and development-signed, but the temporary keep seam preserved the waiter class/method for reflection. Therefore exact production R8/signing behavior, hardware permission behavior, the `STATE_TURNING_ON` delay/retry path, other OEMs and other failure branches remain unverified. T122 remains open.

Artifacts are in `candidate-3b-t122-bluetooth-adapter-waiter-release-destination-api29-api35-20261125/`: retained probe source, per-device JUnit XML, sanitized assertion summaries, build/device facts, R8 mapping excerpt and temporary-rule note.
