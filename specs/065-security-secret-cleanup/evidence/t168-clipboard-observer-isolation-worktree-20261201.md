# T168 clipboard observer instrumentation — modified-worktree validation

Date: 2026-12-01

## Result

The previously skipped `ClipboardObserverIsolationTest` now executes its observer controls without requiring a host controller to create the observer token file. For instrumentation control runs, the test passes a random synthetic ownership token through an explicit intent extra; the observer test activity writes only its metadata result record to its private result file. The host-controlled capture path still uses the expected-token file and its existing result-file protocol.

The final instrumentation run passed on both devices, each with **1/1 test**, **0 failures**, **0 errors**, and **0 skips**. The test asserted separate observer-process identity, synthetic marker match and mismatch classifications, `EXTRA_IS_SENSITIVE=true` for both controls, metadata-only result fields, ownership-checked cleanup for both known synthetic tokens, and post-cleanup observations that neither marker remained current. It never reads clipboard text. `:app:ktlintCheck` also passed.

## Identity and retained artifacts

- Repository HEAD: `0fef38a219f01d17fe438899b45caf523c5b033f` / tree `eef13cad10e47524ed318f00be5c1036ead71a09`.
- The source tree was dirty during this run; this is **modified-worktree validation**, not evidence for the unchanged candidate commit or the pending reviewer supplement.
- Device: `emulator-5554`, API 35, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- Physical device: Mi A2, serial `2ac6876`, API 29, fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.
- Variant: `shrunkDebug`, isolated application ID `com.chimali.shrunk`. It is debuggable; AGP reports that optimizations are disabled for debuggable builds. This is not production R8/signing evidence.
- API 35 instrumentation XML: `specs/065-security-secret-cleanup/evidence/t168-clipboard-observer-isolation-worktree-20261201/clipboard-observer-api35-emulator.xml` — SHA-256 `b4415cc9b37c0996f2f11f3ff16f1f0b3c0217dd0c5cf8ee31e8c340b43930b4`.
- API 29 instrumentation XML: `specs/065-security-secret-cleanup/evidence/t168-clipboard-observer-isolation-worktree-20261201/clipboard-observer-api29.xml` — SHA-256 `ddecc95aadc775ea9ded6287c92e48e13d3cb1ad3da585606a61147f2a09e809`.
- The retained report XML hashes are listed in `specs/065-security-secret-cleanup/evidence/t168-clipboard-observer-isolation-worktree-20261201/SHA256SUMS.txt`.
- Target APK: `app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk` — SHA-256 `af13159145b9a98cb71eb00f7481347d3898d447dea1010924ba3c180ffc7abc`.
- Test APK: `app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk` — SHA-256 `54cb97a28a48debb5823fa5dd6f968df516c4ce64477718e2fdfa984567bc3f6`.
- Modified test source: `app/src/androidTest/kotlin/com/chimali/security/ClipboardObserverIsolationTest.kt` — SHA-256 `28ee68d4e452171803b50b4a68357279c2f1a9a13409514bb43e652763a877f2`.
- Modified observer source: `app/src/androidTest/java/com/chimali/security/ClipboardObserverActivity.java` — SHA-256 `acd092ba8fb10c85044f437af9315ee51908e06f0b82c687f27f67b2ac4af699`.
- Commands: `:app:ktlintCheck`; `:app:connectedShrunkDebugAndroidTest -Pandroid.testInstrumentationRunnerArguments.class=com.chimali.security.ClipboardObserverIsolationTest --no-configuration-cache --console=plain`, run once with `ANDROID_SERIAL=emulator-5554` and once with `ANDROID_SERIAL=2ac6876`.

## Limits

This validates the observer instrumentation handoff and synthetic metadata controls on one API 35 emulator and one physical API 29 device. The Gradle test task removed the isolated `.shrunk` target/test packages after the runs; the ordinary `com.chimali` app package remained installed. These runs do not validate product clipboard cleanup, process death, production UI integration, other physical-device/OEM behavior, or memory/provider erasure. The original T168 candidate review and its disposition are unchanged. The candidate follow-up packet still requires an independent, row-specific supplemental disposition; T168 remains open.
