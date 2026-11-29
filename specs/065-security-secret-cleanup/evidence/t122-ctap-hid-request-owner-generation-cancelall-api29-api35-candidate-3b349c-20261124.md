# CTAPHID request-owner generation and all-request cancellation on API 29 and API 35

## Scope and candidate

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt`, candidate source SHA-256 `6b2e0689ee25518f8d03baeb84a13afe9d98c2c7343e1ce9dd3ddb84589692b8`.
- Test-only probe: `CtapHidRequestOwnerBulkCancellationT122ProbeTest`; source SHA-256 `CC8B6A012AE6C4F45E505A1BFF2A3222EDE6A8591F9E392710A8EB59A617933C`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to the probe class, using the candidate production source. The temporary instrumentation source is retained in this evidence bundle; no production source was changed.

## Result

Both tests passed on the physical Xiaomi Mi A2 (Android 10/API 29) and the Android 15/API 35 AOSP ATD emulator (2/2 per cohort):

- `generationCancellationErasesOnlyItsRequestWithoutLoggingSyntheticValue` suspended one request, invoked `cancelGeneration()` for its generation, and verified its payload and channel were erased. This test uses one generation; it does not exercise a concurrent unrelated generation.
- `cancelAllJoinsAndErasesEveryActiveRequestWithoutLoggingSyntheticValues` suspended two requests in separate generations, invoked `cancelAll()`, and verified both payloads and channel IDs were erased before return.

The test assertions confirmed that configured private output contained neither synthetic marker nor the downstream-cancellation informational label. The per-test Logcat captures were searched for both markers and the label, with no matches; only sanitized test-runner start/finish lines are retained. This is debug/test instrumentation, not diagnosticRelease, production signing, or an OEM-wide claim. T122 remains open for other destinations, queue saturation, stale-session admission, and independent semantic review.

## Retained artifacts

Bundle: `evidence/candidate-3b-t122-ctap-hid-owner-bulk-cancellation-api29-api35-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `CtapHidRequestOwnerBulkCancellationT122ProbeTest.kt` | `CC8B6A012AE6C4F45E505A1BFF2A3222EDE6A8591F9E392710A8EB59A617933C` |
| `TEST-Mi-A2-API29.xml` | `ABECAD825C095032BB589F137A9EC71052067A7D8A6036C2E61A9B6BE75BCE04` |
| `TEST-API35-AOSP.xml` | `0C26C70E41E104041DF2425407F4022924B6303573567F82B3000B287C4F678E` |
| `private-output-assertions-API29.txt` | `3E41034D45D7B7891105AF94D5B8FFCFC270C7909EC44A385629B50C0412BBDC` |
| `private-output-assertions-API35.txt` | `EECA21168D787C0A3AB795216F0B1E7BD45B68AAE060356153310CC0D73042C0` |
| `logcat-API29-sanitized.txt` | `88A3698377753B11196C339FE7D6DBE0267E3ECE72C1AE8060C682114CCA48B6` |
| `logcat-API35-sanitized.txt` | `0C6CF0C2DF905B803446568E97F88B0C8E72B209F6D39D946DD6B731201F6A70` |
| `device-build-facts.txt` | `C87358666100FAC609695F3F73F8FCD8404A8F5E25B18348905661ABF15294A0` |
| `command-and-result.txt` | `339EFB465AC7CBDA608C9524913460BFE65B8D755053FD8487D675E79D461E19` |
