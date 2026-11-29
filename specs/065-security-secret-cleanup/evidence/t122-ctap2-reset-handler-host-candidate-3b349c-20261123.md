# Ctap2ResetAuthenticatorHandler diagnostic probe — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt`, SHA-256 `e28f5881b3b4feaff7eba24a7f2aff60e6823f16c391f1b3bb6691961c2b0b30`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/Ctap2ResetAuthenticatorHandlerT122ProbeTest.kt`, SHA-256 `e4796770197e28815429cdc318e7366ab50b1e71ea6895527cc17d8a840e3456`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.ctap2.Ctap2ResetAuthenticatorHandlerT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. A synthetic FIDO2 reset exception with an account/error marker produced the fixed start and failure labels only, omitted the marker/throwable, and returned CTAP processing error `0x17`.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.ctap2.Ctap2ResetAuthenticatorHandlerT122ProbeTest.xml`, SHA-256 `8b80015e93e430e2335192f413badd54c22709eb3b848c07a605cef5157cbad1`.
- Scope: host-only evidence for reset handler's FIDO2 exception path. The source documentation says this handler is not connected to the production CTAPHID command switch until user-presence and power-up-window checks exist; no production reachability or Android destination claim is made. Other exception types and release/device behavior remain Unverified. Temporary test source was removed from the candidate.
