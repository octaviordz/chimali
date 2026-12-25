# T260 provider-state instrumentation isolation follow-up

**Candidate:** `47361726af5c5f3a8b5e62345230e51420bfe098`  
**Tree:** `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`  
**Parent:** `cdddfe926577fe0027f9d8242f6049f04d7947cb`  
**Date:** 2026-12-19

Git author/committer metadata records Octavio Rodríguez-Castañeda, matching the checkout's configured identity. The test edit was made by Codex in this session; preserve the repository identity record and use the project's existing owner confirmation of cross-session independence for reviewer eligibility.

## Purpose

This packet records a test-isolation correction found while continuing the T260 provider-state runtime work. It is scoped to the instrumentation test and does not change product code.

`ChimaliApplication.onCreate()` invokes `Fido2Initializer.init()`. That initializer launches `WarmUpHelper.warmUpBouncyCastle()` asynchronously, and the warm-up calls `BouncyCastleLoader.ensureRegistered()`. The production loader synchronizes provider registration on `Security::class.java`. The prior `ProductionProviderRegistrationTest` used a test-local `ReentrantLock`, which did not coordinate with the startup worker. This allowed startup provider registration to race the test's provider snapshot/replacement/restoration operations.

Candidate `47361726` changes the instrumentation test to synchronize its real-registry snapshot, sentinel setup, loader call, assertions and restoration on the same `Security::class.java` monitor as production registration. The two tests that compare the live provider list also hold that monitor. Fault-injection tests using a fake registry remain unchanged. This serializes the test with Chimali's production loader. It does not serialize unrelated code that mutates `java.security.Security` without using that monitor.

## Candidate change

Only `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt` changed relative to parent `cdddfe92`. The complete file is included as `ProductionProviderRegistrationTest.kt`, bound to Git blob `3e091f89c1146db1f7d517bf872f66067294280e`; its standalone SHA-256 is `e6fab4c06cd821e7629a52ecbe575320ca5f1c786d2b1a8e5f2ca5b6bf4fc77d`.

## Validation status

- `git diff --check`: passed before commit.
- Candidate worktree: clean after commit.
- `:app:compileReleaseAndroidTestKotlin`: **not executed**. The Gradle wrapper could not open `D:\packages\gradle\wrapper\dists\gradle-9.6.0-bin\42k10rwplmzkhuboz9kdazi7s\gradle-9.6.0-bin.zip.lck` (`Access denied`).
- Direct launch of the cached Gradle 9.6.0 distribution: **failed before project configuration**, because Gradle could not load `native-platform.dll` for Windows 11 amd64.
- ADB default port 5037: **unavailable**. ADB reported `could not read ok from ADB Server` and `cannot connect to daemon`; it returned no device list.
- No instrumentation tests, APK build/install, DEX inspection or device mutation occurred for candidate `47361726`.

The previous four-case Nokia/API 31 runtime result is preserved in `prior-runtime-cdddfe92.zip`. It applies only to parent candidate `cdddfe92` and the earlier test source. It is predecessor evidence and must not be represented as execution of `47361726`.

## R2 compile addendum

After sealing the first packet revision, an isolated Gradle home was created under the candidate worktree's ignored `.tmp` directory and the existing dependency cache was mounted read-only. The exact candidate `47361726` then passed a forced offline release instrumentation-source compile:

- Gradle 9.6.0; JetBrains JBR 21.0.10; AGP 9.5.1; Kotlin 2.3.21.
- Command: `:app:compileReleaseAndroidTestKotlin --offline --no-daemon --rerun-tasks -PchimaliTestBuildType=release`.
- Result: `BUILD SUCCESSFUL`; 156 actionable tasks executed; exit code 0.
- Full log: `compile-release-android-test.log` (SHA-256 recorded in this revision's manifest).

The earlier wrapper-lock and native-library failures in `validation-attempts.txt` are retained as troubleshooting history; the successful compile above supersedes them. This remains compile-only evidence: no APK was packaged, signed, installed or exercised on a device. Default ADB still cannot start and no device test ran.

The compile includes a known AGP warning that `shrunkDebug` is both debuggable and minified, so Android disables optimizations and obfuscation for that build type. The task explicitly compiled the `release` Android-test source set, but the compile itself does not demonstrate R8 behavior or signing.

## Required disposition

Independently assess whether the synchronization change closes the startup warm-up race for the bounded test claim, and whether the known limitation around unrelated registry mutators is acceptable. Decide what execution evidence is still needed before accepting runtime results for `47361726`. The prior runtime packet's local self-signed test certificate is not a publisher/Play signing identity; no production signing configuration is asserted here.

T260 remains open. DEX count reconciliation and approval, telemetry attribution, production-equivalent signing/runtime requirements, T181/T207 dispositions and broader release/integration gates remain separate.
