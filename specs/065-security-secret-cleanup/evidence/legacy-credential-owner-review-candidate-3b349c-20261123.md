# Candidate 3b legacy credential API scope review — 2026-11-23

- Candidate commit/tree: 3b349c903db7fa495133d29e71d9ebc802980ef0 / ea09d615a0386bf9ac4aef64b3356173d00e0774.
- Usage rows scoped: U-CORE-LEGACY-CREDENTIAL-FIXTURE-001, U-CORE-LEGACY-CREDENTIAL-MODEL-001, U-CORE-LEGACY-CREDENTIAL-REPOSITORY-API-001, U-CORE-LEGACY-CREDENTIAL-USECASE-API-001, U-CORE-LEGACY-CREDENTIAL-VALIDATOR-001, U-CORE-LEGACY-ENCRYPTED-STRING-001.
- Exact candidate source SHA-256 values:

| Source path | SHA-256 |
|---|---|
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/Credential.kt | 2eadfa22db9689dbdfae607ec6b47f7d75db1e48f0c173639c7bb3f3189310af |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/CredentialRepository.kt | abc565be6e34ef3eb9cbcb0f538c0de562ee7b1ef0a837ac2d28d9519c69e89f |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/usecase/credential/CredentialUseCases.kt | ceb1ed7d446735ae24665f332ec6babff2a358b6bbac7eea5dc6e583dd134a38 |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/validation/Validator.kt | 7bed2e96187bc0601d549b37090e5a1fbced9702fd0f21842a4fa1041accaa0d |
| core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/ValueObjects.kt | 0727ed48d4928968e4bd84efa60d7f3f885fdaa58745fc291ee83b7f60ac8d8c |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/util/TestDataFactory.kt | f6dd0d0476caeda56c60ff6e8eea22a7a80d27d98a2857a5b2b554a4fc3f04c9 |
| core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/CredentialDiagnosticPrivacyTest.kt | 6db39c8daabaee7ea58f4bc4c77a1a639cce7f3eceb25df8175ca48a7b57384c |

## Candidate source and build-scope findings

Credential is a serializable data class containing title, username, password wrapper, URL, notes, and tags as immutable String values. Its generic toString() returns a fixed redacted label. EncryptedString is a serializable inline wrapper around String and its toString() also returns a fixed redacted label. The validator reads title/username; the repository interface and use cases transfer Credential values. The test factory creates only fixed synthetic fixture strings.

The core:domain commonMain files remain included in the candidate build. A source scan of candidate app, feature, and core production roots found no imports or callsites for these exact legacy Credential, CredentialRepository, CredentialValidator, or EncryptedString APIs outside core:domain; the observed references are the legacy declarations/use cases and test sources. No in-repository Koin binding or production implementation for this legacy repository was found. This supports no in-repository product callsite located, not a claim that external consumers cannot use the public APIs.

## Candidate host assertion

The exact candidate host suite includes CredentialDiagnosticPrivacyTest, 1/1 passing. XML SHA-256: 7103FEDE7F40EF5731DE8824252C2130E0FDA6345491C36D083EC8F2C96405BA. The test supplies synthetic ID, title, username, password, URL, notes, and tag markers and asserts the Credential and EncryptedString generic diagnostic representations contain none of them.

That assertion addresses generic toString() only. It does not test serializer output, direct field access, every repository/usecase path, external API use, JVM/Native immutable String copies, GC lifetime, persistence, or heap roots. The source scope therefore does not establish erasure for immutable fields and does not close the full per-owner terminal-outcome matrix. T121 remains open.