# T122 MakeCredential caller cancellation, release/R8, API 29

## Scope

This probe exercised the candidate-bound `Ctap2MakeCredentialHandler` caller-cancellation terminal through its configured private diagnostic writer. It used only synthetic request, event and cancellation markers. It does not claim production signing or production R8 mappings.

## Candidate and build

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate handler source SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Target: `com.chimali.diagnosticrelease`, `diagnosticRelease`, non-debuggable, R8-minified/resource-shrunk, development-signed; not production delivery.
- Target APK SHA-256: `1b1dee3862c0e8d7a017eb5fa630098e7b00783d05ac137ac359e060a0341376`.
- Instrumentation APK SHA-256: `e91cef1287e4cf4fc383fb8f9ea21e32d8f3f287e98dc0af17394dde0a60beae`.
- Device: physical Xiaomi Mi A2, Android 10/API 29, MIUI V11.0.28.0.QDIMIXM.
- Test: `Ctap2MakeCredentialCancellationReleaseT122ProbeTest#callerCancellationCleansUpWithoutReleaseFailureOrTimeoutOutput`.

## Result

The test passed 1/1 on 2026-11-24. After `RegistrationRequested` reached the event bus, the probe cancelled the caller. Cancellation propagated, the deferred operation was cancelled, event cleanup completed, and `CeremonyLock` was released. The synthetic cancellation-cause marker was absent from configured private output. The output also omitted both `MakeCredential timed out after` and `Registration failed or was cancelled`; synthetic RP, user, display and credential markers were absent.

## Limits

The test uses a temporary R8 keep seam for the handler, initializer, event types and direct reflection dependencies. Those kept classes are not fully obfuscated, so this does not establish production mappings. Development signing, one physical API 29 device, a synthetic caller cancellation, and the configured private writer are the only tested conditions. It does not cover successful registration, a real authenticator/BLE interaction, direct sinks, crash-file rotation/fallback, process death, other API/OEM cohorts, or production signing. T122 remains open.

## Retained artifacts and SHA-256

The bundle is `evidence/candidate-3b-t122-makecredential-cancellation-r8-release-api29-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `TEST-Mi-A2-API29.xml` | `b56753b8d82c19c27cf3f5b17e021bfad7998aff78adcbdb190c09900b4c1199` |
| `sanitized-observations-api29.txt` | `bf97df2d15aaec92e4ef13843f8346a0a72c8820971db37d1dae96fadf79996d` |
| `Ctap2MakeCredentialCancellationReleaseT122ProbeTest.kt` | `6662fd354ce14ddbf2885d0d8b08d420542f69c22a9fe17c438257208a659ee4` |
| `temporary-r8-keep-rules.txt` | `148d470f8010eeffa4605e8d4d23d8c44402f254cbe8a7cccc9ad998e05e1d36` |
| `r8-mapping-excerpt.txt` | `5f687ec8163b40e6b79de1e9c0fec3262d4c01423558f9cf5cf7227ac1d9efe3` |
| `device-build-facts.txt` | `df7a8d849fe221521ce50991d9ce9d3076949a1b8211a8a06ff3069d41adf3d6` |
