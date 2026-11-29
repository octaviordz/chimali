# VaultRepositoryImpl invalid-data diagnostic on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, candidate SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Exact temporary probe source: `candidate-3b-t122-vault-repository-invalid-data-physical-api29-api35-20261123/VaultRepositoryInvalidDataT122ProbeTest.kt`, SHA-256 `2e35a477015a9fe116fc63f0ca22719464356f7a7d2510163184538c8621d6bd`. It inserted a synthetic row into an in-memory Android SQLDelight database with an invalid `type`, then called `getItems(null)`. The test asserted the sanitized storage error, the fixed Kermit diagnostic in the test process Logcat, and absence of synthetic type/title/document markers.
- Mi A2, Android 10/API 29: 1/1 passed; XML SHA-256 `1c8207fc7d0d83462fe74c187495a8b536fdabedfe4f2962792e0edf14eadee5`.
- ASUS AI2302, Android 15/API 35: 1/1 passed; XML SHA-256 `2d131ce51df8af951ce12de67f88e640717757b1d78b639804c806569e4daa0c`.
- This covers the invalid-type `IllegalArgumentException` branch through debug/test Kermit Logcat only. Other VaultRepository branches, release, private/rotated/fallback destinations and the wider T122 emitter matrix remain UnVerified. T122 remains open.
