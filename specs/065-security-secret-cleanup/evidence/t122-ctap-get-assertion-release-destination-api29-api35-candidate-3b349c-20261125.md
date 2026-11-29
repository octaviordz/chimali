# GetAssertion diagnosticRelease destination probe — candidate 3b — 2026-11-25

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate production source was unchanged. `ChimaliApplication` initialized the real Koin graph and `Fido2Initializer`; the probe resolved the candidate `Ctap2GetAssertionHandler` from that graph.
- Invocation: `:app:connectedDiagnosticReleaseAndroidTest` filtered to `GetAssertionReleaseDestinationT122ProbeTest`.
- Results: 1/1 passed on physical Xiaomi Mi A2/API 29 and 1/1 passed on Android ATD AOSP emulator/API 35.

The test sent an empty CBOR map with trailing synthetic marker bytes. The candidate decoder rejected the malformed request, and the configured app-private writer recorded the fixed `GetAssertion rejected an invalid parameter` diagnostic. The test read only the appended portion of the app-private file and asserted that the marker was absent. It also compared process-filtered Logcat counts before and after the call; the target app emitted no matching diagnostic there. The retained sanitized runner excerpts report the fixed private-file observation, marker absence and zero Logcat delta; raw app-private log contents were not exported.

The target was non-debuggable, release-derived, R8-minified and resource-shrunk, and used development signing. A temporary diagnostic-only keep rule preserved `Ctap2GetAssertionHandler` for test invocation across R8; the original rule file was restored and the temporary test source removed after capture. Thus this establishes release-derived private-file routing for this synthetic parse-error branch, but not the exact production R8 mapping, signing, real ceremony, other exception branches, rotation/fallback, additional OEMs or all 18 logger calls. The separate debug-device probe covers status mapping for six injected exception types. T122 remains open for remaining emitters/destinations and independent semantic review.

Artifacts are in `candidate-3b-t122-get-assertion-release-destination-api29-api35-20261125/`: retained test source, per-device JUnit XML, sanitized runner excerpts, device/build facts, R8 mapping excerpt and temporary-rule note.
