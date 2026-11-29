# T121 source and assertion mapping — Bluetooth wrapper permission tests

## Candidate-bound source

- Candidate commit/tree: `35ce3b6b156bb33be842a360be3e918d6972eda3` / `7da64e73fc857541414ff440e78f779ca88a2790`.
- Source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapperPermissionFailureTest.kt`.
- Source SHA-256: `b53fa35aa41eef1c1dc3ab912c95e154ebce78eb1f7d32e885b23e2aba939102`.
- JUnit report: `evidence/candidate-35ce3b-t121-inventory-refresh-20261126/BluetoothHidDeviceWrapperPermissionFailureTest.xml`.
- JUnit SHA-256: `7572f9e66f394ba4b217d4d4462db9208776dff8f4efad368446e8a1409eb24b`.

## Assertions and boundary

The two synthetic Android host tests cover distinct terminal paths at `BluetoothHidDeviceWrapper`:

1. When `BluetoothAdapter.getProfileProxy()` returns `false`, `initialize()` attempts the configured three requests, returns the fixed failure message, and captures the fixed diagnostic label.
2. When stale `unregisterApp()` throws a `SecurityException` containing a synthetic marker, `registerApp()` returns `Fido2Exception.BluetoothPermissionDenied` with a fixed message, captures a fixed diagnostic, omits the marker, and does not call `registerApp()`.

The source therefore has a Relevant test usage under `CLS-FIDO-004` and `CLS-ERR-001`, with error-text boundary `BND-ERR-001` and requirements FR-008/009, NFR-SEC-030/041, and TR-AUTH-031. The usage is included as `U-FIDO-BT-WRAPPER-PERMISSION-TEST-001` in the candidate-35ce inventory/worklist.

The exact candidate capture run `954edfc6-e7a8-428c-8445-b7bc54f3deed` executed both cases: 2 tests, 0 failures, 0 errors, 0 skipped. These are mocked host tests; they do not establish actual Android Bluetooth permission behavior, live HID host interaction, release/runtime diagnostic destinations, production signing, or independent assertion adequacy. The 641-row reviewer worklist leaves reviewer fields blank and asks for semantic review of this usage.
