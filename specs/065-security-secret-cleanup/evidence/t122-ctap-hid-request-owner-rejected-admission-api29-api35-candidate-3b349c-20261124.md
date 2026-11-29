# CTAPHID request-owner queue saturation and stale-session admission on API 29 and API 35

## Scope and candidate

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt`, candidate source SHA-256 `6b2e0689ee25518f8d03baeb84a13afe9d98c2c7343e1ce9dd3ddb84589692b8`.
- Test-only probe: `CtapHidRequestOwnerRejectedAdmissionT122ProbeTest`; source SHA-256 `14087651DC0E7BCA8B5E6381855869A2875B08D2175EF382F57C276EB4A4C8B6`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to the probe class, using the frozen candidate source. The temporary instrumentation source is retained in this evidence bundle; no production source was changed.

## Result

Both tests passed on the physical Xiaomi Mi A2 (Android 10/API 29) and the Android 15/API 35 AOSP ATD emulator (2/2 per cohort):

- `queueSaturationReportsBusyAndErasesRejectedOwner` admitted eight suspended requests, then submitted a ninth with a synthetic marker. The test callback received one busy response for the expected generation/channel; the rejected payload and channel were zeroed before return. The eight admitted owners remained intact until cleanup, then were zeroed. The configured private log omitted all markers.
- `staleGenerationIsSilentlyRejectedAndErasedWithoutBusyResponse` submitted a stale generation. The handler and busy callback were not invoked; the payload and channel were zeroed before return, and the configured private log omitted the marker.

The per-test Logcat captures were searched for the synthetic markers and downstream-cancellation label, with no matches. Only sanitized test-runner start/finish lines are retained. The busy callback is a test stub; this does not exercise the production transport's busy response or radio/peer behavior. These are debug/device-test observations, not diagnosticRelease or production-signing evidence. T122 remains open for other emitter/destination gaps and independent semantic review.

## Retained artifacts

Bundle: `evidence/candidate-3b-t122-ctap-hid-owner-rejected-admission-api29-api35-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `CtapHidRequestOwnerRejectedAdmissionT122ProbeTest.kt` | `14087651DC0E7BCA8B5E6381855869A2875B08D2175EF382F57C276EB4A4C8B6` |
| `TEST-Mi-A2-API29.xml` | `DFAF96DC229FC63DE295358506F34940B1158E5F93C7C8BB93F4EF19C130EC6D` |
| `TEST-API35-AOSP.xml` | `A15B773B2FC7E9883F19F5B13413711E291A5C4CAB6804FBBB79DFA9AE7C24CC` |
| `private-output-and-cleanup-assertions-API29.txt` | `08846F40D0E2ED9B20847E3B24B5C59DE240764AD89B53DE1CAE6F8BFA3D1BA2` |
| `private-output-and-cleanup-assertions-API35.txt` | `08846F40D0E2ED9B20847E3B24B5C59DE240764AD89B53DE1CAE6F8BFA3D1BA2` |
| `logcat-API29-sanitized.txt` | `08FC32EA7840F11D3431AF525BC1E8BF7334C09F06401CEB0B25589EA12337B0` |
| `logcat-API35-sanitized.txt` | `781AAA6B6DB9619E833957B4504D9FC318BAB692F47B706E87CFC077EC81558D` |
| `device-build-facts.txt` | `6B0FA45CE90F706C0485CEC1862F81CE6ECF1398D30B6F345AC048312AE43AD5` |
| `command-and-result.txt` | `A4B260D2CFB1AC03FB8E6087B79974C8A496EEFB2B05E7D89738763C19F1BBDD` |
