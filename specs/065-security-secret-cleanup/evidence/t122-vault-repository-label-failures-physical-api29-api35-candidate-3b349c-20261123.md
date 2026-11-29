# VaultRepositoryImpl label failure diagnostics on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, candidate SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Exact temporary probe source: `candidate-3b-t122-vault-repository-labels-physical-api29-api35-20261123/VaultRepositoryLabelsT122ProbeTest.kt`, SHA-256 `1f99fde497c2bda413efe55addd251af3591aabad7b542529ff57bed8b191352`. It used separate in-memory Android SQLDelight databases for each failure: a synthetic invalid label UUID, and a dropped `label` table. Each test asserted a sanitized `getLabels()` error, the corresponding fixed Kermit diagnostic in process Logcat, and absence of synthetic label markers.
- Mi A2, Android 10/API 29: 2/2 passed; XML SHA-256 `7816c1285247b57c5cac8fb3982292f75087f2beefe7fe22550934dd835364aa`.
- ASUS AI2302, Android 15/API 35: 2/2 passed; XML SHA-256 `80a69354d4a38f2a2d0f7dd92fc320627bb507119bbec2840d8174586e8c46fb`.
- Scope is the invalid-label-data and SQL-read catches through debug/test Kermit Logcat. Other VaultRepository branches, release, private/rotated/fallback destinations and the wider T122 emitter matrix remain UnVerified. T122 remains open.
