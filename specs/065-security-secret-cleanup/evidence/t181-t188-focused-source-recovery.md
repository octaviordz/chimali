# T181 and T188 focused packet source recovery

The original packet binding tables and manifests identify the sources below. For the 22 tracked snapshot entries, retrieving the raw Git blob at the candidate path reproduced the packet SHA-256 and the recorded Git blob ID.

## t181-legacy-service-flow-67d2e5a5-20261218

Candidate `67d2e5a5715bb80428eff323efe4e35eacfb5057`. See [source bindings](t181-legacy-service-flow-67d2e5a5-20261218/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/Fido2Service.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/Fido2Service.kt` |
| `source/Fido2ServiceImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImpl.kt` |
| `source/Fido2ServiceImplCredentialFlowOwnershipTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImplCredentialFlowOwnershipTest.kt` |
| `source/Fido2RepositoryImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2RepositoryImpl.kt` |

## t181-paired-event-transport-67d2e5a5-20261218

Candidate `67d2e5a5715bb80428eff323efe4e35eacfb5057`. See [source bindings](t181-paired-event-transport-67d2e5a5-20261218/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/BluetoothHidTransportImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt` |

## t181-t188-flow-ownership-review-3bd71ccc-20261216

Candidate `3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e`. See [source bindings](t181-t188-flow-ownership-review-3bd71ccc-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/Fido2ServiceImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImpl.kt` |
| `source/Fido2Service.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/Fido2Service.kt` |
| `source/Fido2RepositoryImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2RepositoryImpl.kt` |
| `source/Fido2Repository.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/Fido2Repository.kt` |
| `source/CredentialRepository.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/CredentialRepository.kt` |
| `source/Fido2ServiceImplCredentialFlowOwnershipTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImplCredentialFlowOwnershipTest.kt` |

## t181-t188-search-credentials-cancellation-review-3bd71ccc-20261216

Candidate `3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e`. See [source bindings](t181-t188-search-credentials-cancellation-review-3bd71ccc-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/SearchCredentialsUseCase.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/SearchCredentialsUseCase.kt` |
| `source/SearchCredentialsUseCaseOwnershipTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/SearchCredentialsUseCaseOwnershipTest.kt` |

## t181-t188-truncated-snapshot-review-r2-1fc87f4e-20261216

Candidate `1fc87f4e4a42633b95bc5bb07470953f42e4d61c`. See [source bindings](t181-t188-truncated-snapshot-review-r2-1fc87f4e-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/SensitiveJsonFields.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/SensitiveJsonFields.kt` |
| `source/feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeySnapshotRepositoryImpl.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeySnapshotRepositoryImpl.kt` |
| `source/feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt` |

## t188-bouncycastle-loader-review-0479fb54-20261216

Candidate `0479fb546f3c739feb53e029f31bb8d0eb3ec728`. See [source bindings](t188-bouncycastle-loader-review-0479fb54-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/BouncyCastleLoader.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` |
| `source/BouncyCastleLoaderDiagnosticsTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoaderDiagnosticsTest.kt` |

## t188-fido-startup-log-order-review-6a3f8af-20261216

Candidate `6a3f8af56b24f132a02f204b41b0a3835d06f569`. See [source bindings](t188-fido-startup-log-order-review-6a3f8af-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/Fido2Initializer.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` |
| `source/Fido2StartupSequenceTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/Fido2StartupSequenceTest.kt` |

## t188-fido-startup-writer-config-review-bf38c92-20261216

Candidate `bf38c92d2334794ebfe8b35cb7928a8059fb7a12`. See [source bindings](t188-fido-startup-writer-config-review-bf38c92-20261216/source-bindings.csv).

| Snapshot path | Candidate path |
| --- | --- |
| `source/Fido2Initializer.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` |
| `source/Fido2StartupSequenceTest.kt` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/Fido2StartupSequenceTest.kt` |

## Paired-event untracked inputs

These three snapshots match the packet manifest. The packet records them as untracked build inputs. The paths below identify identical retained copies for recovery.

| Snapshot path | Repository path for recovery |
| --- | --- |
| `source/untracked/BluetoothHidTransportPairedEventDeviceTest.kt` | `specs/065-security-secret-cleanup/evidence/t181-paired-event-transport-67d2e5a5-20261218/source/untracked/BluetoothHidTransportPairedEventDeviceTest.kt` |
| `source/untracked/LookupTraceSinkPrivacyDeviceTest.kt` | `specs/065-security-secret-cleanup/evidence/t181-paired-event-transport-67d2e5a5-20261218/source/untracked/LookupTraceSinkPrivacyDeviceTest.kt` |
| `source/untracked/CredentialListRenderBoundaryDeviceTest.kt` | `specs/065-security-secret-cleanup/evidence/t181-paired-event-transport-67d2e5a5-20261218/source/untracked/CredentialListRenderBoundaryDeviceTest.kt` |

## Flow ownership and search cancellation packet replay

The committed `t181-t188-flow-ownership-review-3bd71ccc-20261216.zip` and `t181-t188-search-credentials-cancellation-review-3bd71ccc-20261216.zip` both passed their embedded verifiers after isolated extraction. Run each extracted `verify_packet.py --repository <checkout>` with the candidate Git objects available and leave the archive beside the extracted directory for the flow verifier. The checks covered manifests, candidate trees and source bindings, retained JUnit and Gradle records, and the nested T224 archive. No workloads were rerun.
