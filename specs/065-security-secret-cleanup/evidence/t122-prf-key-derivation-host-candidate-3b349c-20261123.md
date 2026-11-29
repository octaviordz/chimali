# PrfKeyDerivation output diagnostics — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivation.kt`, SHA-256 `a03bbd60079334237ac9f5c203241eafe1cf98472c54d35dd2b9999a00f484eb`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/PrfKeyDerivationT122ProbeTest.kt`, SHA-256 `baea005d30933135693ee87f916757dea1d474bc78e553aadd09a85b0b2dbd6`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.PrfKeyDerivationT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. The probe executes both `derive` and `deriveAll` with a synthetic credential identifier, requires at least two captured records, asserts the fixed `PRF output derived` message, and verifies the identifier is absent from messages and throwable output.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationT122ProbeTest.xml`, SHA-256 `5dbfb050e0ffc72fd849f0839efcb53c34d9ed558b39b487cb648cbf79035ef8`.
- Scope: host-only for successful derive/deriveAll output. Optional-extension unavailable warnings, Android configured destinations and provider/secret retention remain Unverified. The temporary test was removed from the frozen candidate.
