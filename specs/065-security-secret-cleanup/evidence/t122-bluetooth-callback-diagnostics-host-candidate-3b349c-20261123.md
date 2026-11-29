# T122 Bluetooth callback diagnostic host evidence — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source identities:
  - `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt`, SHA-256 `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc`.
  - `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt`, SHA-256 `8bff2fc5eeb65ccd8a801714dc2c46a5bf427fc29af88a077802062cb179ba1a`.
- Test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinatorTest.kt`, SHA-256 `40354f59041e6dfc0dbad13619de05e196e2f16a68a294589fcd53f0778e3d6c`.
- Exact-candidate run: full `:feature:fido2:testAndroidHostTest` on Windows, Gradle 9.6.0, JDK 25, as documented in `fido-full-host-candidate-3b349c-20261122.md`.
- Source-specific retained XML: `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml`, 43 tests, 0 failures/errors/skips, SHA-256 `eebde4feb70e59c4debc495a641a9212a008b1be34563c15ea7dce388794d8d8`.
- Relevant assertions include omission of paired-device addresses and callback-supplied identifiers, omission of platform connection/bond state values, and omission of synthetic Bluetooth permission/adapter exception details with no attached throwable. The test confirms the captured messages are fixed/sanitized for these exercised paths.
- Disposition: Host-only, limited for the two named candidate source files and exercised paths. Tests replace Kermit with in-memory writers; configured Android destinations, physical Bluetooth behavior, other emitter paths, and iOS/native output remain Unverified. This does not complete T122.
