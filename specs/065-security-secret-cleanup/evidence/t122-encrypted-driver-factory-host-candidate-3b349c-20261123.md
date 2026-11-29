# EncryptedDriverFactory integrity failure diagnostic — candidate 3b — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `core/database/src/main/java/com/chimali/core/database/EncryptedDriverFactory.kt`, SHA-256 `9fa562c3a46af21c4a382958024c3147c213d0e4f535e7d9f6448a2c38a7bf93`.
- Exercised candidate test source: `core/database/src/test/java/com/chimali/core/database/EncryptedDriverFactoryTest.kt`, SHA-256 `34609d781d5c6837f813491ae42aad7d07da177c38638e552b351c5c4df9757c`.
- Command: `:core:database:testDebugUnitTest --tests 'com.chimali.core.database.EncryptedDriverFactoryTest.verifyIntegrity diagnostic omits runtime exception class name' --console=plain --no-daemon` (Windows; Gradle 9.6.0; JDK 25).
- Result: 1/1 passed. The test injects `AccountMarkerIllegalStateException` with a synthetic message and captures the source Kermit writer. It confirms the failure diagnostic is nonempty and omits the synthetic exception class name. The test code captures throwable content as well as messages.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.core.database.EncryptedDriverFactoryTest.xml`, SHA-256 `484f0a3be98eec8cab700e72bcf6dd787e3dca231e64dd1fa525d88a651ceb2c`.
- Scope: host-only evidence for the integrity-failure catch path. Configured Android destinations and other database/driver failures remain Unverified. No candidate source changes were made.
