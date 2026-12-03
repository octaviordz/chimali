# T168 remediation worktree device validation

Date: 2026-12-02

## Provenance and scope

This is implementation-worktree evidence, not evidence for the frozen candidate b8859f87. It was produced from branch codex/sec065-t168-remediation at base commit ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47 / tree 3e6f40f7deaaab2ef1630c6b4a3202e7c0839b9a with uncommitted changes. The file worktree-file-fingerprints.txt lists SHA-256 for all modified and untracked non-ignored paths outside this evidence bundle at capture time, and records deleted paths. No refreshed candidate commit/tree exists yet.

The shrunkDebug app variant uses the isolated package suffix .shrunk. It is debuggable; AGP disables R8 optimization and obfuscation for debuggable builds. These tests do not validate production signing or optimized release behavior.

## Device results

- Physical Xiaomi Mi A2: Android 10 (API 29).
- Android 35 AOSP ATD emulator: Android 15 (API 35).
- VaultPasskeyWiringTest: 4/4 passed on each device, 0 failures/errors/skips. The cases resolve the clipboard service in both Koin module orders, verify qualified vault/passkey wiring, persist and delete UUID-scoped synthetic records, and verify returned aggregate-state cleanup on success and thrown exceptions. Teardown tracks attempted records, attempts each remaining cleanup in a non-cancellable block, and preserves the test failure while attaching cleanup failures as suppressed exceptions.
- CredentialPersistenceCeremonyTest: 2/2 passed on each device, 0 failures/errors/skips. It exercises synthetic credential registration, persistence/recovery, and assertion signatures across supported algorithms. The fixture clears its unique recovery file and database in finally.
- Exact JUnit XML reports and Gradle transcripts are in this directory. The isolated .shrunk target package was not present after the runs. Existing com.chimali and diagnostic packages were left untouched.

Commands used:

    $env:ANDROID_SERIAL='2ac6876'; .\gradlew.bat :app:connectedAndroidTest -PchimaliTestBuildType=shrunkDebug -P 'android.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest' --no-configuration-cache
    $env:ANDROID_SERIAL='emulator-5554'; .\gradlew.bat :app:connectedAndroidTest -PchimaliTestBuildType=shrunkDebug -P 'android.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest' --no-configuration-cache
    $env:ANDROID_SERIAL='2ac6876'; .\gradlew.bat :feature:fido2:connectedAndroidDeviceTest -P 'android.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.CredentialPersistenceCeremonyTest' --no-configuration-cache
    $env:ANDROID_SERIAL='emulator-5554'; .\gradlew.bat :feature:fido2:connectedAndroidDeviceTest -P 'android.testInstrumentationRunnerArguments.class=com.chimali.fido2.data.crypto.CredentialPersistenceCeremonyTest' --no-configuration-cache

Source hashes:

- app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt: 00b3f1b1918674d267810e9230607b6630d314c2970286a460b5ac55d6fcf75e
- feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/CredentialPersistenceCeremonyTest.kt: f3dc398dde13aedb567228ca4c0dbde66467b593c590e75049d589f485ce49e6
- feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt: C8CF4143C5DD1A97A81AF05128F6CA791B648759A58EEDDDE218FE19F1BB94E2
- feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PasskeyCredentialTest.kt: 06E4D837F37590EDE02871BDC0A5DF9F1949F623ACEE9821F988DB7ACEC548B2
- tools/security/run-heap-capture.ps1: 4EE0EE9B35C3A63DFBE8C468AC0F8B949B9BC0AAEC78259A5BF41D796AC1F462

APK identities used by the runs:

- app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk — 110834640 bytes, SHA-256 83003cd5d30798e4f26215ff45a1db1a0b0f6341dc90946688905750898156fa
- app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk — 4629224 bytes, SHA-256 ab84be63867ffed84f5bc880cdb5c79a1d7370a4c022d2087b1b48094a6c04c5
- feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk — 163188940 bytes, SHA-256 46ef82f7994b1f9e009bac7bbe37412a54480b2093bcfe4dc3ec27959f07318c

## Synthetic heap capture supplement

The four lifecycle cohorts were additionally captured on Mi A2/API 29 and AOSP ATD/API 35 using the isolated `heapAudit` APKs. All eight original cohort invocations, two API 29 collector-validation passkey invocations, and two refreshed passkey invocations passed 1/1. The refreshed runs followed a `PasskeyCredential.utf8Size()` change that counts UTF-8 bytes directly and validates surrogate pairs instead of allocating temporary `CharsetEncoder` buffers. Before the change, rooted terminal marker matches appeared through Android ICU encoder buffers on both APIs; after it, refreshed terminal scans found no rooted marker matches, while unrooted matches remained. Six copied `PasskeyCredentialTest` XML reports contain 27 tests (0 failures/errors/skips); focused KtLint and Detekt passed. They are under [passkey-tests](passkey-tests/). Sanitized findings and limits are recorded in [heap-capture-dirty-worktree-api29-api35-20261202.md](heap-capture-dirty-worktree-api29-api35-20261202.md). Raw HPROFs, marker dictionaries and detailed Shark output remain outside Git under `D:\temp\SEC065-heap-audit-20261202`; the external manifest contains 155 entries and has SHA-256 `7045021CC4C31360E7007DBA033F9B6776D1603B2828627688A9703D9D3ACC51` (46 HPROFs, 1,344,787,153 bytes). Negative checks confirmed rejection of unsafe destinations and failed instrumentation. This is still dirty-worktree evidence and does not close T168.

## Mnemonic recovery owned-buffer regression

The focused `WalletMasterSeedProviderTest` suite passed 17 tests with 0 failures/errors/skips; the same command passed `:feature:fido2:ktlintCheck` and `:feature:fido2:detekt`. The new successful recovery test verifies the decoded mnemonic during the operation owner callback and checks that the application-owned ciphertext input and decrypted plaintext array are zeroed before return. Failure-path assertions cover malformed Base64, empty plaintext, and invalid UTF-8, including ciphertext-copy cleanup after decryption. The test disables session initialization so a bootstrap operation does not consume the synthetic mock plaintext before the assertion under test. XML output and the exact Gradle transcript are under [wallet-provider-tests](wallet-provider-tests/).

The test observes only the arrays handed to and returned from the `EncryptionWrapper` boundary. It does not demonstrate erasure of provider/JCA internal operation output or copies. The API 29 provider-output/root finding therefore remains unresolved, and this dirty-worktree result is not candidate-bound or independently reviewed.

Source SHA-256:

- `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProviderTest.kt`: `362F28D3BD629DD6922E22A0535267DED504EDB44986273F33C7626232E23C5A`

## Debug-only camera permission policy

The release and debug merged manifests were regenerated and checked by `verify-debug-camera-manifest.ps1`. The debug manifest contains `android.permission.CAMERA`; the release merged manifest does not. The verifier regression script accepts that policy and rejects three negative fixtures: camera permission omitted from debug, camera permission leaked into release, and malformed release manifest XML. Both scripts are run by `tools/local-ci.ps1` after the debug/release manifest processing tasks. The retained merged manifests, command transcript, and hashes are in [manifest-policy](manifest-policy/).

This is a dirty-worktree build-policy check; it does not establish production signing, Play-delivered manifest identity, or OEM permission behavior. T168 remains open.

### Merged manifest backup-policy guard supplement

The manifest verifier now also requires `android:allowBackup="false"` in both merged variants, both backup-rule resource references, and full exclusions for every app-data domain in legacy backup, Android 12+ cloud backup, and device transfer. It rejects any `<include>` rule. If an Android 16 QPR2 cross-platform section is added later, the verifier requires iOS platform metadata and complete exclusions; fixtures cover valid and weakened forms. The extended fixture suite accepted valid policies and rejected 16 weakened or malformed cases. Exact implementation-worktree validation is recorded in `manifest-policy/manifest-backup-policy-validation-20261202.md` with its transcript and source/manifest hashes.

This is static merged-manifest and resource-policy evidence. It does not demonstrate OEM backup behavior, API 36.1 cross-platform transfer runtime, production signing, Play delivery, or runtime restore behavior; T168 remains open.

## MainActivity foreground-session lifecycle

Added `MainActivityForegroundSessionInstrumentedTest` to launch the real activity with a synthetic recording `MasterSeedProvider`, move it to `CREATED` (causing `onStop()`), and assert it cancels `FOREGROUND` owners exactly once without calling `clearSession()`. The final current-source rerun passed 1/1 on physical Xiaomi Mi A2/API 29 and 1/1 on AOSP ATD/API 35. The isolated `.shrunk` app/test packages were absent from both devices after execution. Reports/transcripts and exact build/source hashes are under [main-activity-foreground](main-activity-foreground/).

This confirms the Activity callback path in the release-derived `shrunkDebug` instrumentation configuration; it does not establish production signing or Play delivery, full UI/Compose/IME erasure, or provider/heap/storage cleanup. T168 remains open.

## Full local CI rerun

After the source remediation and manifest-policy guard were in place, `tools/local-ci.ps1 -NoFix -NoConfigurationCache` completed successfully in 128.34 seconds. KtLint, Detekt, release lint, merged-manifest policy checks (including all 16 negative fixtures), compilation, unit tests, and KMP Android Host tests passed. The run receipt is [local-ci-validation-20261202.md](local-ci-validation-20261202.md).

This remains local dirty-worktree validation. Hosted integration is Unverified, and this run does not replace candidate-bound evidence or independent review.

## Limits

All records, account IDs, challenges, and credentials were synthetic. These runs establish only the assertions exercised in debug-derived instrumentation. They do not establish heap/provider/native erasure, encrypted database page/WAL erasure, real CTAP2 hmac-secret support, live Bluetooth HID behavior, production R8/signing, OEM-wide behavior, or release readiness. Independent candidate review is still required after a manual freeze/refresh. T168 remains open.

### Vault editor input and instrumentation teardown — 2026-12-02

The updated `VaultInputPolicyInstrumentationTest` passed all three parameterized entry types on the physical Mi A2/API 29 and AOSP ATD/API 35. Teardown now clears all enumerable editable fields, disposes the installed composition on the UI thread, and propagates cleanup failures after attempting the remaining cleanup. KtLint and Detekt passed. Reports and source/APK digests are retained in `vault-input-policy/vault-input-policy-validation-20261202.md` and its adjacent XML files. This is synthetic debug-worktree evidence only; it does not establish process-death, production R8/signing, provider/native/heap, third-party keyboard, or candidate-bound behavior. T168 remains open.
### T168 clipboard observer schema regression — 2026-12-02

The corrected `ClipboardObserverIsolationTest` passed 1/1 on the physical Mi A2/API 29 after provisioning its synthetic token in the installed test APK. The test now validates the always-present `sensitiveFlag` field and restricts it to JSON null or Boolean. One earlier Gradle attempt skipped because Gradle reinstalled the APK after token setup; its skipped report is retained and not counted. After the passing run, an ownership-checked observer found no current clip and therefore requested no clear; both audit packages were uninstalled. No clipboard text was read. Details and digests: `evidence/t168-remediation-device-validation-ebbfcd-20261202/clipboard-observer/`. This is dirty-worktree validation only and does not refresh the candidate or independent review; T168 remains open.

### Final local CI rerun after device-test corrections — 2026-12-02

`tools/local-ci.ps1 -NoFix -NoConfigurationCache` completed successfully with exit code 0 in 27.07 seconds after the vault teardown and clipboard observer changes. KtLint, Detekt, release lint, manifest policy checks, compilation, unit tests, and KMP Android Host tests passed. Most Gradle tasks were up to date; the earlier full 128.34-second run remains separately recorded. Hosted integration, candidate-bound evidence and independent review remain open. Receipt: `local-ci-final-validation-20261202.md`.

### T168 clipboard process termination after scheduled deadline — 2026-12-02

- Corrected the controlled clipboard runner: ordinary `am kill` observations are no longer labeled Passed just because the process exited. Added `-WaitPastScheduledDeadline` for the process-termination case, elapsed-time verification against the target's scheduled deadline, explicit Unverified classification when observation is early, and rejection of the wait option for other cases. Synthetic controller fixtures passed 22/22.
- On physical Mi A2/API 29, a synthetic clip was published with a 30-second schedule, then the target was backgrounded and killed with `am kill`. The independent observer ran 4,893 ms after the schedule and still classified the clipboard as `marker-match` with `sensitiveFlag=true`. Ownership-checked cleanup then requested clearing and verified the clip absent. This shows an interrupted in-process clear after ordinary process termination on this device; it does not establish the same behavior on other APIs/OEMs.
- The screen timeout was temporarily raised for the wait and restored; both temporary audit packages were uninstalled. No clipboard text or real credential was read. Full command provenance, raw metadata JSON, hashes and scope limits are in `clipboard-process-termination/README.md`. This is dirty-worktree evidence, not candidate-bound or independently reviewed. T168 remains open.
