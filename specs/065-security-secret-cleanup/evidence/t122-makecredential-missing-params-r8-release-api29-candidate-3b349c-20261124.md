# T122 MakeCredential missing public-key parameters, release/R8, API 29

## Scope and candidate

This probe exercised the candidate-bound MakeCredential parser's distinct missing-required-`pubKeyCredParams` path through the configured private diagnostic writer. The synthetic request included a challenge, RP and user, but omitted required parameter `0x04`.

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate handler SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Target: `com.chimali.diagnosticrelease`, non-debuggable `diagnosticRelease`, R8-minified/resource-shrunk, development-signed; not production delivery.
- Device: physical Xiaomi Mi A2, Android 10/API 29, MIUI V11.0.28.0.QDIMIXM.
- Test: `Ctap2MakeCredentialMissingParamsReleaseT122ProbeTest#missingPublicKeyParametersUsesFixedReleaseDiagnosticWithoutRequestValues`.

## Result

The test passed 1/1 in 0.025 seconds. The handler returned CTAP status `0x12` and released the ceremony lock. The initializer-configured private writer contained the fixed `MakeCredential failed with a FIDO2 error` label. It omitted the synthetic RP/user/display marker and parser details `Missing pubKeyCredParams` and `Missing user entity`.

This is a distinct parser branch from the missing-user probe: the request supplied the user and omitted only `pubKeyCredParams`. It provides evidence for that one malformed-field case and destination.

## Limits

The test uses temporary R8 keep rules for the handler and direct reflection dependencies, development signing, one API 29 device, and the configured private writer only. It does not establish production signing/mappings, other destinations, other malformed-field permutations, other MakeCredential terminals, real authenticator/BLE behavior, or other API/OEM cohorts. No raw private log is retained. T122 remains open.

## Retained artifact hashes

Bundle: `evidence/candidate-3b-t122-makecredential-missing-params-r8-release-api29-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `TEST-Mi-A2-API29.xml` | `7ab964023fbe578a5e702c7cfcbd061ab2999d340e1b9eecff1991ace3ab45fd` |
| `sanitized-observations-api29.txt` | `2db8629501ad7234db0f1532665b24dbf1ecbb7358c5a9eb9c7727c03b96f2da` |
| `sanitized-logcat-api29.txt` | `05d9a2a4597414c30e3a2dbe91c6473061e6e334b0600e4c7c5069928a6e6e46` |
| `Ctap2MakeCredentialMissingParamsReleaseT122ProbeTest.kt` | `b138dab1f7a17bac9c5296ef642d0db90933015e6fd923e722c92101053674c9` |
| `temporary-r8-keep-rules.txt` | `653ef3db2c3d1e2b3ef4cb3fe57c8c93c27b99ede006e368113d13e98621a874` |
| `r8-mapping-excerpt.txt` | `06befec959c57ca2290e389048cce511b220894005ddce981ed11a93b5a47cdb` |
| `device-build-facts.txt` | `4f337fa980dd9190d3758b229054fee53346addc72fb54184f96c6e03a40d3f3` |
