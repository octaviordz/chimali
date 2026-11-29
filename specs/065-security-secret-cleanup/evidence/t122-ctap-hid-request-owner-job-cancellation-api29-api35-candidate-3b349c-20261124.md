# CTAPHID request-owner job cancellation on API 29 and API 35

## Scope and candidate

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt`, candidate source SHA-256 `6b2e0689ee25518f8d03baeb84a13afe9d98c2c7343e1ce9dd3ddb84589692b8`.
- Test-only probe: `CtapHidRequestOwnerJobCancellationT122ProbeTest#requestJobCancellationErasesRequestWithoutLoggingSyntheticValue`; source SHA-256 `9969C9EFA6BC339F55FE8B2D0877AEF94177783DF309B91AED6C5BFFC4FC119B`.
- Procedure: `:feature:fido2:connectedAndroidTest` filtered to the probe class, with candidate production source. The temporary instrumentation source is retained in the evidence bundle; no production source was changed.

## Result

The test passed 1/1 on the physical Xiaomi Mi A2 (Android 10/API 29) and 1/1 on the Android 15/API 35 AOSP ATD emulator. It admitted a request whose handler suspended, then called `cancel(channelId, generation)` to cancel that request job. Both payload and channel bytes were zeroed synchronously. The test asserted that the configured private log contained neither the synthetic marker nor the downstream-cancellation label. The captured per-test Logcat was searched for both values; neither appeared. Only sanitized test-runner start/finish lines are retained.

This is distinct from the prior downstream `CancellationException` probe: because this request job is already cancelled, `ensureActive()` prevents the informational cancellation log from being emitted. This tests only per-channel job cancellation. `cancelGeneration()`, `cancelAll()` as the cancellation trigger, queue saturation, stale-session admission, release routing, rotation/fallback, production signing and additional OEM behavior remain unverified. T122 remains open.

## Retained artifacts

Bundle: `evidence/candidate-3b-t122-ctap-hid-owner-job-cancellation-api29-api35-20261124/`.

| Artifact | SHA-256 |
|---|---|
| `CtapHidRequestOwnerJobCancellationT122ProbeTest.kt` | `9969C9EFA6BC339F55FE8B2D0877AEF94177783DF309B91AED6C5BFFC4FC119B` |
| `TEST-Mi-A2-API29.xml` | `96E0FB2EA988ADF6306E2EA59AFB9D73B77B5DCB3AE8814678C71CA9E07F457B` |
| `TEST-API35-AOSP.xml` | `8E4AE4F01A7D8D77B290D1B268FC14743FB62F47BF43453C48F905D34C86AA04` |
| `private-output-assertions-API29.txt` | `09B02A68249CBF53EF9EBA902E0F737354AF077A133400058D36F4A42F6009EF` |
| `private-output-assertions-API35.txt` | `09B02A68249CBF53EF9EBA902E0F737354AF077A133400058D36F4A42F6009EF` |
| `logcat-API29-sanitized.txt` | `1C3D9DB1A0E96AE493D813147F666E89A2DFDDC7DF68E09AB4358BEEAC52B696` |
| `logcat-API35-sanitized.txt` | `6A4540BC7C000160653C14676AB2C82F180022F3428E6D84193602B577CAA5DA` |
| `device-build-facts.txt` | `23D8299FF3C06929351345B52928AD3D22CF775FBCA5069B6F192D014C207BAE` |
| `command-and-result.txt` | `52B301293627E2A7DD8FFCEAD884A21393763184E0BC821D60BA6A325C22A4F9` |
