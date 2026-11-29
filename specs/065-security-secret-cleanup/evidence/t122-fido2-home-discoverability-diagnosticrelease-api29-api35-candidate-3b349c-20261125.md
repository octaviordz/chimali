# T122 Fido2HomeScreen release-derived configured-writer probe — candidate 3b

- Frozen candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / a09d615a0386bf9ac4aef64b3356173d00e0774.
- Variant: non-debuggable, R8-minified/resource-shrunk diagnosticRelease, development-signed, isolated .diagnosticrelease package.
- Probe: Fido2HomeDiscoverabilityReleaseProbeTest.helperWritesFixedDiagnosticToPrivateFileWithoutLogcatOrExceptionText; the test invokes the exact candidate logDiscoverabilityLaunchFailure helper reflectively with a synthetic marker-bearing SecurityException.
- Results: 1/1 passed on the physical Mi A2 / Android 10 / API 29 and 1/1 on the AOSP Android 15 / API 35 emulator. Both runs asserted the fixed diagnostic in private storage, no marker in private storage, and no fixed diagnostic or marker in process-filtered Logcat.
- Cleanup: the diagnostic target and instrumentation packages were absent from both cohorts after the run; com.chimali was not targeted. Temporary probe source and keep rule were removed from the candidate checkout, which is clean.

## Scope and limits

The R8 test seam temporarily kept Fido2HomeScreenKt methods callable for reflection. This is a release-derived configured-writer observation for the exact helper, not proof of unmodified production R8 mapping or production signing. The system ActivityResultLauncher failure was not induced; no discoverability prompt or Bluetooth behavior was exercised. Rotation/fallback and additional OEM behavior remain unverified.

The exact temporary source, result XMLs, sanitized process-log excerpts, build facts and R8 keep seam are retained in candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/.

## Artifact hashes

- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/build-and-test-facts.txt` — SHA-256 `B7C65817EAC85FEE566334B1779E814373A022675E8525DE5A2B11A7AEFCD0A8`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/device-facts.txt` — SHA-256 `9F537CEBE2874060BE772777074767170440730DE6A9EAC629AB1C86532923B6`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/probe-source.kt` — SHA-256 `D445DF723B8B3B091BE6258602590E022169489F31440229FE87118070CD03A7`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/sanitized-logcat-excerpts.txt` — SHA-256 `5E2BF9D4C1D4B98EC34C4A65F8AA2C53BF2485E79B0FFF1DFFBEC75EC3161724`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/temporary-r8-probe-seam.txt` — SHA-256 `806DE54D555735219C22B47B2302E7984D0F9D106D20C74E459C82DE3F78967D`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/TEST-AOSP-API35-emulator.xml` — SHA-256 `E37D54C93948AE8DF3FE2FA8D480DEF0A79A4C77170109EAB79756C59EF8B7A5`.
- `evidence/candidate-3b-t122-fido2-home-discoverability-release-api29-api35-20261125/TEST-Mi-A2-API29.xml` — SHA-256 `6A6D68C96A420C9D78B21F7F3B6DAAB8FDF640E56BA265B0E0E7A4A6FA7F5A16`.
