# T168 API 29 recovery-preference migration test supplement

- Candidate: 3e971cb2c2bfb750155ce1d9bb8905bd06855aa2 / tree 20f7edcba2f2eb6ae40e843a37fd2d4292b6c42
- Capture: 457aa80b-15a6-453f-b701-c0819e8acae7
- Test: WalletRecoveryPreferenceMigrationTest.legacyBase64RecoveryPayloadMigratesToMutableBytesAndClearsString
- Device: Xiaomi Mi A2, Android 10 / API 29, build xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys
- Result: 1 test, 0 failures, 0 errors, 0 skipped; elapsed 0.918 seconds.
- Gradle task: :feature:fido2:connectedAndroidDeviceTest, filtered to com.chimali.fido2.data.crypto.WalletRecoveryPreferenceMigrationTest; only the Mi A2 was selected.
- Android test APK SHA-256: $apkSha
- Test source Git blob: 7e2a8cfdfc083fa3b31b5f964cb8ce436ac99d9; copied source SHA-256: $sourceSha
- JUnit XML SHA-256: $reportSha

The test uses a synthetic recovery marker, an isolated test Keystore alias, and a private test DataStore file. It confirms legacy Base64 preference migration to mutable ciphertext bytes and clearing the legacy string field on this device. It does not establish production signing/R8 behavior, physical-media or WAL erasure, general device coverage, heap retention, or production recovery flows. The candidate packet remains unchanged; this is a supplemental artifact for candidate-bound review.

## Review use

Please consider this supplement when reassessing `U-PREF-MODEL-001`, `U-PREF-PROTO-SEED-001`, and `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001` in the exact-candidate packet. The reviewer should decide which rows this test supports and retain the stated scope limits; this supplement does not supply a disposition or change the packet's blank reviewer fields.
