# WalletMasterSeedProvider initialization diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt`, SHA-256 `987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e`.
- Probe assertion source: `t122-probe-sources-candidate-3b349c-20261123/WalletMasterSeedProviderT122Probe.kt`, SHA-256 `128f5a06cbeb6ec2ff428d49818bcf56d991355cbaad3d75b2922f54dca1a2096`.
- Command: `:feature:fido2:testAndroidHostTest --tests=com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.wallet initialization diagnostic omits mnemonic and seed material --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. The existing deterministic provider fixture initialized the wallet under `CapturedDiagnostics`; the probe required nonempty output and the fixed `Wallet root initialized` label and verified the mnemonic, Base64 seed and hex seed markers were absent.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml`, SHA-256 `244d6adc4ca6843b359a36eb2921484f300b9835a3fad4d43515e329e2f2f5c2`.
- Scope: Host-only, narrow for successful wallet initialization. DataStore/crypto failure branches, Android configured destinations, and downstream provider/secret retention remain UnVerified. The temporary assertion was removed from the frozen candidate.
