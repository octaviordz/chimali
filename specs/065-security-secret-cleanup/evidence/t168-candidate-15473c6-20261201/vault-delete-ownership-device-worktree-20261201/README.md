# T168 Vault Delete Ownership — Modified Worktree Device Checks

## Result

Three synthetic Vault deletion checks passed across two Android cohorts:

- `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners` passed 1/1 on physical Xiaomi Mi A2/API 29 (device `2ac6876`) using the isolated `heapAudit` app/test target. No `sec065HeapRunId` was supplied, so this run did not capture HPROFs.
- `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed 1/1 using `shrunkDebug` on both physical Mi A2/API 29 (`2ac6876`) and API 35 ATD emulator (`emulator-5554`). It saved a random synthetic password entry through the app's production `VaultService`, verified its title, payload and CRDT input arrays were cleared, checked that only the synthetic encrypted projection row was present, deleted that row, verified its aggregate tombstone and cleared the returned state.

Gradle removed the isolated test packages after execution; package checks on both devices found neither the `heapAudit` nor `shrunkDebug` test package installed. The tests touched only UUID-addressed synthetic items and did not read or use the owner's vault credentials.

## Identity and integrity

- Worktree: branch `lab/or/chimali`, HEAD `cc47ffebca82b082fb5a71511a72de6e22ce0c52`, tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- The XML reports copied here are hashed in `SHA256SUMS.txt`.
- Source SHA-256: `VaultPasskeyWiringTest.kt` `05ce4c7675b578f1ceb65abe84cb969e01e65c654c278df528c5935237e72962`; `LeakCanaryMnemonicOwnerTest.kt` `3db7b5911819293dc1b23ef3eaeebda5d238f11900382fa3d28e06a0b32550da`; `VaultRepositoryImpl.kt` `38eef0d485f2c059fe3dc55b931051dcac1e8137122607543bd4877de3007771`; `VaultRepositoryImplIntegrationTest.kt` `5f6b830f2b180c7828cd2fd49f82ddbfa3669b3a98806c914b7cc9cd8c7febd6`.
- APK SHA-256: `app-shrunkDebug.apk` `b2937e1a6fb426ca4af15211f3f9704fba4bc5b0df7b84037d222eab0b1ae268`; `app-shrunkDebug-androidTest.apk` `56b3a1de20653838aab61210e521faf3caa4c89e1d4262bd83b878f529261423`.
- The `shrunkDebug` build is debuggable. AGP reports that optimization and obfuscation are disabled for debuggable builds, so this is not R8/release behavior evidence.

## Limits

These are modified-worktree runtime checks, not evidence bound to reviewed candidate `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`. They do not prove SQLCipher/WAL/page-cache, heap, native/provider, media, or physical erasure; the heap-audit run made no heap capture. They do not change the independent reviewer disposition, which remains **Do not approve** with 343 unresolved original rows, and do not close T168.
