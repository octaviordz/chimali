# T121 application memory-trim callback probe — candidate 3b

- **Date:** 2026-11-24 America/Mexico_City; retained Android test XML timestamps are 2026-11-25 UTC.
- **Frozen candidate:** commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- **Inventory:** `source-inventory.json`, SHA-256 `C964C72F1C2DAA3F839DDD1D1B69C9C65EEEA2EC29F8A359A65BFC9B3755FC58`; usage `U-APP-SESSION-TRIM-001`.
- **Procedure:** `:app:connectedShrunkDebugAndroidTest` with runner class `com.chimali.WalletSessionMemoryPressureCallbackTest`; Gradle 9.6.0, JDK 25.0.5.1 launcher and compatible JDK 21 daemon. The invocation included `-Pandroid.injected.device.serial=emulator-5554`, but the connected-test task selected both attached devices; both results are retained below.
- **Target variant:** disposable `shrunkDebug` (`com.chimali.shrunk`, test APK `com.chimali.shrunk.test`), not the production release APK. The target and test APK SHA-256 values are `FA6C92B189A90343C236710843E249AF6BAE8D1B0DCBBC8D41EA3F4C19D39563` and `6F8D5E5C744E021626F979C18B5D22688CAE6EFFF5EB5759E35E26BDB8851091` respectively. Relevant tracked app, security, FIDO2 and build-configuration files had no diff from the frozen candidate; this invocation was built in the current worktree, not a clean detached checkout.

## Candidate source identity

SHA-256 values below are computed from the frozen commit's Git blobs, avoiding working-copy line-ending differences:

- `app/src/androidTest/kotlin/com/chimali/WalletSessionMemoryPressureCallbackTest.kt`: `082ff9d0ca8c046345a7c97e1a7e643bccf144f9191cf7e52e357691d49fd2f8`.
- `app/src/main/kotlin/com/chimali/ChimaliApplication.kt`: `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5`.
- `app/src/test/kotlin/com/chimali/WalletSessionMemoryPressureTest.kt`: `59a9df36639f66dda06e67efa31f450722cf1d009bbd14ed8897a2bf8765a463`.
- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletSessionMemoryPressure.kt`: `6e18edde3c57258d3dd433a813fdc6d7dac5b4ea7712d930abde376f89d04ccb`.
- `core/security/src/commonMain/kotlin/com/chimali/core/security/api/MasterSeedProvider.kt`: `c3b6ae058f7bc422820c3ac3208b41f95de79cb4a83d2b88c6349544830e96e7`.
- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt`: `987ee0baa4ff9d2ade6285dd6e4152507bae1835ee55e0e3221fd72d4434f57e`.
- `app/build.gradle.kts`: `4f15deeaa78c299f0031e4e458ef9f7413d4549b188043a84b909469dfab017f`.

## Results

`severeAndroidTrimCallbacksFenceTheProductionWalletGeneration` passed 1/1 on each cohort, with zero failures, errors or skips:

| Cohort | Device facts | Retained XML SHA-256 | Raw Gradle XML SHA-256 before device-label redaction |
| --- | --- | --- | --- |
| API 35 AOSP emulator | Android 15, API 35, x86_64 AOSP ATD | `8FBCA8EF2DFA9BCF4A92B88343EC5325B4078A8F0F894EE779E2E4BAE483E64D` | `1B47AE0C1AB3F1304B61F6CBF2690FF3340D5649BED06CC0018D73A8E12845BA` |
| Mi A2 | Android 10, API 29, Xiaomi | `4D675AA85A240E8B29B2831E16C3D8897429A5DA1C1D65C8451AFA085225B735` | `ADAD7DC9B7FB87764B6CC494CA3C5E0BBD49F22C9AFABFDFFA023504615E064C` |

The retained XML changes only the `device` property from the ADB serial to the cohort label; test names, counts and outcomes are unchanged. `app/build/outputs/apk/shrunkDebug/output-metadata.json` identifies the disposable package IDs. After the run, neither `com.chimali.shrunk` nor `com.chimali.shrunk.test` had an installed APK path; existing `com.chimali` packages were left untouched.

The test obtains `MasterSeedProvider` from the running application's Koin container, invokes `ChimaliApplication.onTrimMemory` directly for RUNNING_CRITICAL, BACKGROUND and MODERATE, and checks that each call increments the provider's session generation. It calls `clearSession()` in `finally`.

## Limits

This establishes the candidate-source callback wiring and session-generation assertion for the direct callback invocations on the two listed cohorts. It does not show Android itself delivering a trim callback under real memory pressure, completion of active borrower cancellation, cleanup of retained heap roots, or erasure of provider/native copies. The `shrunkDebug` test target is not the production release variant. This is one owner-specific result; T121 remains open and unchecked.
