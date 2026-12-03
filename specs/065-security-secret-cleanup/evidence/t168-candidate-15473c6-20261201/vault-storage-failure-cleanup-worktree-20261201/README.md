# Vault storage-failure cleanup — worktree evidence

Date: 2026-12-01

## Scope

Regression tests cover `VaultRepositoryImpl.getItems`, `saveItem` and `deleteItem` under JDBC `java.sql.SQLException` failures. The read-path failure returns the stable database outcome. The save path covers an Android SQL lookup failure before command creation and a JDBC SQL projection-write failure after aggregate execution; save maps both JDBC and Android SQL exceptions to the stable database error. A JDBC SQL delete-projection failure is mapped the same way and the returned aggregate tombstone is cleared.

The save failure paths assert submitted title, payload and non-empty CRDT arrays are cleared. The post-aggregate failure additionally asserts aggregate-state and command buffers are cleared.

## Verification

Commands:
- `./gradlew :feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.saveItemClearsAllSensitiveOwnersWhenProjectionWriteFailsAfterAggregateExecution'`
- `./gradlew :feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.deleteItemMapsJdbcSqlExceptionAndClearsReturnedAggregateState'`
- `./gradlew :feature:vault:testDebugUnitTest --tests 'com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.getItemsMapsJdbcSqlExceptionToDatabaseOutcome'`
- `./gradlew :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck`

Result: all three focused regressions passed. The full Vault unit suite passed 108 tests across 23 XML reports with 0 failures, 0 errors and 0 skipped. Vault KtLint passed.

## Identity and limits

Base checkout HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`
Base checkout tree: `f3c59769b4a0892d8715ebdda6964f403516b935`
Production source SHA-256: `8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8`
Test source SHA-256: `ced2010a234c6ec0903ff57e7309422092ee1d1918668b7ee3697a95afaab8a6`
JUnit XML SHA-256: `7fbc43a9572924cdd05b95c293fb69ba467488a88b9ef26f297d2c4862ba63b7`

This is modified-worktree unit-test evidence, not candidate-bound or independently reviewed evidence. It does not establish SQLCipher/WAL/page-cache erasure, heap or native/provider erasure, production signing/R8 behavior, or physical erasure. The reviewer disposition and T168 status are unchanged.
