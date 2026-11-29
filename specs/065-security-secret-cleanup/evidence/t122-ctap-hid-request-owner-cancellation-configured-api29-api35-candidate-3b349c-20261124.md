# CTAPHID request-owner downstream cancellation diagnostic on API 29 and API 35

## Scope and candidate

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production emitter: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt`; candidate source SHA-256 `6b2e0689ee25518f8d03baeb84a13afe9d98c2c7343e1ce9dd3ddb84589692b8`.
- Test-only probe: `CtapHidRequestOwnerCancellationT122ProbeTest#downstreamCancellationUsesFixedDiagnosticAndErasesRequest`; source SHA-256 `92861af9bb84e32435750f540f4db07ae936773cbb538e831694c0766a725a5b`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to the probe class, with the frozen candidate product source. The temporary instrumentation source is retained in the evidence bundle; no production source was changed.

## Result

The test passed 1/1 on the physical Xiaomi Mi A2 (Android 10/API 29) and 1/1 on the Android 15/API 35 AOSP ATD emulator. A synthetic `CancellationException` was thrown by the request handler while the request child job itself remained active. The initialized `Fido2Initializer` writers emitted the fixed `Discarded request after its wallet owner was fenced` message to the private crash log and process Logcat. The test asserted that the unique exception marker was absent from the private log and that both request payload and channel bytes were zeroed after completion.

This adds coverage for a downstream cancellation exception, not cancellation of the coroutine job itself. It does not cover cancellation by `cancel()`, `cancelGeneration()` or `cancelAll()`, queue saturation, stale-session admission, R8/diagnosticRelease routing, rotation/fallback, production signing, or additional OEM behavior. The retained sanitized Logcat excerpts contain only the fixed application message; test XML records the per-cohort pass.

## Retained artifacts

Bundle: `evidence/candidate-3b-t122-ctap-hid-owner-cancellation-api29-api35-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `CtapHidRequestOwnerCancellationT122ProbeTest.kt` | `92861AF9BB84E32435750F540F4DB07AE936773CBB538E831694C0766A725A5B` |
| `TEST-Mi-A2-API29.xml` | `ECB257F20B6CE895CEE627C44DED4F5526D0E91DB50EBC90181901606C5951E2` |
| `TEST-API35-AOSP.xml` | `A1D5A1698A73109A34D8D1C8300A796813BB8743D22243A40444855CAEA9F084` |
| `configured-logcat-API29-sanitized.txt` | `7CCE17FAC8892B55A0685EF2ABA7B40CA5743E4064C7EB3307BEEE83FEC7F7D1` |
| `configured-logcat-API35-sanitized.txt` | `DCE11F1219209C1455748A591AA8A919315B5225EC1B1CF3793396B4B353649B` |
| `device-build-facts.txt` | `A9EE7B578E0FA8DDB928A320B6AD808DB7E3C7DDC03757C99D744E2E83179CA6` |
| `command-and-result.txt` | `C07AF409563BAA00F579D43E3D9E69AAD3C764F4E4CC7E20B773327453D7332E` |

T122 remains open.
