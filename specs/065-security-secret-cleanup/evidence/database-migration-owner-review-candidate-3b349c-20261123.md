# Candidate 3b database binding and migration owner review — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Review covers six usage rows: `U-CORE-DATABASE-DI-ENCRYPTED-DB-001`, `U-VAULT-MIGRATION-2-001`, `U-VAULT-MIGRATION-3-001`, `U-VAULT-MIGRATION-4-001`, `U-VAULT-MIGRATION-5-001`, and `U-VAULT-SCHEMA-001`.
- Exact candidate source SHA-256 values:

| Candidate source path | SHA-256 |
|---|---|
| `core/database/src/main/java/com/chimali/core/database/di/DatabaseModule.kt` | `f16f9e3b21d78903b4041357c8f68934a480a2858e045301812a1469bc2613fd` |
| `core/database/src/main/sqldelight/com/chimali/core/database/VaultDatabase/2.sqm` | `e2c92e133efe9787c35b2020b1bb55b1433ee935324c0c7cffe8912a7c2f2c22` |
| `core/database/src/main/sqldelight/com/chimali/core/database/VaultDatabase/3.sqm` | `1b0cde81a0a188fe417750cb17f794962c6c74b52e95eb81d9c559a764deebe1` |
| `core/database/src/main/sqldelight/com/chimali/core/database/VaultDatabase/4.sqm` | `5a995647dc4e1e2eb85ed0eb0f1f5dfd593ab97e589426668cdb0a75d303a734` |
| `core/database/src/main/sqldelight/com/chimali/core/database/VaultDatabase/5.sqm` | `a9edcc5716a0d4f0da03fb330113c659d1ee44fa525502936983ec48a0f28804` |
| `core/database/src/main/sqldelight/com/chimali/core/database/Vault.sq` | `9708f32516d48c5364b7cb3387fe5cbb0cdf79dea9524dc9aee51ec5602877b8` |

## Candidate source findings

`DatabaseModule` registers an `EncryptedDriverFactory` and a singleton `VaultDatabase` created with `VaultDatabase.Schema` and `vault.db`. The module source does not show disposal/close handling for the singleton driver. The current SQLDelight schema stores the vault title as `BLOB`, event/snapshot payloads as `BLOB`, and encrypted vault payload as `BLOB`; identifiers and metadata columns remain text.

Migration 2 adds event and snapshot tables with BLOB payload columns. Migration 3 issues SQL `DELETE` for event and snapshot rows because the prior key is being replaced. This is logical row deletion only; no source claim of secure physical erasure is supported.

Migration 4 rebuilds and copies several tables, including copying `VaultEntry.title` as `TEXT` into the rebuilt `vault_entry.title TEXT` column. It also copies event and snapshot rows before dropping the old tables. Migration 5 rebuilds `vault_entry` again and casts `title` from TEXT to BLOB before dropping the old table. These operations temporarily preserve/move title values within SQLite-managed storage; the migrations establish neither native-buffer erasure nor page/WAL/journal/backup sanitization.

The retained `SQLiteMCDriverIntegrationTest` host suite checks current-schema encrypted create/reopen/integrity and mismatched-key rejection. No directly mapped test asserts upgrade behavior for migrations 2–5, rollback/interruption at each migration stage, physical removal of legacy rows/pages, Koin singleton disposal, or native/provider key lifetime. The database test suite therefore provides only adjacent driver evidence for these six source usages.

## T121 status

This candidate-bound reassessment replaces historical-only source binding for the six rows; it does not mark their complete terminal-outcome matrices as passed. Unresolved outcomes include migration interruption/rollback, logical-delete residuals, SQLite sidecars/backups, encrypted/native/provider copies, process/device lifecycle, and database singleton close/disposal. T121 remains open. No refreshed product candidate, product-source edit, migration execution, or physical erasure claim was made.