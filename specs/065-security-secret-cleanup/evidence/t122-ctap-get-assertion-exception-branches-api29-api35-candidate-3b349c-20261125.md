# GetAssertion exception diagnostic branches — candidate 3b — 2026-11-25

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Frozen `Ctap2GetAssertionHandler.kt` and `CborCodec.kt` matched the candidate commit before the probe. No production source was changed.
- Invocation: `:feature:fido2:connectedAndroidTest` filtered to `com.chimali.fido2.Ctap2GetAssertionExceptionBranchesT122ProbeTest`.
- Results: 1/1 passed on physical Xiaomi Mi A2/API 29 and 1/1 passed on Android ATD AOSP emulator/API 35.

The test injected synthetic failures from candidate `GetAssertionUseCase.findCandidateSummaries` and checked the response status plus the fixed configured process-Logcat message for each branch:

| Injected failure | CTAP status | Fixed observed message |
|---|---:|---|
| `InvalidFormatException` | `0x12` | `GetAssertion failed with a FIDO2 error` |
| `InvalidParameter` | `0x12` | `GetAssertion rejected an invalid parameter` |
| Other `Fido2Exception` (`UserVerificationException`) | `0x17` | `GetAssertion failed with a FIDO2 error` |
| `IOException` | `0x7f` | `GetAssertion failed with an I/O error` |
| `IllegalArgumentException` | `0x7f` | `GetAssertion rejected an invalid argument` |
| `IllegalStateException` | `0x7f` | `GetAssertion encountered an invalid state` |

Each case asserted that the fixed diagnostic was emitted and that the synthetic exception-detail and RP markers were absent from process Logcat. Sanitized excerpts retain only the six fixed error messages. The test input and failures are synthetic; this does not demonstrate actual credential ceremonies or real I/O/provider failures.

Scope limits: this is a debug/device-test APK and configured process-Logcat observation only. It does not verify the configured private file, non-debuggable or R8 behavior, crash rotation/fallback, production signing, real Bluetooth, other OEMs, or all 18 logger call sites. T122 remains open pending destination/emitter reconciliation and independent semantic review.

Artifacts are in `candidate-3b-t122-get-assertion-exception-branches-api29-api35-20261125/`: retained probe source, per-device JUnit XML, sanitized Logcat excerpts and device/build facts.
