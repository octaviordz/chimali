# T168 MainActivity foreground-owner lifecycle validation

Date: 2026-12-02

## Provenance and scope

This test ran from the dirty implementation worktree `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, based on `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`. It is not candidate-bound evidence for `b8859f87` or a production release.

## Behavior and results

`MainActivityForegroundSessionInstrumentedTest` launched the real `MainActivity` with a synthetic recording `MasterSeedProvider` loaded into Koin, moved the Activity to `Lifecycle.State.CREATED`, and asserted that `onStop()` requested exactly one cancellation of `MasterSeedOwnerKind.FOREGROUND` without calling `clearSession()`.

- Physical Xiaomi Mi A2 / Android 10 / API 29: 1 test passed, 0 failures/errors/skips.
- AOSP ATD / Android 15 / API 35: 1 test passed, 0 failures/errors/skips.
- KtLint and Detekt passed on the final source.
- Package checks after each run found neither `com.chimali.shrunk` nor `com.chimali.shrunk.test` installed.

Exact invocation for each device:

    .\gradlew.bat :app:connectedAndroidTest -PchimaliTestBuildType=shrunkDebug -P 'android.testInstrumentationRunnerArguments.class=com.chimali.security.MainActivityForegroundSessionInstrumentedTest' --no-configuration-cache

## Source and APK identities

- `app/src/androidTest/kotlin/com/chimali/security/MainActivityForegroundSessionInstrumentedTest.kt`: SHA-256 `1B8FC618FC763A658F292CE9CF068E7AEAC16D6DE3622420AC053A3E585DCAFA`.
- `app/src/main/kotlin/com/chimali/MainActivity.kt`: SHA-256 `62059B98D1B86964D582004252C348FAE220F7E60DCA742E5296E8241A05AC9E`.
- `app-shrunkDebug.apk`: 110,835,136 bytes, SHA-256 `551F68D26FE64A0943EB50DB3582463F005941CCD897FADB682B06CC4F119A71`.
- `app-shrunkDebug-androidTest.apk`: 4,644,760 bytes, SHA-256 `4DD278AC39E8DBB1BBC90023151F272AA27CB40AAD1D3FA409AE569E1EA9EA7D`.
- The two device JUnit reports and exact Gradle transcripts are stored alongside this record.

## Limits

The result verifies that Activity stop invokes the foreground-owner cancellation callback in the `shrunkDebug` test setup. It does not establish production signing or Play delivery, real owner cancellation during a UI reveal/import ceremony, complete Compose/IME cleanup, or provider/heap/storage erasure. Those remain Unverified; T168 stays open.
