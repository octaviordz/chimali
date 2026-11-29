# VaultRepositoryImpl label write failure diagnostics on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, candidate SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Exact temporary probe source: `candidate-3b-t122-vault-repository-label-writes-physical-api29-api35-20261123/VaultRepositoryLabelWritesT122ProbeTest.kt`, SHA-256 `5dbc283005e370163151135b1afc8d0bc1a5c9054e7dd4933199cc16907aa1b8`. The three cases dropped synthetic `vault_entry_label` or `label` tables in isolated in-memory databases, then called `setItemLabels`, `createLabel` and `deleteLabel`. Each asserted a sanitized error and the corresponding fixed Kermit diagnostic in process Logcat; synthetic label input was absent.
- Mi A2, Android 10/API 29: 3/3 passed; XML SHA-256 `df26f891fb0a48228dce816775def0b2f864b79099d20dbcea357a8f24d356e3`.
- ASUS AI2302, Android 15/API 35: 3/3 passed; XML SHA-256 `bde0e923fd3622acba1c9ddd79a391bd53740247518961902b4c1d98fc7606e3`.
- Scope is three SQL write-failure branches through debug/test Kermit Logcat. Vault item save/delete failures, release, private/rotated/fallback destinations and the wider T122 emitter matrix remain UnVerified. T122 remains open.
