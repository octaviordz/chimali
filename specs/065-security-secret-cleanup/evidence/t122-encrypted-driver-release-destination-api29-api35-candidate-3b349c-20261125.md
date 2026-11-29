# EncryptedDriverFactory diagnosticRelease destination probe — candidate 3b — 2026-11-25

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate `EncryptedDriverFactory.kt` source matched the frozen commit. `ChimaliApplication` initialized Koin and `Fido2Initializer`; the probe resolved the real factory from Koin.
- Invocation: `:app:connectedDiagnosticReleaseAndroidTest` filtered to `EncryptedDriverFactoryReleaseDestinationT122ProbeTest`.
- Results: 1/1 passed on physical Xiaomi Mi A2/API 29 and 1/1 passed on Android ATD AOSP emulator/API 35.

The test created a uniquely named synthetic app-private database file containing a marker, called the candidate factory's integrity check, and verified that it returned `false`. The fixed `Database integrity check failed` warning appeared in the appended configured private-log output; the file marker was absent. Process-filtered Logcat showed no matching target diagnostic and no marker. The test removed the synthetic file and possible SQLite sidecars in its `finally` block. Only sanitized assertion summaries were retained, not the app-private log contents.

The exact failure cause was not identified: the check may stop at provider/session setup before SQLite opens the synthetic file, or fail during database access. Therefore this evidence establishes the fixed diagnostic's private-file routing for a controlled integrity-check failure, not a SQLite corruption exception or database-open path. The target was non-debuggable, release-derived, R8-minified and resource-shrunk, with development signing. A temporary diagnostic-only keep rule preserved `EncryptedDriverFactory` for test invocation across R8; the original rule file was restored and the temporary source removed. Exact production R8 mapping/signing, other driver failures, rotation/fallback, additional OEMs and independent semantic acceptance remain unverified. T122 remains open.

Artifacts are in `candidate-3b-t122-encrypted-driver-release-destination-api29-api35-20261125/`: retained probe source, per-device JUnit XML, sanitized runner summaries, build/device facts, R8 mapping excerpt and temporary-rule note.
