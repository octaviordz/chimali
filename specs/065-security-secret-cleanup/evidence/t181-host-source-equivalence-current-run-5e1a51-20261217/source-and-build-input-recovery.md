# Recover the historical host run inputs

All 39 source and build input snapshots match Git commit `5e1a51dcc3f596cfb893f6177d5b914079ed129f` byte for byte. Export the repository paths as raw bytes to the packet snapshot paths recorded below and verify the SHA-256 values in `source-bindings.json` and `build-input-bindings.json`. Full packet verification also requires the original console transcript and archive.

| Repository path | Packet snapshot |
| --- | --- |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/database/DatabaseSchemaTest.kt` | `candidate-source/00-DatabaseSchemaTest.kt` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/Fido2RepositoryImplFlowOwnershipTest.kt` | `candidate-source/01-Fido2RepositoryImplFlowOwnershipTest.kt` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImplCredentialFlowOwnershipTest.kt` | `candidate-source/02-Fido2ServiceImplCredentialFlowOwnershipTest.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/RelyingPartyDao.kt` | `candidate-source/03-RelyingPartyDao.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt` | `candidate-source/04-CredentialRepositoryImpl.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2RepositoryImpl.kt` | `candidate-source/05-Fido2RepositoryImpl.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt` | `candidate-source/06-PasskeyCredential.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/CredentialRepository.kt` | `candidate-source/07-CredentialRepository.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/Fido2Repository.kt` | `candidate-source/08-Fido2Repository.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/Fido2Service.kt` | `candidate-source/09-Fido2Service.kt` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImpl.kt` | `candidate-source/10-Fido2ServiceImpl.kt` |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/database/Fido2DatabaseCleanup.kt` | `candidate-source/11-Fido2DatabaseCleanup.kt` |
| `feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/Fido2Database.sq` | `candidate-source/12-Fido2Database.sq` |
| `app/build.gradle.kts` | `build-inputs/000-build.gradle.kts` |
| `build.gradle.kts` | `build-inputs/001-build.gradle.kts` |
| `core/common/build.gradle.kts` | `build-inputs/002-build.gradle.kts` |
| `core/crdt/build.gradle.kts` | `build-inputs/003-build.gradle.kts` |
| `core/data/build.gradle.kts` | `build-inputs/004-build.gradle.kts` |
| `core/database/build.gradle.kts` | `build-inputs/005-build.gradle.kts` |
| `core/domain/build.gradle.kts` | `build-inputs/006-build.gradle.kts` |
| `core/security/build.gradle.kts` | `build-inputs/007-build.gradle.kts` |
| `core/ui/build.gradle.kts` | `build-inputs/008-build.gradle.kts` |
| `feature/authenticator/build.gradle.kts` | `build-inputs/009-build.gradle.kts` |
| `feature/editor/build.gradle.kts` | `build-inputs/010-build.gradle.kts` |
| `feature/fido2/build.gradle.kts` | `build-inputs/011-build.gradle.kts` |
| `feature/onboarding/build.gradle.kts` | `build-inputs/012-build.gradle.kts` |
| `feature/settings/build.gradle.kts` | `build-inputs/013-build.gradle.kts` |
| `feature/vault/build.gradle.kts` | `build-inputs/014-build.gradle.kts` |
| `gradle.properties` | `build-inputs/015-gradle.properties` |
| `gradle/libs.versions.toml` | `build-inputs/016-libs.versions.toml` |
| `gradle/wrapper/gradle-wrapper.jar` | `build-inputs/017-gradle-wrapper.jar` |
| `gradle/wrapper/gradle-wrapper.properties` | `build-inputs/018-gradle-wrapper.properties` |
| `gradlew.bat` | `build-inputs/019-gradlew.bat` |
| `macrobenchmark/build.gradle.kts` | `build-inputs/020-build.gradle.kts` |
| `settings.gradle.kts` | `build-inputs/021-settings.gradle.kts` |
| `tools/hdk-coverage.init.gradle` | `build-inputs/022-hdk-coverage.init.gradle` |
| `tools/t003-baseline/evidence-2026-10-15/coverage/hdk-coverage.init.gradle` | `build-inputs/023-hdk-coverage.init.gradle` |
| `tools/vault-managed-device.init.gradle` | `build-inputs/024-vault-managed-device.init.gradle` |
| `tools/vault-memory-coverage.init.gradle` | `build-inputs/025-vault-memory-coverage.init.gradle` |

## Git recovery verification

All 13 source entries and 26 build-input entries resolve at candidate
`5e1a51dcc3f596cfb893f6177d5b914079ed129f` (tree
`74bd66f8195204095968b0484127be29b6643e24`). For each entry, the blob at
the recorded candidate path matches the binding table, and the raw Git
blob reproduces the recorded SHA-256. The 39 snapshots can therefore be
recovered without storing a second copy. This check verifies source and
build-input recovery only. It does not rerun the tests.

## Original transfer archive

The local original ZIP matches its recorded SHA-256
`d34162be2d2dd8dbba7f6dc4d7126b0cabef776a66ca48ade0e7f164f9eb466c`
and passed the ZIP CRC check. All 52 manifest payloads matched both the
archive and the extracted files. The 53rd archive member is the original
manifest (SHA-256 `1e60e466bee19af7fff63ec54c883c11528d9cabfe5fc86d9177215492420d1f`).
The recovery note was added after sealing and is outside the archive.

The committed packet files and the 39 original Git blobs preserve the
member bytes. Recovering those bytes does not reproduce the original
ZIP container or its hash. Retain the original container wherever the
transfer verifier must validate its exact identity.
