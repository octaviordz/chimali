# T122 HMAC secret diagnostic host probe — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt`, SHA-256 `c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982`.
- Temporary host probe source retained at `t122-probe-sources-candidate-3b349c-20261123/HmacSecretProcessorT122ProbeTest.kt`, SHA-256 `afe9e720f4e7162e6293fcd1d0bbea41cead31fc19dd1ac52194c59cfe664e4d`.
- Command: `:feature:fido2:testAndroidHostTest --tests 'com.chimali.fido2.data.crypto.HmacSecretProcessorT122ProbeTest'`.
- Environment: Windows; Gradle 9.6.0; JDK 25; JVM host. Temporary test-only source was removed after the run; the candidate worktree is clean at the frozen commit.
- Result: 1 test passed, 0 failures/errors/skips. Successful processing of a synthetic credential ID, root key and 32-byte salt emitted the fixed message `hmac-secret: computed output (32 bytes)`. Captured diagnostics omitted the credential ID, root-key hex, salt hex/Base64, derived-output hex/Base64 and any throwable.
- Retained XML: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorT122ProbeTest.xml`, SHA-256 `e68bc1e96b349a3e1f5a8ac92a6cae368fdd11001ff3b56f71ba4d938127b62e`.
- Disposition: Host-only, limited. The candidate successful-output-length diagnostic is covered through an in-memory Kermit writer. Production Android destinations and other hmac-secret failure branches remain Unverified; T122 remains open.
