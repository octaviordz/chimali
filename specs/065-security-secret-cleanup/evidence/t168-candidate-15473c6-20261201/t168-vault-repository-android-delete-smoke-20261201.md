# T168 Vault Repository Android Delete Smoke — 2026-12-01

## Result

The production `VaultService` deletion path completed on the physical Xiaomi Mi A2 (Android 10 / API 29) using a synthetic vault row. The instrumentation class passed **4/4 tests** with zero failures, errors, or skips. The new case verified that the exact random synthetic row was absent before insertion, present after `saveItem`, and absent after `deleteItem`; it also verified the corresponding vault aggregate was tombstoned. Its `finally` cleanup retries deletion if setup succeeded but the assertions stop early and zeroes the test-owned `VaultItem` arrays.

The test queries only its random synthetic ID. It does not enumerate or read unrelated vault entries. Production Koin wiring supplies `VaultService`, `VaultDatabase`, and the qualified vault `AggregateService`; `DatabaseModule` constructs the database through `EncryptedDriverFactory`, which uses `SQLiteMCDriver`.

## Identity and evidence

- Candidate reference: `15473c612ff89c472805f945170854afad6d0bc3`, tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`.
- Executed checkout commit: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`, committed tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- The relevant production sources and build inputs under `app/src/main`, `feature/vault/src/main`, `core/database/src/main`, and their Gradle build files were byte-identical to candidate `15473c6` at execution. The new instrumentation test is a working-tree edit and therefore this result is **not an exact-candidate run**. Refresh the candidate after the test change is committed before requesting candidate-bound reviewer acceptance.
- Executed variant: `shrunkDebug`. It is debuggable; AGP reports that code optimization and obfuscation are disabled. This result does not verify production release signing or R8 behavior.
- Device fingerprint: `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`; ADB serial `2ac6876`.
- Test report: `modified-worktree-test/TEST-Mi A2 - 10.xml`, SHA-256 `21EECC180F5A76C5A448D0DDAEA192951D2FB9B9DABFB4040D8E64A816010B18`.
- Instrumentation source at execution: SHA-256 `4B2BDFC729DBE6CAE2D64E4BA85CC788F385A68B4FA8C50E00EC83665D01FB7B`.
- New case: `productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` (1.990 seconds); the other three production graph/persistence cases passed in the same run.
- Repository host tests: `VaultRepositoryImplIntegrationTest` passed 4/4 with zero failures/errors/skips, including both `deleteItemClearsReturnedAggregateState...` cases for SQL and generic projection-delete failures. Retained report: `modified-worktree-test/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml`, SHA-256 `B7C91EAD0FCEF8DDC89A0695BF59C353CD7B065FCC3FFAE45D5C19BDA3A87373`.
- `t168-vault-repository-android-delete-smoke-SHA256SUMS.txt` binds this report and both XML reports.

## Scope limits

This establishes one synthetic Android repository/projection/aggregate deletion path on one API 29 device. It does not measure heap retention of the repository's internally returned deleted state, SQLCipher/SQLiteMC page erasure, physical media erasure, backup copies, Compose or IME owners, other Android versions/OEMs, or production R8/signing. The existing host integration tests remain the direct assertion for zeroing the returned state on repository deletion success and failure. Independent reviewer disposition is still required; this report is evidence, not approval.
