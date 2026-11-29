# T122 MakeCredential missing-user field, release/R8, API 29

## Scope and candidate

This probe exercised the candidate-bound MakeCredential parser's missing-required-user path through the configured private diagnostic writer. It used a synthetic request with an RP-name marker and deliberately omitted both the user (`0x03`) and public-key parameters (`0x04`). The parser rejects the first missing field, user, before processing the next omission.

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate handler SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Target: `com.chimali.diagnosticrelease`, non-debuggable `diagnosticRelease`, R8-minified/resource-shrunk, development-signed; not production delivery.
- Device: physical Xiaomi Mi A2, Android 10/API 29, MIUI V11.0.28.0.QDIMIXM.
- Test: `Ctap2MakeCredentialMissingFieldReleaseT122ProbeTest#missingUserFieldUsesFixedReleaseDiagnosticWithoutRequestValues`.

## Result

The test passed 1/1 in 0.029 seconds. The handler returned CTAP status `0x12` and released the ceremony lock. The initializer-configured private writer contained the fixed `MakeCredential failed with a FIDO2 error` label. It omitted the synthetic RP-name marker and parser detail strings `Missing user entity` and `Missing pubKeyCredParams`.

## Limits

The test uses a temporary R8 keep seam for the handler and direct reflection dependencies, development signing, one API 29 device, and the configured private writer only. It does not establish production signing/mappings, other destinations, other missing-field permutations, other MakeCredential terminals, real authenticator/BLE behavior, or other API/OEM cohorts. No raw private log or unsanitized Logcat is retained. T122 remains open.

## Retained artifact hashes

Bundle: `evidence/candidate-3b-t122-makecredential-missing-user-r8-release-api29-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `TEST-Mi-A2-API29.xml` | `10c404cdb9232b8a088c9bc22f36c1773a63af34615f0d95072118782b9a5a20` |
| `sanitized-observations-api29.txt` | `377aa01faf9fa1357d801df6bf96fb3ab5305d236293a474ea71316e857ac340` |
| `Ctap2MakeCredentialMissingFieldReleaseT122ProbeTest.kt` | `e9a8e810df4c72236421cb7ce83d56f41d9a8289aae595ee4efc00d05c324954` |
| `temporary-r8-keep-rules.txt` | `823545f8de5a2b9d95e911ff1739bfcd65465d77a54431d397251e40c55d6f93` |
| `r8-mapping-excerpt.txt` | `81d8ba572ecf07c34c26a2bb2558efaa249aec32095c0a1ff3d40e1ad50a538b` |
| `device-build-facts.txt` | `892268fbeeb6cf33efd9df4f5cdc9d612313ea9a6640f1c38618d1eb441786bb` |
