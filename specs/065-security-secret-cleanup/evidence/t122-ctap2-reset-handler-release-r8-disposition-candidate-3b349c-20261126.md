# CTAP2 reset-handler release R8 disposition — candidate 3b

- Date: 2026-11-26
- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`
- Build: `:app:assembleRelease` succeeded; release tasks were up-to-date in the clean frozen-candidate checkout.
- APK SHA-256: `383BCDF4D4FE22D1397BA63566E943BBE7F7B34EABB2E447F59FF424A1C98F42`.
- R8 mapping SHA-256: `1A75990EA8E84E933A44C93489AAB2223E17064DDE725CA854660816828BDF68`.
- R8 usage SHA-256: `8FEB36F4B992DE92E95484E30ED0F4559FCE9960A209A034A0964CD0757D1A08`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt`, SHA-256 `e28f5881b3b4feaff7eba24a7f2aff60e6823f16c391f1b3bb6691961c2b0b30`.

The candidate-wide tracked Kotlin reference search finds no production consumer or call to `handle()`. The R8 usage output lists `handle(byte[], Continuation)` and the handler's stored use-case field among removed members. The mapping retains the class shell and companion initialization but does not map a `handle` method. This corroborates the existing no-production-route disposition for this release artifact, while distinguishing a generated Koin provider/type reference from executing the reset handler.

The release variant uses the repository's `devRelease` signing configuration; this is not production signing. The APK was not installed or run. This report does not establish reset protocol safety, user-presence checks, production command routing or runtime behavior. It narrows only this source's release-artifact applicability and does not close T122. Retained excerpts and build facts are in `evidence/candidate-3b-t122-reset-handler-r8-release-20261126/`.
