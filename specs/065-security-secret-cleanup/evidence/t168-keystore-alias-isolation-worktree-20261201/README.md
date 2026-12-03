# Test-Owned Android Keystore Alias Isolation — Worktree Evidence

- **Base candidate:** `f7c404d2823d54c2d300046e2707d1c52d7d87f6` / tree `2be8a74e4a7dbdae4968900ff8869a16e7154842`.
- **State:** implementation-author modified worktree; the code changes below are uncommitted and are not part of the base candidate or its review packet.
- **Purpose:** prevent `LocalProfileLifecycleTest` from using or leaving the shared production alias `chimali_datastore_key` on attached devices.

## Change

`EncryptionWrapper()` keeps `chimali_datastore_key` as the production default. Isolated test fixtures use the explicitly named `EncryptionWrapper.forIsolatedTesting(alias)` factory; there is no configurable production constructor. Every `LocalProfileLifecycleTest` method now uses a UUID-scoped `chimali_device_test_<uuid>` alias. Test setup refuses to reuse a pre-existing alias. The factory also rejects the production alias, unscoped aliases, and the empty test-prefix alias before constructing a wrapper. A JUnit `@After` hook deletes only aliases registered by this test class and asserts they are absent afterward. The focused `EncryptionWrapperAliasIsolationTest` creates a synthetic collision alias, confirms setup rejects it without deleting it, then removes the alias it owns; it also confirms production, unscoped, and prefix-only aliases are rejected before a wrapper is constructed.

- `EncryptionWrapper.kt` worktree blob: `92c310e115f7d60d27f65fc19aa0336a95276840`.
- `LocalProfileLifecycleTest.kt` worktree blob: `4e54c4c3461308dcd0f5524988426072d2a16297`.
- `EncryptionWrapperAliasIsolationTest.kt` worktree blob: `b8150c2df5e4ca351c9060cc3b99d7ba2f366937`.
- Combined source diff SHA-256: `4f3105ef3c442e0444394b555dc99bc2b33d97e7b3f4fb5f8759018fd3e872ab`.
- Focused instrumentation APK SHA-256: `a6d7c1b5cef93f26c0c6b2ca3bfd85ad0124648ae83b91f8f0930d276a617cf5`.

## Validation

Command:

```powershell
.\gradlew.bat -I C:\TEMP\chimali-build-output-routing-f7-alias-isolation-20261201.init.gradle :feature:fido2:connectedAndroidDeviceTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.LocalProfileLifecycleTest,com.chimali.fido2.data.crypto.EncryptionWrapperAliasIsolationTest' --no-configuration-cache
```

- Physical Xiaomi Mi A2, Android 10 / API 29: **9/9 passed**, 0 failures/errors/skips; XML SHA-256 `31c6331ce39ff00885424e1994f44d2efde3ed040187ad43daf0f95ece2469e3`.
- API 35 ATD emulator: **9/9 passed**, 0 failures/errors/skips; XML SHA-256 `d27200be2840d3ec66b5665840175255b972f2396eb289a02b8049eef123c22d`.
- `:feature:fido2:ktlintAndroidDeviceTestSourceSetCheck`: passed.
- `:core:common:ktlintCheck` and the narrower `:core:common:ktlintAndroidMainSourceSetCheck` both fail on style violations in generated KSP sources under `build/generated/ksp`, including with the project’s ordinary `build/` layout. Their reports contain no finding for the modified `EncryptionWrapper.kt`; neither check is recorded as passing.
- The test package `com.chimali.fido2.test` was absent after the final run. The unique alias cleanup assertions passed in both device runs. The existing shared production alias was neither inspected for value nor deleted.

Build output was routed through `D:\Chimali-F7-Builds-alias-isolation-20261201` (a junction to `C:\TEMP\chimali-build-output-f7-alias-isolation-20261201`) because the earlier output root contained a locked `classes.jar`. The retry on the isolated output root succeeded. No APK binaries or raw device secrets are included here.

## Limits and next action

These runs verify test-fixture key ownership and cleanup only. They do not establish production R8/signing, persistent storage erasure, provider/native erasure, or clipboard behavior. Because source changed after f7, refresh the candidate inventory, capture/comparison and review packet after the owner commits these changes. Do not use this report as f7-bound evidence.
