# Vault editor privacy boundary and teardown validation — 2026-12-02

## Scope and source identity

Validated the revised `VaultInputPolicyInstrumentationTest` teardown on the dirty implementation worktree `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, based at `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47` (base tree `3e6f40f7deaaab2ef1630c6b4a3202e7c0839b9a`). The current test source SHA-256 is `2338272B9799FB8A3DD8A0A25E3D873A34960ED650FC125C0E2B56CD089F5FBE`.

The teardown clears every editable semantics node it can enumerate, disposes the installed Compose composition on the UI thread, aggregates cleanup failures, and rethrows a cleanup failure after attempting the remaining cleanup. The test continues to cover the actual Android `EditorInfo` flags and sensitive input behavior for password, credit-card, and note entry screens.

## Device runs

Command for each device:

```powershell
$env:ANDROID_SERIAL='<device serial>'
.\gradlew.bat :feature:vault:connectedDebugAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.feature.vault.ui.VaultInputPolicyInstrumentationTest' --console=plain --no-configuration-cache
```

| Device | Android API | Result |
| --- | ---: | --- |
| Physical Xiaomi Mi A2 (`2ac6876`) | 29 | 3 tests passed; 0 failures, errors, or skips. Report timestamp: `2026-12-02T17:10:25Z`. |
| AOSP ATD emulator (`emulator-5554`) | 35 | 3 tests passed; 0 failures, errors, or skips. Report timestamp: `2026-12-02T17:07:57Z`. |

The three cases are `PASSWORD`, `CREDIT_CARD`, and `NOTE`. KtLint (`:feature:vault:ktlintAndroidTestSourceSetCheck`) and Detekt (`:feature:vault:detekt`) completed successfully for the current source.

## Retained artifacts and digests

- `api29-mi-a2-vault-input-policy.xml`: `A368B1F82B50166B763B6C614494C618D1B0894B59241068048CABF0B9503ED6`
- `api35-atd-vault-input-policy.xml`: `5E3889785BC34A3B1AD80F0114CCE0BA6D9318C8817F1A06DEDDD2BF9CDBFED7`
- Android-test APK `feature/vault/build/outputs/apk/androidTest/debug/vault-debug-androidTest.apk`: `E0A1016D8E6170A4E1BAB700493B13B19E93EEC153A17CF15EB8BAC2CF459C50`

## Limits

This is synthetic, debug-build validation of the editor boundary and the instrumentation test's own cleanup. It does not prove cleanup after app process death, production R8/signing behavior, third-party keyboard behavior, provider/native/heap erasure, or candidate-bound behavior. The result is not an independent review. T168 remains open.
