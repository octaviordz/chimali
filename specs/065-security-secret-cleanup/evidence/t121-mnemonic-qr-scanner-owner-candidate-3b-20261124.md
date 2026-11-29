# T121 MnemonicQrScanner owner reassessment — candidate 3b

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Usage: `U-FIDO-MNEMONIC-QR-SCANNER-001`; classification `CLS-KEY-001`; boundary `BND-SYS-001`.
- Candidate source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt`: SHA-256 `48dfd10d40cc0f23493e6229d3f3c5a0e3618d01060f29b8c02cd52067e07b3a`.
- Candidate test source `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/ui/MnemonicFrameLifecycleTest.kt`: SHA-256 `93d79d6110b19f1bc5092f85d9ebb57dad7dfa1ff1b9522247b90dbfea88f00d`.
- Both sources match candidate 3b byte-for-byte.
- Retained result: `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.MnemonicFrameLifecycleTest.xml`, 3 tests, zero failures/errors/skips; SHA-256 `CB08F3F48BB9BE8337870B02984E478B65D88199912B17EA09CB788EF23C1667`.

## Candidate-bound owner assertions

The three host cases assert that the frame-release helper closes once after synchronous setup failure, after asynchronous completion (even if the callback is invoked twice), and after a failure that occurs after completion registration. This verifies those helper transitions and only those transitions. The assertions do not instantiate a CameraX `ImageProxy`, run ML Kit, decode a QR value, or exercise Compose disposal.

## Owner and boundary limits

The candidate source converts ML Kit's immutable `Barcode.rawValue` to a mutable phrase array after its word-count check and transfers the array to the development import owner. The immutable String, ML Kit/CameraX buffers, Android image/provider copies, import-owner downstream lifetime and heap retention remain outside the host assertions and UnVerified. Candidate-specific configured-writer probes cover diagnostic content only; they are not scanner-owner lifecycle evidence. T121 remains open.
