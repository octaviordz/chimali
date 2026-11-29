# Candidate 3b core-common and Vault host suites — 2026-11-22

## Exact candidate and procedure

- Commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Worktree: clean detached checkout; ignored build outputs only.
- Command: `.\gradlew.bat :core:common:testAndroidHostTest :feature:vault:testDebugUnitTest --console=plain --no-daemon --rerun-tasks`.
- Host: Windows; Gradle 9.6.0; JDK 25. Gradle result: `BUILD SUCCESSFUL`; 71 tasks executed.

## Results

- `:core:common:testAndroidHostTest`: 51 tests across 9 reports; 0 failures/errors/skips.
- `:feature:vault:testDebugUnitTest`: 99 tests across 23 reports; 0 failures/errors/skips.
- Aggregate: 150 tests across 32 reports; 0 failures/errors/skips.

| Report | Tests | Failures | Errors | Skipped | SHA-256 |
|---|---:|---:|---:|---:|---|
| `core-common/TEST-com.chimali.core.clipboard.AndroidClipboardManagerServiceTest.xml` | 33 | 0 | 0 | 0 | `4E89F54284498271B943BA54AC1BE3BFFEF29B8983D8D4B33DA3875ACFD70CEC` |
| `core-common/TEST-com.chimali.core.common.BuildVariantPrivacyTest.xml` | 1 | 0 | 0 | 0 | `8B6AC756ED8C7B0DEE91B3285D77B8D0D2693829DB781FCFA1509AC1D552E853` |
| `core-common/TEST-com.chimali.core.common.BuildVariantTest.xml` | 1 | 0 | 0 | 0 | `CD79CE8F0162571C3D77544E6A3E730E0724000A91BA62831B98A9FE0F369242` |
| `core-common/TEST-com.chimali.core.common.datastore.CrossPlatformDataStoreTest.xml` | 1 | 0 | 0 | 0 | `661DF3DA1657B9E6A26D7FE482BAFB1500B56783EA579D6D67741C090565E379` |
| `core-common/TEST-com.chimali.core.common.datastore.EncryptionWrapperOwnershipTest.xml` | 4 | 0 | 0 | 0 | `60C26ECA3E1A6AC73F78E386CE376F7522FDE0509631946FA4CFF29628F70638` |
| `core-common/TEST-com.chimali.core.common.datastore.UserPreferencesDataStorePerformanceTest.xml` | 1 | 0 | 0 | 0 | `CE4B072D44D33B452F4E4CA29E099196B669A2A2ADA135232C1668EA910D8CF2` |
| `core-common/TEST-com.chimali.core.common.datastore.UserPreferencesDataStoreTest.xml` | 1 | 0 | 0 | 0 | `21CF32E1E6D9D443F356C56750F26B17A91E8F1EFF3CB98988BD531A68300602` |
| `core-common/TEST-com.chimali.core.common.datastore.UserPreferencesSerializerTest.xml` | 5 | 0 | 0 | 0 | `F0376DEC5911524B5A79233D18CF2A0546811246D6E871C959A2CFC4812C884E` |
| `core-common/TEST-com.chimali.core.common.result.FunctionalCatchingPrivacyTest.xml` | 4 | 0 | 0 | 0 | `41215BB34EAC88A6264568D75FAB07081014105B1F0AAB6BB584A6290B947B23` |
| `vault/TEST-com.chimali.feature.vault.api.VaultItemMemoryTest.xml` | 1 | 0 | 0 | 0 | `7E7F6DF375A77BC6C5505A0EBE6420B2A5B1E68EDC02AF76FCB912E7B5DA817D` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.CreditCardCryptoTest.xml` | 1 | 0 | 0 | 0 | `63436249CC3DA0B97EFCD32FE07B6E3E084629B9950A07A0C88F2DA6672535AB` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.PasswordCryptoTest.xml` | 1 | 0 | 0 | 0 | `D979663822FD2A066CA5F38286C2D285471F8E596A6CF4D092DD34925E187428` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.SecureNoteCryptoTest.xml` | 1 | 0 | 0 | 0 | `35F5E40DBD49C4F9AECC931EB9B9326F51144E58461EE5CA9DE847DA4FF7910D` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCancellationCleanupTest.xml` | 1 | 0 | 0 | 0 | `49F7C54530B988E2082083BFBCEFE7E197BBF07918A77B64F92A3F426CBA3C34` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoOwnershipTest.xml` | 9 | 0 | 0 | 0 | `C631212E378FC56185F7B43C499F6C20AE28A2A06C26207C6FDDB34E78FEA0C8` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.VaultCryptoServiceTest.xml` | 8 | 0 | 0 | 0 | `4FD5659B571D6AE95E3796710EEA8FBE39010723DF0FDB5AAD7553D664E5EE49` |
| `vault/TEST-com.chimali.feature.vault.internal.crypto.VaultPayloadCodecTest.xml` | 12 | 0 | 0 | 0 | `EC2F01D149BD42827521AFCDEC4075474356571C5F1B48C26D1E4D792791E9F1` |
| `vault/TEST-com.chimali.feature.vault.internal.payload.PayloadCopyOwnershipTest.xml` | 2 | 0 | 0 | 0 | `31CF996F2345C15484AF4984702BE9BA2A222EAD58DC317E486F8AC20F9C1D03` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml` | 13 | 0 | 0 | 0 | `4C2FFB22CF280F8CC5D9569C1B91BB5596D30600638D70B5F3537C7C497B5DF4` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultDetailOwnershipTest.xml` | 6 | 0 | 0 | 0 | `370A057824D8C2A800FBBB2EAAC0497ED1B79ACDD162EF048D60984F4E81D75B` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest.xml` | 1 | 0 | 0 | 0 | `C5D7440DE8E8D8D3D68F01576EE980E1B7B93E1E24C7C61AA863766735EB6E29` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml` | 2 | 0 | 0 | 0 | `F58A9C5180A4CCB2308A8366F50407D4748498861C902651E78F50EDF82A186F` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultSubmissionOwnershipTest.xml` | 6 | 0 | 0 | 0 | `83C94D16F89C0C921ACF0C696D164E968926DC8074265694D2D5D70DB7640553` |
| `vault/TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml` | 19 | 0 | 0 | 0 | `1605A88BDBAB1ADA80BDD0D9442C476F6F1444CD19921BB8ACC8A5DDF6F6B6A5` |
| `vault/TEST-com.chimali.feature.vault.model.CustomFieldPrivacyTest.xml` | 1 | 0 | 0 | 0 | `BDC768776502F009BD1D806B897C83351F3FC29B79A530B77E1607885EA63D58` |
| `vault/TEST-com.chimali.feature.vault.ui.ComposeSecretRetentionTest.xml` | 1 | 0 | 0 | 0 | `8C11D664193B4EC941D9B1749DF03C640D3A71944463C4A38B3A8228894326D1` |
| `vault/TEST-com.chimali.feature.vault.ui.DraftOwnershipTest.xml` | 4 | 0 | 0 | 0 | `BF57DFEFBB6153A679BC14DF98671BB422D3E7403A0A1B5D13C08D75CE7AB683` |
| `vault/TEST-com.chimali.feature.vault.ui.MutableDraftFieldTest.xml` | 4 | 0 | 0 | 0 | `CEB0ECA9B135B1287165746335161EAFB2C35BFEF488939E95D9B192748E6BA9` |
| `vault/TEST-com.chimali.feature.vault.ui.navigation.VaultDestinationsTest.xml` | 1 | 0 | 0 | 0 | `3CBE67E7972D2296A97A331A9F5C3FAEC68B90EDCDE92534031AC05067DA1609` |
| `vault/TEST-com.chimali.feature.vault.ui.navigation.VaultEditingPayloadCleanupTest.xml` | 1 | 0 | 0 | 0 | `C0BFB61F1196C28A0716648F521C5C77CCE10CF6F1E9A80A5C4AB05406FD64D5` |
| `vault/TEST-com.chimali.feature.vault.ui.SecretRenderingAdapterTest.xml` | 2 | 0 | 0 | 0 | `F7B0BBC5B03893574E1AD6F2CB7174134A66D7B030EAC3608826D2D5888B8C5A` |
| `vault/TEST-com.chimali.feature.vault.ui.VaultInputPolicyTest.xml` | 2 | 0 | 0 | 0 | `5E26F629DF857EC15A9EAAF5979CD02092CCBBACEF4685823850F1052B677A3C` |

## Limits

These complete module host suites establish only their executed assertions. They do not close all-owner terminal-outcome mapping, Android physical behavior, iOS runtime, external provider/native retention or heap-root absence. T121 remains open. No product source or frozen candidate changed.
