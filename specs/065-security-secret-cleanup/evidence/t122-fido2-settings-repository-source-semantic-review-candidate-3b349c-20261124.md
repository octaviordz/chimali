# Fido2SettingsRepositoryImpl diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt`.
- Source SHA-256: `fb2672c1a31d3c980fecb2e049f4c9a279d8210fcdf5273d7487ba5da25bfbe7`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all six Kermit logger lines and their error/migration branches.
- Review type: implementer static source trace, not independent acceptance or runtime evidence.

## Source findings

Both successful legacy-count migration INFO messages are fixed literals. They name the `max_credential_count` setting and migration state but do not emit the stored count, transport preference, timestamp, or user data. Three legacy encrypted-preference catches (`GeneralSecurityException`, `IOException`, and `SecurityException`) use the same fixed failure label; the caught exception is not serialized. A DataStore transport-preference write catches `IOException` and emits one fixed warning without the transport mode/code, timestamp, or cause. `CancellationException` is rethrown and does not reach the diagnostic. No logger call interpolates preferences, keys, provider data, or exception details.

The first DataStore read in `getMaxCredentialCount()` is outside the legacy-read catch boundary and can propagate an `IOException` without this repository's warning; the API 29/API 35 no-output report covers that named branch. This source trace makes no claim about downstream exception reporting by callers or platform services.

## Corroborating evidence and limits

The evidence index contains API 29/API 35 configured-output probes for the legacy encrypted-preference error classes, DataStore transport-write failure, migration-write failure, encrypted-preference key loss, and default-write failure/no-output branches. A diagnosticRelease API 35 migration-write run verifies only private-file routing for that named branch and used temporary test-only R8 seams. These probes do not show that all repository branches use the same production mapping or destination.

The reviewer should specifically decide whether the fixed successful-migration labels disclose acceptable bounded configuration state under project policy, and assess the limits of test-only release seams. Other branches, exact production signing/mappings, release rotation/fallback, provider/native effects and OEM behavior remain unverified. No sensitive value or exception detail was found in these logger expressions; T122 remains open.
