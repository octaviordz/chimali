# T122 BuildVariant diagnostic host probe — 2026-11-23

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate source: `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt`, SHA-256 `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371`.
- Probe source: `core/common/src/androidHostTest/kotlin/com/chimali/core/common/BuildVariantPrivacyTest.kt`.
- Command: `:core:common:testAndroidHostTest --tests 'com.chimali.core.common.BuildVariantPrivacyTest'`.
- Environment: frozen-candidate worktree on Windows; Gradle 9.6.0; host JVM test. No Android device or installed package was used.
- Result: 1 test passed, 0 failures/errors/skips. The test exercises `ClassNotFoundException`, `NoSuchMethodException`, `IllegalAccessException` and `InvocationTargetException` paths. It asserts that the synthetic exception detail and invocation marker are absent from captured messages and that no throwable is attached.
- Retained report: `candidate-3b-t122-host-results-20261123/TEST-com.chimali.core.common.BuildVariantPrivacyTest.xml`, SHA-256 `6CBB54926BA94EFE3340AEDFFBE15156DC1AA590825ABB77503259FD33F45A2B`.
- Disposition: Host-only, limited. The test replaces Kermit writers with an in-memory capture and does not establish output from the configured Android destination or behavior on-device. Runtime Android destination remains Unverified; T122 remains open.
