# CredentialRepositoryReadOperations diagnostic source review — candidate 3b

## Scope and method

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt`, SHA-256 `d4f240225514dd089943e1576431b54f824eae9a566f720b21e011d489d2553b`.
- Worktree source matches the candidate path byte-for-byte. Inspected all 11 `Logger` lines and their surrounding control flow, and traced all seven `loadCredentialRowsOrNull` callers.
- This is implementer-side source inspection, not independent acceptance, runtime evidence, or a release build result.

## Source findings

All 11 logger lines emit fixed text. Six direct SQL-failure sites use fixed literals for credential-ID read, paged read, RP-paged read, RP full-credential read, RP summary read, and RP count. Four warning sites use fixed literals for malformed credential metadata (two paged-mapper call sites), malformed summary-query input, and malformed summary data. The remaining logger line is the shared SQL row-acquisition helper; all seven callers supply fixed source literals for RP ID, user ID, all credentials, search, recently unused, UV-required, or expired credential reads.

Neither the direct messages nor the helper arguments interpolate `credentialId`, `rpId.value`, `userId`, search text, row contents, exception message/cause, SQL text, or the number of rows. DAO calls use identifiers and query values as inputs, but these values are not forwarded to Chimali's logger expressions. The caught SQL failures retain their existing null/empty/error fallbacks; malformed-row warnings disclose no rejected field or parsing detail. There is no direct `android.util.Log` or `System.err` sink in this source file.

## Corroborating output evidence

- `evidence/t122-credential-read-configured-api29-api35-candidate-3b349c-20261123.md` exercises credential-ID and RP full-read SQL failures through the configured debug/test private writer and process Logcat on physical Mi A2/API 29 and API 35 AOSP emulator. It reports synthetic encoded-ID/RP markers absent in those selected outputs.
- `evidence/t122-credential-read-expansion-sql-fallbacks-configured-api29-api35-candidate-3b349c-20261123.md` covers selected additional SQL fallback branches.
- `evidence/t122-credential-read-malformed-row-warnings-configured-api29-api35-candidate-3b349c-20261123.md` covers the fixed malformed-metadata and summary-validation warning lines on those cohorts and reports synthetic query/credential markers and exception details absent from the selected configured outputs.
- The source register `evidence/diagnostic-emitter-dispositions-candidate-3b349c-20261123.md` lists this source as 11/11 logger lines with configured API 29/API 35 debug/test observations.

The Android `SQLiteLog` excerpts are a separate framework destination. Selected API 29 output shows generic missing-table messages; selected API 35 output includes truncated static query text with a bound `?`, and the cited excerpt contains no bound value. These samples do not establish absence of every sensitive or encoded marker form across all query shapes or Android/OEM versions. The source trace is consistent with the selected configured-writer observations but does not establish every runtime branch or destination.

## Limits and review questions

Release/R8 routing, production signing/mappings, current/rotated private files and fallback for this source, every DAO/provider failure, full Android/OEM platform-log behavior, all encoded forms in system SQLite logs, downstream retention, and iOS/native behavior remain unverified. The independent reviewer should assess whether the separate `SQLiteLog` excerpts and selected debug/test probes support the disposition register's stated boundaries. No production defect was identified in the logger expressions in this static pass; this does not close T122.
