# T168 exact-candidate diagnostic vault R8 supplement

Date: 2026-12-08

## Identity

- Candidate commit/tree: `d44183459dc63d8c4cd18a3cccf344f592f0bcea` / `0b677241f27a84057192422cd27ea73495840807`
- Candidate capture: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Device: Android 15/API 35 emulator; fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Target variant/package: `diagnosticRelease` / `com.chimali.diagnosticrelease`
- Test package: `com.chimali.diagnosticrelease.test`
- Test: `VaultPasskeyWiringTest#productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection`

## Result

Built `:app:assembleDiagnosticRelease` and `:app:assembleDiagnosticReleaseAndroidTest` with `-PchimaliTestBuildType=diagnosticRelease`; the build succeeded. Installed the isolated target and test APKs on the API 35 emulator and ran only the deletion test. Instrumentation passed (`OK (1 test)`). The test constructs an isolated production Koin graph, inserts one synthetic vault item through `VaultService`, verifies the synthetic item is absent from the encrypted projection after deletion, and checks the aggregate is tombstoned. The test's cleanup clears the item's mutable buffers and closes the graph. Both diagnostic packages were uninstalled after the run and package absence was verified.

The test specifically exercises the path that `proguard-rules-diagnostic-vault.pro` preserves in the minified diagnostic target. This corrects the reviewer response's `matching_suite_count=0` rationale for `U-APP-DIAGNOSTIC-VAULT-R8-001`: the response CSV has one mapped suite, but its recorded report is from `shrunkDebug`, not `diagnosticRelease`. This supplement supplies the missing exact-candidate diagnosticRelease variant evidence.

## Source and APK bindings

- `app/proguard-rules-diagnostic-vault.pro`: `b427fc93b51cdde16b039298f79296052e81c1eb359b2e604275fec94b629007`
- `app/build.gradle.kts`: `6f3bce714cf95bb8e4b34e9b7596ff8713c2ee1a326148e835127c4aedd984c8`
- `VaultPasskeyWiringTest.kt`: `796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02`
- `app-diagnosticRelease.apk`: `77bec62a0264d83415f9aa3cb7783b661a5e6241989ac6dd4b1511b7198d5f45`
- `app-diagnosticRelease-androidTest.apk`: `901e9f9b92d49c017e713c9cbdfa9430cc820acd6913f502c17365515944059e`

## Limits

This is one synthetic test on one API 35 emulator in the isolated, devRelease-signed diagnostic variant. Its R8 rules are test-only. It does not establish production release signing or production R8 retention, real-secret handling, storage/WAL/native/physical erasure, API 29 or OEM behavior, or other diagnostic test methods. Independent reviewer reassessment is required before changing the row disposition; do not infer release approval. T168 remains Pending and open.

`gradle-build.txt`, `instrumentation-output.txt`, and `SHA256SUMS.txt` preserve the execution record and integrity digests.
