# CredentialRepositoryReadOperations diagnostic evidence — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt`, SHA-256 `d4f240225514dd089943e1576431b54f824eae9a566f720b21e011d489d2553b`.
- Exercised test source: `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImplTest.kt`, SHA-256 `5156ee70379b699cedc354f654e355e6834f95a1ad2f60fd2c50268166f18220`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: nested test suite passed 45/45. Its seven parameterized source-specific cases cover RP read, user-ID read, credential search, projection, event, summary query, and RP save failures. Captured diagnostics and returned errors omit a synthetic private marker; returned error cause is absent. Additional read-path tests cover malformed metadata, mapper SQL failure and malformed summary behavior.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml`, SHA-256 `8d8f45fabde7d5d5fc9c101a23e8d0399300bbdf6f680dddefcbc093d381a9e5`.
- Scope: host-only outcome evidence for these repository call paths. Configured Android diagnostics destinations, DAO/provider retention, and untested read outcomes remain Unverified.
