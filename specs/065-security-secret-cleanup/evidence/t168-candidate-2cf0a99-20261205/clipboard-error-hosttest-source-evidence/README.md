# T168 clipboard error sanitization host test

- Candidate commit: `27dca3841749a422f4769d21eec5a41dddd1cb82`
- Candidate tree: `ca31dbd2431f3a9a5c7c860d2091c94ce59840bc`
- Usage row: `U-CLIP-ERROR-001` (`ClipboardError` fixed-message and cause-discarding outcomes)
- Source: `core/common/src/commonMain/kotlin/com/chimali/core/clipboard/ClipboardError.kt`, SHA-256 `2ab3f35db9d0c1d9218d42a6415445a42d4947ade4452a9da7ccc7d42fe08433`
- Test: `core/common/src/commonTest/kotlin/com/chimali/core/clipboard/ClipboardErrorTest.kt`, SHA-256 `278cfec7127728e88f501bc8d9e20cd8dcce1016f9398c269d531053b7c6feed`
- Run: `:core:common:testAndroidHostTest --no-configuration-cache`
- Result: `ClipboardErrorTest` — 1 test, 0 failures, 0 errors, 0 skips.
- Report: `ClipboardErrorTest.xml`, SHA-256 `aedcb4bb15538e5a8f7c7ee32d77044471e33adc40c5b5c17fd2467880436404`.

The test supplies a synthetic sensitive marker and a throwable carrying the same marker to all error types. It asserts fixed user-safe messages, null causes, and absence of the marker and platform exception type from `toString()`. It covers unavailable service, rejected copy admission, copy failure, clear failure, and platform failure.

This is a common host unit test. It does not establish Android runtime behavior, production R8/signing, hosted integration, or OS clipboard retention. The reviewed e3 candidate and its completed response remain unchanged; this evidence is for the next refreshed candidate. Do not carry this test's result back to candidate e3.
