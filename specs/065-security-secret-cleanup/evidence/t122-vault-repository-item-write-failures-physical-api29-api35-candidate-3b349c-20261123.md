# VaultRepositoryImpl item write failure diagnostics on physical devices — 2026-11-23

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Emitter: `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt`, candidate SHA-256 `e5eb5ccfffbcd8e365815d5423ff94ca6bfa8fd94e778ed8bd8ff6608ff2780d`.
- Exact temporary probe source: `candidate-3b-t122-vault-repository-item-writes-physical-api29-api35-20261123/VaultRepositoryItemWritesT122ProbeTest.kt`, SHA-256 `9c7193832dcdb4436086f9ca23cade492901529198aa23e158ebb2f6f62b7968`. Five cases triggered: save SQL failure through a dropped `vault_entry` table; save state failure through a synthetic `IllegalStateException`; aggregate delete failure through a synthetic failed result; delete SQL failure through a dropped `vault_entry` table; and delete state failure through a synthetic `IllegalStateException`. Each asserted a sanitized error, the corresponding fixed Kermit diagnostic in process Logcat, and absence of synthetic input/exception markers.
- Mi A2, Android 10/API 29: 5/5 passed; XML SHA-256 `a9f0363ee1afda9be039117fb31f9af5d1f53696fadb941c2f300b3f8faad7af`.
- ASUS AI2302, Android 15/API 35: 5/5 passed; XML SHA-256 `235b2e217f502b76a5d57bfeeecf05440e8dc0c7618ce32506c6d8b3fd34859c`.
- Scope is five item save/delete branches through debug/test Kermit Logcat. Release, private/rotated/fallback destinations and the wider T122 emitter matrix remain UnVerified. T122 remains open.
