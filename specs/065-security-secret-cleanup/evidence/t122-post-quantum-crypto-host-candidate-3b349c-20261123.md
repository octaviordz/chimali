# PostQuantumCrypto unavailable-provider diagnostics — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PostQuantumCrypto.kt`, SHA-256 `ee04f180563c91fd57ea20f0289d2cbddd7b26b241cd10bd9f50dff49674f189`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/PostQuantumCryptoT122ProbeTest.kt`, SHA-256 `4d645e11ffc94c506a51e6b76fde2cef70ac650be54f8e941cdbc577be0774e8`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.PostQuantumCryptoT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. With a synthetic unavailable provider name, support detection, seed import, signing and verification failure paths emitted four expected fixed diagnostics. The probe required at least four captured records and confirmed the provider-name marker was absent; `CapturedDiagnostics` also records throwable output.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.crypto.PostQuantumCryptoT122ProbeTest.xml`, SHA-256 `120ace8b856bc0780fe306560935bfe477dbd49d7ea21ee6851451f7e59e6071`.
- Scope: host-only evidence for these unavailable-provider paths. Configured Android destinations, Android/JCA provider behavior, and native/provider-owned retention remain Unverified. The temporary test was removed from the frozen candidate.
