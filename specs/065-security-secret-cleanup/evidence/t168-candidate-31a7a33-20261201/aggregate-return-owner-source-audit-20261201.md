# Aggregate returned-state consumer source audit

Date: 2026-12-01  
Candidate: `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e`  
Tree: `b0318380cb0466f59bf8ece7be91c73a81570a03`

## Scope and findings

The `AggregateService` contract transfers successful `getState` and `execute` results to the caller, which must erase sensitive mutable state at terminal use. Source inspection covered all production aggregate-service consumers found in the repository:

- `VaultRepositoryImpl.saveItem` clears a successful `VaultState` in `finally`, clears command-owned buffers in an enclosing `finally`, and clears the input `VaultItem` in the outer `finally`.
- `VaultRepositoryImpl.deleteItem` clears a successful returned `VaultState` in `finally`; failed results transfer no state.
- `CredentialRepositoryImpl.saveCredential`, `deleteCredential`, `updateSignCount`, and `updateLastUsedAt` each clear any successful returned `PasskeyState` through `aggregateResult.getOrNull()?.eraseSensitiveMetadata()` in `finally`.

No additional missing returned-state cleanup was found in these production consumers. This is an implementation-author source audit limited to these aggregate call paths. It is not an independent security review, a test result, or evidence of heap/provider/native/database/media erasure. It does not close any T168 reviewer row.

## Candidate source hashes

| Source | SHA-256 |
| --- | --- |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/AggregateService.kt` | e52c8df7a79aca5ada50652de3d492aa80bda9e7dd3a84a12da74f216564bfba |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` | 8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8 |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt` | 789b70cb0e5a6573bdf6cf5fdb14d2af9a76b0b7836502f6b3a4a102fe4a627c |
