# T168 exact-candidate diagnostic R8 vault test (9972d843)

## Candidate and build

- Candidate commit/tree: `9972d843a02d1f924519e8c8f5875feb67ea22d6` / `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.
- Run ID: `9a5c54e2-a7ca-4a30-9b7f-b970781af260`.
- Build command: `:app:assembleDiagnosticRelease :app:assembleDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease --no-daemon`.
- Build result: successful; `gradle-build.txt` is the retained incremental confirmation after the initial exact-candidate build. Both APKs were produced from the clean detached worktree at the candidate commit.
- Diagnostic rule file: `app/proguard-rules-diagnostic-vault.pro`; SHA-256 `b427fc93b51cdde16b039298f79296052e81c1eb359b2e604275fec94b629007`.
- Variant config: `app/build.gradle.kts`; SHA-256 `6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8`.
- Test source: `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`; SHA-256 `796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02`.

## Device run

- Device: physical Xiaomi Mi A2, Android 10 / API 29; fingerprint recorded in `run.json`.
- Target/test APK SHA-256: `381ab656991d065ae1082cecf118f4913fc41c30bbf0ea255ecf7e0fd60907b8` / `eb6226cf93a02c39b0056fcdfed1ae62ca437d82adb18c37e2ff7fb203361798`.
- Packages: `com.chimali.diagnosticrelease` and `com.chimali.diagnosticrelease.test`; both were absent before installation, installed successfully, and uninstalled after the test (uninstall exit code 0 for each).
- Test: `VaultPasskeyWiringTest#productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection`.
- Result: `OK (1 test)`.
- Test data: random ID and fixed synthetic marker `synthetic-t168-delete-marker`; isolated database/preferences filenames use a per-run UUID. Cleanup clears item buffers, closes the isolated graph, and both temporary packages were uninstalled. An unrelated pre-existing package `com.chimali.diagnosticrelease.t122probe` was observed and left untouched.

This run supplies exact-9972 evidence that the isolated `diagnosticRelease` target can execute the deletion case through its R8-preserved diagnostic seams. It supports only the bounded claim that this test path is reachable and passes in this diagnostic variant. It does not establish production release R8/signing, other diagnostic test paths, real-secret deletion, SQLite/WAL/native/media erasure, or release readiness. The build is devRelease-signed and the keep rules are explicitly test-only. Do not infer acceptance; the independent reviewer must reassess the row.

## Reproduction and verification

`device-run.txt` records the install, instrumentation, uninstall and package check. `gradle-build.txt` records the build result. Run `python verify.py` from this directory to validate candidate/tree and source identities, report/build transcript, package cleanup record, and the unchanged reviewer row.
