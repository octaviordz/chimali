# host-runs provenance — 2026-12-13

All runs at candidate c90dcff6 + uncommitted T181 test-only additions, host JVM (Windows, Gradle 9.6.0).

## VaultCommandOwnershipTest (uncommitted test source — hash-bound here)

- Source: `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/vault/VaultCommandOwnershipTest.kt`
- Source copy: `VaultCommandOwnershipTest.kt` (this directory); SHA-256 `9d52492ba056213afc3cfb78046b14dec513fd7de736b95ba91ffb247092003c`
- Command: `./gradlew.bat :core:domain:testAndroidHostTest --tests "*VaultCommandOwnershipTest*" --console=plain` → BUILD SUCCESSFUL, 3/3 tests, 0 failures/errors/skips
- Report: `TEST-com.chimali.core.domain.eventsourcing.vault.VaultCommandOwnershipTest.xml`
- Status: uncommitted test-only addition; production sources unchanged.

## core:security host runs

- Command: `./gradlew.bat :core:security:testAndroidHostTest --tests "*HdkP256Test*" --tests "*HdkTypesOwnershipTest*" --tests "*SecurityApiOwnershipContractTest*" --tests "*MasterSeedGeneratorContractTest*" --console=plain` → BUILD SUCCESSFUL
- Reports: `TEST-com.chimali.core.security.hdkeys.HdkP256Test.xml` (6/6), `TEST-com.chimali.core.security.api.HdkTypesOwnershipTest.xml` (2/2), `TEST-com.chimali.core.security.impl.SecurityApiOwnershipContractTest.xml` (3/3); `MasterSeedGeneratorContractTest` produced no XML under the filter (recorded, not claimed).
