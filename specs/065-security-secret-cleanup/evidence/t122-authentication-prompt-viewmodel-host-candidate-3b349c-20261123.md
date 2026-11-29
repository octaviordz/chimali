# AuthenticationPromptViewModel auto-confirm diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt`, SHA-256 `caca42b81dbf662cc570095d24d9e4622af7e7cff54eac5842d39bbc5f7d3d7a`.
- Probe assertion source: `t122-probe-sources-candidate-3b349c-20261123/AuthenticationPromptViewModelT122ProbeTest.kt`, SHA-256 `fe9fc590c6c75e5ddc7c23b62a473a1161ef6736bf9f3ad0213d19442cfc08b7`.
- Command: `:feature:fido2:testAndroidHostTest --tests=com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.authentication auto-confirm diagnostic excludes synthetic rp and failure values --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. With UV unavailable and a preferred discoverable assertion, the probe required a nonempty capture and the fixed auto-confirm label, and verified that the synthetic RP ID and use-case failure marker were absent from captured messages and throwable output.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-RegistrationOwnerIntegrationTest-authentication-auto-confirm.xml`, SHA-256 `83058c3895cb401a80c55be62d66a83ad7e0aa630bed317c393b0b0e533a2dc3`.
- Scope: Host-only, narrow for the UV-unavailable auto-confirm path. Incoming-request guard and general authentication-failure branches, configured Android destinations, and device behavior remain UnVerified. The temporary assertion was removed from the frozen candidate.
