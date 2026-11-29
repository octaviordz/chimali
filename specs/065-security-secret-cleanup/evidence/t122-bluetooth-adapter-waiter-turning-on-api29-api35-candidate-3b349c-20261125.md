# Bluetooth adapter state waiter TURNING_ON probe — candidate 3b

## Candidate and invocation

- Frozen commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Frozen tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt`: SHA-256 `8bff2fc5eeb65ccd8a801714dc2c46a5bf427fc29af88a077802062cb179ba1a`.
- Temporary instrumentation source, retained in the evidence bundle: `candidate-3b-t122-bluetooth-adapter-waiter-turning-on-api29-api35-20261125/BluetoothAdapterStateWaiterTurningOnT122ProbeTest.kt` (SHA-256 `732b5981db84ef559bca187e5358a13101e61cbd8d5bacc69f013a7f9dfb35ad`). It was removed from the candidate checkout after the run.
- Command: `:feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.bluetooth.BluetoothAdapterStateWaiterTurningOnT122ProbeTest'`.

## Results

| Cohort | Result | Retained report |
|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | 1/1 passed; 0 failures/errors/skips | `candidate-3b-t122-bluetooth-adapter-waiter-turning-on-api29-api35-20261125/TEST-Mi-A2-API29.xml` (SHA-256 `efd6d3d494d1dc36b91a1584662a6a38cbbf637c401d25d4ec85bacd3164470`) |
| AOSP ATD x86_64 emulator, Android 15/API 35 | 1/1 passed; 0 failures/errors/skips | `candidate-3b-t122-bluetooth-adapter-waiter-turning-on-api29-api35-20261125/TEST-AOSP-API35.xml` (SHA-256 `c2db9015054b7191b157ae89fb87fc4505f4f1975e1f14932b08c1d073d2a289`) |

The mocked state sequence was `STATE_TURNING_ON`, `STATE_TURNING_ON`, then `STATE_ON`. The assertions confirmed the final state, exactly three adapter-state reads, and two DEBUG events with the fixed 500 ms delay and bounded attempt numbers 1 and 2. No throwable was supplied. The test temporarily installed an in-memory Kermit writer to inspect the call-site events; it did not capture configured Logcat or app-private output. Those destination routes are mapped separately in `t122-bluetooth-adapter-state-waiter-source-to-destination-trace-candidate-3b349c-20261125.md`.

An initial probe draft failed because its test-only writer asserted the direct Kermit tag would be `Fido2`; this call path supplied an empty tag in that setup. The probe was corrected to avoid a tag assumption, and the final run passed on both cohorts. No candidate product source was changed. Device fingerprints and the full command are retained in `candidate-3b-t122-bluetooth-adapter-waiter-turning-on-api29-api35-20261125/device-build-facts.txt` (SHA-256 `89937eabb9d5ee19284f01288c38e063869dc9cfc405973963b1eb821b524475`).

## Limits

This is a synthetic adapter-state test, not a physical Bluetooth state transition or OS permission test. It verifies one debug/test call-site branch only; it does not prove release output, production R8/signing, OEM timing, actual destination delivery, rotation/fallback, or broader Bluetooth behavior. It does not close T122. The temporary test source was removed and the candidate worktree returned clean at the frozen commit.
