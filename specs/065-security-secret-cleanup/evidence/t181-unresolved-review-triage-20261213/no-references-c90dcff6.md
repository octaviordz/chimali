# T181 no-references artifact — candidate c90dcff66996510ae0f74a2b2fbf94654fe0fc55

Generated 2026-12-13 (v3 — per-pattern breakdown). `git grep -l <pattern> <commit>`
run over the whole tree; matches filtered to source files only (app/, core/,
feature/, data/, domain/, ui/, macrobenchmark/, benchmark/, shared/, tools/
with .kt/.kts/.java/.xml/.pro). Docs/specs/evidence mentions are out of scope.

## U-CORE-PASSKEY-REPOSITORY-API-001
- removed: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/repository/PasskeyRepository.kt`
- qualified pattern `com.chimali.core.domain.repository.PasskeyRepository`: **0** references
- simple-name pattern `PasskeyRepository`: **0** additional files

## U-CORE-PASSKEY-SERVICE-API-001
- removed: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/service/Fido2Service.kt`
- qualified pattern `com.chimali.core.domain.service.Fido2Service`: **0** references
- simple-name pattern `Fido2Service`: **6** additional files
  - app/proguard-rules-leakcanary.pro
  - app/src/androidTest/kotlin/com/chimali/ProductionAppProcessRestartTest.kt
  - feature/fido2/build.gradle.kts
  - feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/Fido2Service.kt
  - feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImpl.kt
  - feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/RegistrationPromptViewModel.kt
- note: Simple-name hits are the still-present com.chimali.fido2.domain.service.Fido2Service (different package) plus build/test mentions; zero qualified com.chimali.core.domain.service.Fido2Service references.

## U-CORE-PASSKEY-USECASE-API-001
- removed: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/usecase/passkey/PasskeyUseCases.kt`
- qualified pattern `com.chimali.core.domain.usecase.passkey`: **0** references
- simple-name pattern `PasskeyUseCases`: **0** additional files

## U-CORE-PASSKEY-DIAGNOSTIC-OWNER-001
- removed: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/Passkey.kt`
- qualified pattern `com.chimali.core.domain.model.Passkey`: **0** references

## U-CORE-PASSKEY-ID-DIAGNOSTIC-OWNER-001
- removed: `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/PasskeyId.kt`
- qualified pattern `com.chimali.core.domain.valueobject.PasskeyId`: **0** references
- simple-name pattern `PasskeyId`: **1** additional files
  - app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt
- note: Only simple-name hit is substring "SyntheticPasskeyIdentityOwners" in LeakCanaryMnemonicOwnerTest — not the removed PasskeyId class.

## U-CORE-PASSKEY-DIAGNOSTIC-TEST-001
- removed: `core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/PasskeyTest.kt`
- qualified pattern `com.chimali.core.domain.model.PasskeyTest`: **0** references
- simple-name pattern `PasskeyTest`: **0** additional files

## U-FIDO-CREDENTIAL-SELECTION-DIALOG-001
- removed: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/CredentialSelectionDialog.kt`
- qualified pattern `CredentialSelectionDialog`: **0** references

## Verdict
**7/7** removed symbols have zero *qualified* candidate-source references at c90dcff6.
Simple-name hits are same-named classes in other packages or substring noise
(annotated per row). This substantiates removal-by-absence; it does not upgrade
any disposition — independent reassessment is still required.