# T122 MakeCredential successful registration, release/R8, API 29

## Scope and candidate

This probe completed the candidate-bound `Ctap2MakeCredentialHandler` successful registration terminal with a synthetic UI event and self-attested result. The request, credential, result and markers were synthetic; no authenticator, database or Bluetooth peer was involved.

- Candidate commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate handler SHA-256: `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0`.
- Target: `com.chimali.diagnosticrelease`, non-debuggable `diagnosticRelease`, R8-minified/resource-shrunk, development-signed; not production delivery.
- Device: physical Xiaomi Mi A2, Android 10/API 29, MIUI V11.0.28.0.QDIMIXM.
- Test: `Ctap2MakeCredentialSuccessReleaseT122ProbeTest#successfulRegistrationUsesConfiguredReleaseWriterWithoutSensitiveValues`.

## Result

The final run passed 1/1 in 0.066 seconds. The handler returned CTAP status `0x00` with non-empty encoded attestation bytes; user-interaction completion and ceremony-lock release assertions passed. The configured private writer recorded the bounded info-level algorithm-negotiation line and omitted synthetic RP, user, display-name and credential markers.

The release-configured private writer did **not** contain `MakeCredential response ready payloadLen=`, which the source emits at debug level. The passing probe confirms this debug-level success record is suppressed in this release-derived configuration while the info-level record is present. No raw private log or unsanitized Logcat is retained.

## Limits and harness history

The test used temporary R8 keep rules for the handler and model/companion methods exercised from the instrumentation APK. The retained classes are not fully obfuscated; this is not evidence of production mappings. The app was development-signed. Only the configured private writer and one physical API 29 cohort were exercised. Direct sinks, crash-log rotation/fallback, other MakeCredential terminal paths, production signing, real authenticator/BLE behavior and other API/OEM cohorts are outside scope. T122 remains open.

Two harness failures are retained. Attempt 1 stopped before handler invocation because `CredentialId.Companion.fromByteArray` was not preserved. Attempt 2 reached the successful CTAP response and cleanup assertions but failed an over-strong expectation that release output contain a debug-level line. After adding companion keeps and correcting that expectation, the final run passed. These are harness corrections, not product failures; see `harness-retry-history.txt` and the two retained failed XML reports in the bundle.

## Retained artifact hashes

Bundle: `evidence/candidate-3b-t122-makecredential-success-r8-release-api29-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `TEST-Mi-A2-API29.xml` | `93b23d79a29bb8d6c69e399a3f0168ba42d7f24b7444020d2fe43a0a247b2ae7` |
| `sanitized-observations-api29.txt` | `d92267145a66c2473682652ad6b211518eb9b9eadf5e1c3da70bed2a0f53d643` |
| `Ctap2MakeCredentialSuccessReleaseT122ProbeTest.kt` | `583ced903806e652eeb46991bc2c3caa138603c3b57052e8c383e5f446b7032d` |
| `temporary-r8-keep-rules.txt` | `38ea350df3e8b2d7dc40350aa34410e9ff4cdc7cf27b250b3adcefa7e5e5ce4b` |
| `r8-mapping-excerpt.txt` | `fcae9c5f750f4dd50553fa98afa25ee3ae1da2c7c12c6e74c51dec9d902d9128` |
| `device-build-facts.txt` | `f025307e9631a70ec53cdf9fa54d2550e1852dbf4b4617abcaf756f93204e242` |
| `harness-retry-history.txt` | `9038becda270ac0300ebe21000f7cc9823f6458605ce0be587542194618f6543` |
| `first-harness-attempt-TEST-Mi-A2-API29.xml` | `1b3e04a7e3a450a6648aa1008894c1f0a13b19404a579446942b1a47d2798589` |
| `second-harness-attempt-TEST-Mi-A2-API29.xml` | `f2e3cd8d78c0d79da80aa092d69a9eaae37fc1909af97c9b70408bbc1bf6843e` |
