# T122 Fido2CryptoService diagnostic host probe — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt`, SHA-256 `7a014fd1f8a72f44082ceb0fe518e2db8a28d4334fc11a2db8c91996e3019edf`.
- Temporary host probe source retained at `t122-probe-sources-candidate-3b349c-20261123/Fido2CryptoServiceT122ProbeTest.kt`, SHA-256 `919a9068f947d642757b62d187a3310e8c49d388250ae51648de34d0d475a07e`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.Fido2CryptoServiceT122ProbeTest'`.
- Environment: Windows; Gradle 9.6.0; JDK 25; JVM host. The temporary test-only source was removed after the run; the candidate worktree is clean at the exact frozen commit.
- Result: 1 test passed, 0 failures/errors/skips. The probe injected one synthetic provider exception marker through both public-key derivation and signing. Captured Kermit output contained exactly `Credential public-key derivation failed` and `Credential signing failed`, with neither the marker nor an attached throwable.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.crypto.Fido2CryptoServiceT122ProbeTest.xml`, SHA-256 `a4eda19beaaa3d8010143ce199d1c320ef440a17bdd32b211be2345faccd92eb`.
- Disposition: Host-only, limited. This verifies the candidate error-label path and one injected provider failure through an in-memory Kermit writer; configured Android destinations, other crypto/provider failures and release routing remain Unverified. T122 remains open.
