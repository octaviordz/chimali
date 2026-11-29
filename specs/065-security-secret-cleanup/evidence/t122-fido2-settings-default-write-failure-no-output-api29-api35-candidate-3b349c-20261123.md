# FIDO2 settings default-count DataStore write failure — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Production source: feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt; SHA-256 FB2672C1A31D3C980FECB2E049F4C9A279D8210FCDF5273D7487BA5DA25BFBE7.
- Temporary instrumentation source SHA-256: 8BB6A3DE140F07759B7A84DBD9A8B7BC239F96DC4496D06E09B0C80435C7D560.

## Procedure and result

The test injected an empty synthetic cached legacy preference object so legacy lookup reported no configured count. An in-memory DataStore returned maxCredentialCount=0 and threw a synthetic IOException when the repository attempted to persist its default count. The original exception propagated unchanged. Assertions confirmed the marker and legacy-open fallback warning were absent from the configured private writer and process Logcat, and the successfully opened synthetic preference object remained cached. The test passed 1/1 on both cohorts.

| Cohort | JUnit XML SHA-256 | Sanitized test-process lifecycle SHA-256 | Device facts SHA-256 |
|---|---|---|---|
| Physical Xiaomi Mi A2, Android 10/API 29 | CAECDE67D8FA58A7203F456D9E25E260E4FBDB2DCED7A7D1974A700BDAA2926A | 09BB05118D3DDA261B3315037ACC85B867B16D749B0DA44E399DFE44483FA5D4 | C0F5C3AEAF209D8D6475B2330F9AC8CEA8891F3A89D2986B16F94F9BD91F7346 |
| API 35 AOSP Android ATD x86_64 emulator | AC22BB04B35ED8904F03F243E582E57F4C39914BAF7A6700B277B8EA5A344C1B | E5B67DAAEE7DC7AED683506299353595AA220B0062CC6FC444D546F5A08857CC | 1FD6257153C8B69BB8F690782DCD3B6E0D51000A0E566DE56D997C1B8F1F755E |

## Scope limits

Direct field injection bypasses encrypted-preferences construction; this only establishes the repository's initial-snapshot default-write exception propagation and absence of logger output on these two cohorts. It does not cover downstream callers of the propagated failure, normal provider behavior, release routing or other destinations. No product source changed. T122 remains open.

Supporting artifacts are in candidate-3b-t122-fido2-default-write-failure-api29-api35-20261123. The temporary test source was removed from the product source tree after the runs.