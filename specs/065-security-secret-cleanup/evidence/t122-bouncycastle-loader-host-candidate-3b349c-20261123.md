# BouncyCastleLoader provider replacement diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt`, SHA-256 `fc24d454dc6132fbf62900b5c90880826d2005ad0dec736de41730edca8a17f8`.
- Temporary test source: `t122-probe-sources-candidate-3b349c-20261123/BouncyCastleLoaderT122ProbeTest.kt`, SHA-256 `16e331ff6ab7916d8fd41771d2fcbaecb1f2318360b5ce46978816ad349e06d1`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.util.crypto.BouncyCastleLoaderT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. The probe temporarily registers a synthetic `BC` provider whose description contains a marker, captures Kermit output while the loader replaces it, verifies the fixed `replacing existing: true` message and confirms the provider description marker is absent. The provider list is restored in `finally`.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.util.crypto.BouncyCastleLoaderT122ProbeTest.xml`, SHA-256 `d328035b782d5c124b1362f49af6945933941c3c242b0dca6f2efaccda932268`.
- Scope: host-only evidence for provider registration's one fixed diagnostic. It does not prove Android configured destination output or other crypto/provider failures. Temporary probe source was removed from the candidate; the frozen worktree is clean.
