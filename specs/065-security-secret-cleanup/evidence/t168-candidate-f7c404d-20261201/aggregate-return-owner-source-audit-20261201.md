# Aggregate returned-state consumer source audit

Date: 2026-12-01
Candidate: `f7c404d2823d54c2d300046e2707d1c52d7d87f6`
Tree: `2be8a74e4a7dbdae4968900ff8869a16e7154842`

## Scope and findings

The `AggregateService` contract transfers successful `getState` and `execute` results to the caller, which must erase sensitive mutable state at terminal use. Source inspection covered all production aggregate-service consumers found in the repository:

- `VaultRepositoryImpl.saveItem` clears a successful `VaultState` in `finally`, clears command-owned buffers in an enclosing `finally`, and clears the input `VaultItem` in the outer `finally`.
- `VaultRepositoryImpl.deleteItem` clears a successful returned `VaultState` in `finally`; failed results transfer no state.
- `CredentialRepositoryImpl.saveCredential`, `deleteCredential`, `updateSignCount`, and `updateLastUsedAt` each clear any successful returned `PasskeyState` through `aggregateResult.getOrNull()?.eraseSensitiveMetadata()` in `finally`.

No additional missing returned-state cleanup was found in these production consumers. The three production source files listed below are byte-identical between ancestor `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e` and candidate `f7c404d2823d54c2d300046e2707d1c52d7d87f6`; `git diff --quiet` confirms no change between those commits for each audited path, and the listed SHA-256 values match the current f7 checkout. The audit is therefore rebound to the exact f7 candidate. This is an implementation-author source audit limited to these aggregate call paths. It is not an independent security review, a test result, or evidence of heap/provider/native/database/media erasure. It does not close any T168 reviewer row.

## Candidate source hashes

| Source | SHA-256 |
| --- | --- |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/AggregateService.kt` | e52c8df7a79aca5ada50652de3d492aa80bda9e7dd3a84a12da74f216564bfba |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` | 8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8 |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt` | 789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c |
