# DestructiveCredentialBatchReader diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt`.
- Source SHA-256: `1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b`.
- Candidate comparison: source matches the frozen candidate path byte-for-byte. Inspected all six Kermit error sites and their query, mapper, callback, and cleanup boundaries.
- Review type: implementer static source trace, not independent acceptance or runtime evidence.

## Source findings

All six Kermit messages are fixed literals. Android and JDBC SQL enumeration failures share a fixed message; unavailable metadata lookup key and invalid-row cases use their own fixed messages; Android and JDBC hydration failures share a fixed message. The caught exceptions are not interpolated. RP ID and expiry scope are DAO/filter inputs only; row contents, credential IDs, metadata tokens, public-key bytes, callback objects, SQL and exception details do not enter the logger expressions. Cancellation is rethrown without a log.

The `onCredentialHydrated` callback runs inside the hydration `try`; a callback-thrown Android/JDBC `SQLException` is converted to the same fixed hydration error/log outcome. This report does not claim that every callback failure type is caught. On a malformed mapped row, the reader logs a fixed invalid-record label, returns a fixed validation error, and its `finally` block erases source rows and any locally owned hydrated credentials not transferred.

## Output evidence and limits

The evidence index includes an API 35 configured-writer matrix for Android/JDBC enumeration and hydration failures, missing lookup key and malformed-row mapping; an Android-hydration SQL output report; and a physical Mi A2/API 29 invalid-row probe. These reports use synthetic data, and assert fixed messages plus absence of markers in their named destinations. A host report separately covers source writer behavior.

The named probes do not establish release/private-file, current/rotated/fallback routing, all exception/callback types, every device/OEM, provider/native retention or all deletion terminals. No credential-row or exception detail appears in these logger expressions; T122 remains open.
