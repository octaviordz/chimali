# GetAssertion invalid allow-list diagnosticRelease destination probe — candidate 3b — 2026-11-25

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source was unchanged. `ChimaliApplication` initialized the Koin graph and `Fido2Initializer`; the probe resolved the real candidate handler from Koin.
- Invocation: `:app:connectedDiagnosticReleaseAndroidTest` filtered to `GetAssertionReleaseInvalidFormatT122ProbeTest`.
- Results: 1/1 passed on physical Xiaomi Mi A2/API 29 and 1/1 passed on Android ATD AOSP emulator/API 35.

The test submitted a valid CBOR map containing a synthetic RP identifier and a numeric value where GetAssertion requires an allow-list array. The handler rejected the request before credential lookup. The fixed `GetAssertion failed with a FIDO2 error` diagnostic appeared in the appended app-private writer output; the synthetic RP marker was absent. Process-filtered Logcat had no matching target diagnostic, and the marker was absent there as well. Only a sanitized assertion summary was retained; the raw app-private log was not exported.

The target was non-debuggable, release-derived, R8-minified and resource-shrunk, and used development signing. A temporary diagnostic-only keep rule preserved `Ctap2GetAssertionHandler` for test invocation across R8; the original rule file was restored and the temporary test removed after capture. This does not establish exact production R8 mapping/signing, actual ceremony behavior, other exception branches, rotation/fallback, additional OEMs or all 18 logger calls. The separate malformed-request release probe covers an invalid-parameter diagnostic, and the debug-device probe covers six exception-to-status branches. T122 remains open for remaining source/destination reconciliation and independent semantic review.

Artifacts are in `candidate-3b-t122-get-assertion-invalid-format-private-api29-api35-20261125/`: retained probe source, per-device JUnit XML, sanitized runner summaries, device/build facts, R8 mapping excerpt and temporary-rule note.
