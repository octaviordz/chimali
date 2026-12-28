# Recovering the credential-render build inputs

All 16 packet input bindings were checked against raw Git objects. Use the indicated commit and path for tracked inputs. For recorded untracked inputs, use the exact file retained under the linked evidence path. Verify each recovered SHA-256 against the corresponding source binding table.

## Candidate `67d2e5a5715bb80428eff323efe4e35eacfb5057`

[Source bindings](t181-credential-component-render-asus-api35-67d2e5a5-20261218/source-bindings.csv)

| File | Recovery |
| --- | --- |
| `CredentialComponents.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialComponents.kt` at this candidate |
| `CredentialListScreen.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt` at this candidate |
| `CredentialManagementViewModel.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt` at this candidate |
| `PasskeyCredential.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt` at this candidate |
| `SensitiveText.kt` | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt` at this candidate |
| `CredentialListRenderBoundaryDeviceTest.kt` | [Retained evidence file](t181-paired-event-transport-67d2e5a5-20261218/source/untracked/CredentialListRenderBoundaryDeviceTest.kt) |
| `LookupTraceSinkPrivacyDeviceTest.kt` | [Retained evidence file](t181-paired-event-transport-67d2e5a5-20261218/source/untracked/LookupTraceSinkPrivacyDeviceTest.kt) |
| `BluetoothHidTransportPairedEventDeviceTest.kt` | [Retained evidence file](t181-paired-event-transport-67d2e5a5-20261218/source/untracked/BluetoothHidTransportPairedEventDeviceTest.kt) |

## Candidate `099d315f36e85ce55b224a3b1ffa3fe527c065b9`

[Source bindings](t181-credential-render-followup-099d315-asus-api35-20261218/source-bindings.csv)

| File | Recovery |
| --- | --- |
| `CredentialComponents.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialComponents.kt` at this candidate |
| `CredentialListScreen.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt` at this candidate |
| `CredentialManagementViewModel.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt` at this candidate |
| `PasskeyCredential.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt` at this candidate |
| `SensitiveText.kt` | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/SensitiveText.kt` at this candidate |
| `CredentialListRenderBoundaryDeviceTest.kt` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListRenderBoundaryDeviceTest.kt` at this candidate |
| `LookupTraceSinkPrivacyDeviceTest.kt` | [Retained evidence file](t181-paired-event-transport-67d2e5a5-20261218/source/untracked/LookupTraceSinkPrivacyDeviceTest.kt) |
| `BluetoothHidTransportPairedEventDeviceTest.kt` | [Retained evidence file](t181-paired-event-transport-67d2e5a5-20261218/source/untracked/BluetoothHidTransportPairedEventDeviceTest.kt) |

The untracked inputs remain part of the historical build record. Their recovery does not establish a clean-checkout build.
