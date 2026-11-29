# DestructiveCredentialBatchReader enumeration failure — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt`, SHA-256 `1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b`.
- Temporary probe source: `t122-probe-sources-candidate-3b349c-20261123/DestructiveCredentialBatchReaderT122ProbeTest.kt`, SHA-256 `5a1aab149f3a0d45aba120ef612f862ff4de76649d19253f79b64667da3b33a3`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.repository.DestructiveCredentialBatchReaderT122ProbeTest' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. A synthetic DAO enumeration SQLException produced the fixed enumeration warning and a sanitized error result; the synthetic exception marker was absent from captured diagnostics.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.repository.DestructiveCredentialBatchReaderT122ProbeTest.xml`, SHA-256 `357681392a849d9f01b3cc663db37ebe513e3f1106511ff3bce4f39e86a03d05`.
- Scope: host-only evidence for database enumeration failure. Lookup-key unavailability, invalid-row/hydration failures and configured Android diagnostic destinations remain Unverified. The temporary test source was removed from the frozen candidate.
