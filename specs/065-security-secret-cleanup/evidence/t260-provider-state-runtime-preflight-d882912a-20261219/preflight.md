# T260 provider-state runtime preflight

**Captured:** 2026-12-19 13:52 UTC onward  
**Status:** Preflight only; no runtime build or instrumentation run occurred.

## Candidate and clean checkout

- Candidate commit: `d882912acb6f17c1087a077d70295b99257259bc`
- Candidate tree: `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`
- Parent: `db78f38c470f980d2fb9a05aa513238a7538cb5b`
- Test source: `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt`
- Test-source Git blob: `854501bc6cd513473623a7c116e4781c689eeedd`
- Test-source SHA-256: `e3f5759d5643385de15b3459e24d50314f865f123bcc235d48b2894f5eb7476f`
- Isolated checkout: `D:\octav\source\repos\.worktrees\chimali\t260-run-d882`
- Checkout method: created a standalone repository from the local repository’s Git objects and refs because normal local clone could not start Git for Windows `sh`, and linked-worktree creation was denied writing the source repository’s read-only `.git` metadata. No candidate files were modified.
- Git long-path support is enabled only in this isolated checkout. Checkout used pointer-only LFS handling; `git lfs ls-files` reported 3,456 tracked LFS paths and none under `app/`, `core/`, `feature/`, `gradle/` or `tools/`. The provider test source has no LFS filter.
- `.gitmodules` is absent. No submodules are declared.
- Before-build `git status --porcelain=v1`: **empty** (0 lines) after enabling `core.longpaths=true` in the isolated checkout.
- Exact checkout identity was re-read after checkout and matches the commit, tree, parent and test blob above.

The checkout is prepared for a future run. This is not the required before-and-after runtime receipt pair: no build or test transcript is bound to it yet. Preserve this checkout until the runtime attempt is complete or explicitly abandoned.

## Build and signing preflight

- Wrapper requests Gradle `9.6.0`; the exact wrapper properties SHA-256 is `06dca6f3fc6f4d76f658c23a06f3149e9b68675510e272694ad5d32fd30cabdd`.
- Declared AGP is `9.5.1` (`gradle/libs.versions.toml`, SHA-256 `2e3a654f37e04fcb54d5b3640ca924436005306b3a504303b9df7eddb5f33d34`).
- Current default Java is Microsoft OpenJDK `25.0.5.1`; the required JBR `21.0.10` is available at `D:\packages\gradle\jdks\jetbrains_s_r_o_-21-amd64-windows.2`. No runtime build was attempted.
- The wrapper initially could not open `D:\packages\gradle\wrapper\dists\gradle-9.6.0-bin\42k10rwplmzkhuboz9kdazi7s\gradle-9.6.0-bin.zip.lck` (`Access denied`). To avoid changing that shared cache, copied the existing Gradle 9.6.0 distribution into an isolated D-backed Gradle user home. All 701 distribution files (156,460,525 bytes) hash-match the source; see `gradle-dist-SHA256SUMS.txt`. With `JAVA_HOME` set to JBR 21.0.10 and the isolated Gradle home, `gradlew.bat --version` exited `0` and reported Gradle 9.6.0. Captured output and provenance are `gradle-version-jbr21.txt` and `gradle-toolchain-preflight.json`. No project task ran; dependency resolution is not yet validated.
- The Android SDK exposes platforms `android-36.1`, `android-37.0` and build tools `36.0.0`, `36.1.0`, `37.0.0`.
- `app/build.gradle.kts` SHA-256 is `bb0e58bee05b836e5cc0182e8d1a0ceb927cd7ee6fa2aa937053e2cbd28cfb64`. The production `release` build enables minification and resource shrinking and requires the `productionRelease` signing config. The test target can be selected with `-PchimaliTestBuildType=release`; debug-signed `shrunkDebug` and `devRelease` do not meet the reviewer’s production-equivalent gate.
- `CHIMALI_RELEASE_STORE_FILE`, `CHIMALI_RELEASE_STORE_PASSWORD`, `CHIMALI_RELEASE_KEY_ALIAS` and `CHIMALI_RELEASE_KEY_PASSWORD` were each **missing** from the process environment. No values or keystore contents were recorded. Consequently no release artifact or signing-certificate digest is available.

## Device preflight

- `adb -P 5037 devices -l`: ADB server failed to start (`could not read ok from ADB Server`; could not connect to daemon).
- `adb -P 5038 devices -l`: same server-start failure.
- `adb -P 5039 devices -l`: server started; device list was empty.
- No physical device identity, API level, ABI or build fingerprint was available.
- The previously designated C-drive AOSP API 35 AVD could not start because emulator configuration attempted to create a lock under `C:\Users\octav\.android` and received access denied. Its data was not wiped or copied.
- A fresh disposable AOSP ATD API 35 / x86_64 AVD config was generated under `D:\octav\source\repos\.worktrees\chimali\t260-avd-home\sec065-t260-provider-api35.avd` with its Android user home under `D:\octav\source\repos\.worktrees\chimali\t260-android-user`. Emulator `37.3.10.0` exited `1`: x86_64 emulation requires hardware acceleration; Hyper-V was detected, but acceleration was disabled because Windows Hypervisor Platform is not enabled. Full captured output is `avd-d-verbose.log`.
- Installed system images are API 33 AOSP ATD/x86_64, API 33 Google APIs/x86_64 and API 35 AOSP ATD/x86_64; no ARM64 image is available for software emulation.
- Fresh AVD config SHA-256: `config.ini` `52c99ac07ef11207fb03d67a34ddbdcad434c4eef3ca91ff4849b7aca43c5baf`; AVD locator `.ini` `67f8fabfb28423313f5625d6ad4cfe8b7de61ba99149b538ff773e7a6d2a9410`.
- Emulator diagnostic SHA-256: `avd-d-verbose.log` `5d9e2881c3a9cdfdff9f1471db8f909878c915bbf54f51156622ca1ea41f6d79`.
- No emulator or QEMU process remains running. No target/test APK was installed, and no app or user data was cleared.

## Blockers and next action

1. Make the approved production signing configuration available to the build process through the project’s secure signing setup. Do not send secrets in chat.
2. Provide an authorized Android device on a usable ADB server, or enable Windows Hypervisor Platform and then boot the disposable D-backed API 35 AVD.
3. Resolve Gradle distribution access for the isolated checkout (the current Gradle cache lock is inaccessible) and select the approved JDK.
4. Once prerequisites pass, capture the required timestamped pre-build receipt, run all four named instrumentation cases against the production-signed `release` target, and capture post-build checkout identity/status in the same evidence record.

No DEX tool was run. T260, T181 and T207 remain unresolved. This preflight does not imply runtime, production, release, integration, publication or task acceptance.
