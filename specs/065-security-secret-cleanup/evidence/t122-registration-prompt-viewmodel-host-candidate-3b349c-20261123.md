# RegistrationPromptViewModel request diagnostics — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/RegistrationPromptViewModel.kt`, SHA-256 `bbd9fb5c7b7918d7bb51386101826cc0803ea9036a05900753cfd44bc8404d4d`.
- Exercised test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/RegistrationOwnerIntegrationTest.kt`, SHA-256 `895032054b30285894f33d7b97d00843f1af2e6d905bffc79004740213431252`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.integration.RegistrationOwnerIntegrationTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 26/26 passed. The request-dispatch/cancellation case captures at least one diagnostic while exercising synthetic RP and account fields, confirms the presenter reaches Cancelled, and asserts the marker is absent from captured messages and throwables.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.xml`, SHA-256 `ccc030b1de29b70500ad1104c4c08cd863215cfed17d889c3df780a7ecfb1922`.
- Scope: host-only for request dispatch/cancellation diagnostics. Other registration outcomes, Android configured destinations and device/runtime behavior remain Unverified.
