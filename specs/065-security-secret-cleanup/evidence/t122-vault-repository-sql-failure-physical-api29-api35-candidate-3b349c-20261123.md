# VaultRepositoryImpl SQL-read failure diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, candidate SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Exact temporary probe source: `candidate-3b-t122-vault-repository-sql-failure-physical-api29-api35-20261123/VaultRepositorySqlFailureT122ProbeTest.kt`, SHA-256 `96eee77ac2e1ddfbc34e452b783f22137133d45396d3fdd2a23eed325436a2da`. It created an in-memory Android SQLDelight database, dropped the synthetic `vault_entry` table, then called `getItems(null)`. This produced a SQLite missing-table failure and asserted a sanitized repository error plus the fixed diagnostic from the test process in Logcat.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `06d38ae92ca6a6c4866b68f4687af85b162fdaf31064d5a338e99fa02cfea8ec`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `2aa9536f997fba1bfb06632119317859fbbfd2c0b9e28895cd626d65c5bfbbbf`.
- This is one synthetic SQL read failure through debug/test Kermit Logcat. Release, private/rotated/fallback destinations, other VaultRepository branches and the wider T122 emitter matrix remain UnVerified. T122 remains open.
