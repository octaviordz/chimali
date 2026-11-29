# Ctap2ResponseBuilder GetInfo diagnostic host probe — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResponseBuilder.kt`, SHA-256 `455b95ea1c4b3f705bfcd1942016e9323175491955ae13a9c8f6f673e870c917`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/Ctap2ResponseBuilderT122ProbeTest.kt`, SHA-256 `8E3D5BA2F8B6CAC4DB55C3816288F199595414312C00F8B64725897B16402BE8`.
- Command from the frozen candidate checkout: `./gradlew :feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.ctap2.Ctap2ResponseBuilderT122ProbeTest' --console=plain --no-daemon` (Windows PowerShell wrapper `gradlew.bat`; Gradle 9.6.0, JDK 25).
- Result: 1/1 passed. The probe captured the GetInfo writer message; it contained only fixed CTAP versions/extensions and the AAGUID byte length (`16bytes`). The synthetic AAGUID hex, serial number, and firmware version did not appear in messages or throwables.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.ctap2.Ctap2ResponseBuilderT122ProbeTest.xml`, SHA-256 `E64D721D658B67A9CE370343D3FFD31AB74B09F8550DABD65263B4822123A33B`.
- Scope: host-only output evidence for this GetInfo source callsite. It does not verify configured Android destinations, other response-builder paths, release behavior, physical devices or native/provider output. The temporary test source was removed from the candidate; the frozen worktree is clean.
