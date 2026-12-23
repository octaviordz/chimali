# T260 release-target Android test-source compile

**Compile transcript timestamps:** 2026-12-19 15:35:27–15:35:59 UTC (file creation/last-write times).

This additive compile-only evidence is bound to candidate `d882912acb6f17c1087a077d70295b99257259bc`, tree `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`, parent `db78f38c470f980d2fb9a05aa513238a7538cb5b`, and test source `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt` (Git blob `854501bc6cd513473623a7c116e4781c689eeedd`; SHA-256 `e3f5759d5643385de15b3459e24d50314f865f123bcc235d48b2894f5eb7476f`). The isolated candidate checkout is `D:\octav\source\repos\.worktrees\chimali\t260-run-d882`; post-compile `git status --porcelain=v1` is empty.

## Run

Command:

```powershell
.\gradlew.bat --offline --no-daemon --no-configuration-cache --console=plain -PchimaliTestBuildType=release :app:compileReleaseAndroidTestKotlin
```

The run used Gradle 9.6.0, JetBrains Runtime 21.0.10+1-b1163.105, AGP 9.5.1, Kotlin 2.3.21, Android compile SDK 37, and installed Android build-tools 37.0.0. It used isolated `GRADLE_USER_HOME=D:\octav\source\repos\.worktrees\chimali\t260-gradle-home` and offline read-only dependency cache `GRADLE_RO_DEP_CACHE=D:\packages\gradle\caches`.

Result: **BUILD SUCCESSFUL**, exit code 0; Gradle reported 156 actionable tasks, 33 executed and 123 up-to-date. The full output is `compile-release-androidtest.txt`; toolchain output and the candidate-bound run metadata are retained alongside it. Previous exact-candidate compile outputs existed in the checkout, so this is not a clean-cache build. Gradle and source warnings are present in the transcript; no compile error occurred.

## Scope and limits

This confirms that the reviewed Android instrumentation source compiles against the app's `release` target configuration. It does not build or sign the APKs, establish production signing identity, install anything, or execute any of the four provider-state instrumentation cases. The production signing variables remain absent. The Nokia 5.4/API 31 was detected in a separate preflight, but no test ran on it and no device data changed. T260 remains unresolved pending approved production signing, a release APK/test APK build, all four runtime cases, retained runtime evidence and independent reassessment. This result does not close T181/T207 or the separate DEX, telemetry, production, integration or release gates.
