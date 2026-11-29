# Candidate 3b full FIDO Android host suite — 2026-11-22

## Exact candidate and procedure

- Commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Worktree: clean detached checkout at `D:\octav\source\repos\.worktrees\chimali\feature065-candidate-3b349c`; build outputs are ignored and the tracked worktree remained clean.
- Command: `.\gradlew.bat :feature:fido2:testAndroidHostTest --console=plain --no-daemon --rerun-tasks`.
- Host: Windows; Gradle 9.6.0; JDK 25.
- Gradle result: `BUILD SUCCESSFUL`; 56 tasks executed.

## Aggregate results

- 1,369 tests across 175 XML reports.
- Failures: 0; errors: 0; skipped: 0.
- This is the complete `:feature:fido2:testAndroidHostTest` task output from the exact candidate checkout.

## Retained XML reports

| Report | Tests | Failures | Errors | Skipped | SHA-256 |
|---|---:|---:|---:|---:|---|
| `TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml` | 43 | 0 | 0 | 0 | `EEBDE4FEB70E59C4DEBC495A641A9212A008B1BE34563C15EA7DCE388794D8D8` |
| `TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml` | 1 | 0 | 0 | 0 | `8190A08BB67457DB0FAF548BD07F26F4145572B04E1AC3FEB2F43DE45C17DDE9` |
| `TEST-com.chimali.fido2.bluetooth.BluetoothHidDeviceWrapperIncomingReportTest.xml` | 32 | 0 | 0 | 0 | `F89F5786C17C55AC7897946D27247E86C06F96EF3EED5DA3F5A436CE68C7BC59` |
| `TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml` | 1 | 0 | 0 | 0 | `DED7911CC7EEDC78169821C5DD0E0F2C59E090D6F4F6D06FE287526D5DB6CD13` |
| `TEST-com.chimali.fido2.bluetooth.BluetoothHidWarmRegistrationStressTest.xml` | 1 | 0 | 0 | 0 | `CCA3A3EF256976E6BAA72070A8F89D046E744BC38A0B57AAE4A84DFC8C74F221` |
| `TEST-com.chimali.fido2.bluetooth.HidReportParserTest.xml` | 20 | 0 | 0 | 0 | `C6075E77445B9E4C3AD5FAF0CC553309795A417B0F9683F57D00819171C957C7` |
| `TEST-com.chimali.fido2.ctap2.Ctap2AttestationStatementTest.xml` | 8 | 0 | 0 | 0 | `9D2BBC68A24D7A040B2E71BF414AC260A74A512458E22AB412ACB828BCCC2058` |
| `TEST-com.chimali.fido2.ctap2.Ctap2Fido21FlagsTest.xml` | 6 | 0 | 0 | 0 | `61032D12F491C6465AFA3D9B82873BBAFEEA4179D0BA5C5A15EEEF80A5A9C28A` |
| `TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerPrfTest.xml` | 9 | 0 | 0 | 0 | `C042758BC3BF662C4123AB8D5FA9A916BCBB18D877CB8929C5EDFC949B506A89` |
| `TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml` | 20 | 0 | 0 | 0 | `40D33224F4F98404C712E37CAD9E8F4E6706816BC24F01D090D16888E469E0CB` |
| `TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHeadlessTest.xml` | 2 | 0 | 0 | 0 | `F20DD510157DAA9DE57E409C3626A2E0E6946A6280078EB8BA5659F6EB853E3D` |
| `TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionLockTest.xml` | 2 | 0 | 0 | 0 | `34BDBFF0C1AF74C0575D3CD18CE7BFCE6F1B98CBD2DFEDB5A0905EBB65613A13` |
| `TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionMalformedSelectorTest.xml` | 3 | 0 | 0 | 0 | `079873B1F8CA134712A25C315CA36C49B0F88B7D591FBD70D2ACF6CC9EC06D1E` |
| `TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerAlgorithmTest.xml` | 6 | 0 | 0 | 0 | `0B59475368950EDD3121A12ACC588360116E93603436A67E5D5E5DE12C86FD53` |
| `TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml` | 25 | 0 | 0 | 0 | `221F3D5CA5BC8868EBD5247284305FEFAB1E274AB715F4CD9D4803D50F06657D` |
| `TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialPrfInputTest.xml` | 2 | 0 | 0 | 0 | `240DB68EA473E86450555E714F0D66C21674013009041742CB142D97F8D5B085` |
| `TEST-com.chimali.fido2.ctap2.Ctap2ProtocolTest.xml` | 11 | 0 | 0 | 0 | `AB5A1D0E460DFCB196B7929D41C12DECB4DF78FBCBA72A37C091116711E3FA12` |
| `TEST-com.chimali.fido2.ctap2.Ctap2TimeoutPropagationTest.xml` | 7 | 0 | 0 | 0 | `ABD4DA62E4BBBFE7A60B7DD437C26F93D92874F6FB0F4250603F82F8C8D2C80C` |
| `TEST-com.chimali.fido2.ctap2.Ctap2WindowsCompatibilityTest.xml` | 2 | 0 | 0 | 0 | `35729D312876D60304DBD0529A4CF96A97DCFA9C32B656EE6AB7CC1E80A75A06` |
| `TEST-com.chimali.fido2.data.crypto.CborCodecTest.xml` | 20 | 0 | 0 | 0 | `3435F5A8096BC0B12B8FDB38349D427352EE40A9CFF88CD78E7990B2CB6386BC` |
| `TEST-com.chimali.fido2.data.crypto.CryptoOperationsTest.xml` | 2 | 0 | 0 | 0 | `458287740509F64A4F4B0CCF4B18751FF9EAB71982D969116F6B72B3AED9EAFA` |
| `TEST-com.chimali.fido2.data.crypto.CryptoUtilsTest.xml` | 4 | 0 | 0 | 0 | `E4A57885B17BFA8CC4FE0C4EAC9037A37F9D814C888A846AF5A2D6FEEB5B4734` |
| `TEST-com.chimali.fido2.data.crypto.Fido2CryptoServiceTest.xml` | 12 | 0 | 0 | 0 | `2E4F60B947124D0956D87414E02E62640E69225C8D7A063165F1FC208D99004E` |
| `TEST-com.chimali.fido2.data.crypto.HdkKeyPairCopyOwnershipTest.xml` | 2 | 0 | 0 | 0 | `0D704A653AB360C0A62D21905F52568219D7D8A2E07AB191DFF490A0C284EDB6` |
| `TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml` | 5 | 0 | 0 | 0 | `2BA0A5FCF96007E36AAA87B754A5ABF7DFEE03BE93E194EF12EE947BE7CD1026` |
| `TEST-com.chimali.fido2.data.crypto.PostQuantumCryptoTest.xml` | 12 | 0 | 0 | 0 | `07E1BE2BCA9F22DA6B2CE8C3C910F80EEC9E6653064CFF1E1521AAB2D5E49EA8` |
| `TEST-com.chimali.fido2.data.crypto.PqcSigningTest.xml` | 8 | 0 | 0 | 0 | `6A5C44291A88668A4A4E5364710C5CA0797777163D2252D14E217B4DAFE72BF6` |
| `TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationTest.xml` | 9 | 0 | 0 | 0 | `3CEE58DD13F964CA6406CAF85701A154260898C9A92355C10BA8E2A9D5D9107E` |
| `TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationZeroingTest.xml` | 1 | 0 | 0 | 0 | `61E80AD13AC0D3CE887D9A2CE025E12EA7E6E8FA784D44FCB05828396666ECE0` |
| `TEST-com.chimali.fido2.data.crypto.PublicKeyDecoderTest.xml` | 8 | 0 | 0 | 0 | `34B597AF4CE93B2B1A6B63EB7E8989C92E25EE482840AB0138D44C37D03C3980` |
| `TEST-com.chimali.fido2.data.crypto.WalletMasterSeedProviderTest.xml` | 16 | 0 | 0 | 0 | `3538F9D06654A8615290D49ACB6C13B51D864D70154744056E753D6E461E676A` |
| `TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$GetOperations.xml` | 1 | 0 | 0 | 0 | `308F67C5C28AEA077BF38AF9BCD06DFCCC5DD0536E092C20841080B1CB48F6B5` |
| `TEST-com.chimali.fido2.data.dao.PasskeyCredentialDaoTest$InsertUpdateOperations.xml` | 5 | 0 | 0 | 0 | `A9C066137B870244FAAC525FC2950C9876783623D2E1713259505ECAD5EF6B26` |
| `TEST-com.chimali.fido2.data.dao.RelyingPartyConsentOwnershipTest.xml` | 5 | 0 | 0 | 0 | `0B4E329B797210F46D1F431B629246DE1FB702CFB02F50F53AF1099B0C56500D` |
| `TEST-com.chimali.fido2.data.dao.SearchableMetadataDaoTest.xml` | 9 | 0 | 0 | 0 | `DF1E8A6C205B49DC2DC287DEDCAD27137D93BB999F2477BFA1EFACE8FC4E1C4D` |
| `TEST-com.chimali.fido2.data.database.CredentialAuditSchemaTest.xml` | 1 | 0 | 0 | 0 | `63E856FABEAD49682619B6DBE7A980AD6D4C0A9635DA2970D0AE0375617DDB6F` |
| `TEST-com.chimali.fido2.data.database.DatabaseSchemaTest.xml` | 7 | 0 | 0 | 0 | `960F3FCC175F9419F10EADBF177899F25A7D9F81D47A160A8198D73063602506` |
| `TEST-com.chimali.fido2.data.database.Fido2DatabaseCredentialMigrationTest.xml` | 2 | 0 | 0 | 0 | `377D0B4F5C00F4D9683549CD334AF036F0BFC6696A1CE3476FBF1133E6367DC3` |
| `TEST-com.chimali.fido2.data.database.RelyingPartyTimestampInvariantTest.xml` | 3 | 0 | 0 | 0 | `0AAEC0AC347365802DDF0627FFA2772ECB121C1D8E0C39EFCF66E4B3CEBE6D85` |
| `TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml` | 11 | 0 | 0 | 0 | `5270612B1C8F6EEAAC22A832A67D12162B4C7392FB67ADDA2C6858617DA3FEF5` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceImplTest.xml` | 18 | 0 | 0 | 0 | `1C53FAF90F69C4462026CBAB3BC50C70FE92C13B3F14CB38C50F348FAA6C6D93` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateServiceLifecycleTest.xml` | 4 | 0 | 0 | 0 | `22C020961767D36185B199F366D59A419F20F34E374700965B242C3E17F31729` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyAggregateSnapshotValidationTest.xml` | 1 | 0 | 0 | 0 | `625835AADCBE66661EB07F83C4899F1EDA812FB9667AA1962B143FF71249D71F` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventReplayOwnershipTest.xml` | 4 | 0 | 0 | 0 | `43EBF92FD4A73EB35D5DB6A160676B8B303EF03E283AF4CF9AC660EF56B1A44F` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyEventStorageOwnershipTest.xml` | 23 | 0 | 0 | 0 | `A53D76C13474D1AD02C1D518D34933B2631D2A3364EFBBEF8E6A9296B03648DE` |
| `TEST-com.chimali.fido2.data.eventsourcing.PasskeyStateCopyOwnershipTest.xml` | 5 | 0 | 0 | 0 | `F29003167922F3AEA6BDD8B6A8D9A03BB76AA52430851996611056E5E42C36E5` |
| `TEST-com.chimali.fido2.data.mapper.AuditTimestampMappingTest.xml` | 5 | 0 | 0 | 0 | `F6E4907E86F45198EB0D53D4C5E58B14A30C2E928E26BE71B5AC610D0D0697BF` |
| `TEST-com.chimali.fido2.data.mapper.EntityMappersTest.xml` | 31 | 0 | 0 | 0 | `7DC232A4A462E06CBEC4C0B466602726CDCF296776AB7C833F913424A78EAA90` |
| `TEST-com.chimali.fido2.data.repository.CredentialRepositoryConsentFlowOwnershipTest.xml` | 4 | 0 | 0 | 0 | `093ECC4DBBD233C424DF2D2F43F2C44AC6468CD830A0304F218D4AFC1A032434` |
| `TEST-com.chimali.fido2.data.repository.CredentialRepositoryDestructiveBatchTest.xml` | 8 | 0 | 0 | 0 | `8161490720DD8B1866087294167F614D9BDF10CDDAB8660E471ECE321BCA4777` |
| `TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest.xml` | 15 | 0 | 0 | 0 | `2ACDFD1225018002E4934F9D5C144A94CB727275FAE420DE979065FD3E3DF11E` |
| `TEST-com.chimali.fido2.data.repository.CredentialRepositoryImplTest$CredentialManagementTests.xml` | 45 | 0 | 0 | 0 | `A72642212103CB5C090E6EFC55C140FE2B955F526A6298F871565B58B9F52B88` |
| `TEST-com.chimali.fido2.data.repository.CredentialRepositorySearchableMetadataTest.xml` | 17 | 0 | 0 | 0 | `81F2EA84A0FC95D6C31A0C2D389B8AF98D9D81FE6B71565D6A1C1CA9942587B4` |
| `TEST-com.chimali.fido2.data.repository.PairedDeviceRepositoryPrivacyTest.xml` | 1 | 0 | 0 | 0 | `E86C3FEF6CE223CA81E646FAD761878557D3615CA9D43DB420189E4A23849857` |
| `TEST-com.chimali.fido2.data.repository.RelyingPartyRepositoryFlowOwnershipTest.xml` | 7 | 0 | 0 | 0 | `98DEE88E6C5FA37722BC5B7F1DFC265BE075596550CFB9BC757DC71EBDFCBA84` |
| `TEST-com.chimali.fido2.data.repository.SearchableMetadataTestFixtureOwnerCleanupTest.xml` | 1 | 0 | 0 | 0 | `81E3A10686EA541BA3C24E5C34176B002B00D965B32997E3B2D0AF051ACB1D0C` |
| `TEST-com.chimali.fido2.data.repository.TransportPreferenceRepositoryTest.xml` | 11 | 0 | 0 | 0 | `D01040D846A9A9F63FCBD8B4CE6A93E602C34EDD20C1F9CF3852BF634115D329` |
| `TEST-com.chimali.fido2.data.service.CredentialMetadataProtectionServiceOwnershipTest.xml` | 12 | 0 | 0 | 0 | `79E6909DF3B59C2405124C243653ED14E99FB01FC77BDBB17FDA814954EE31C1` |
| `TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml` | 3 | 0 | 0 | 0 | `EF06A59C0DF6A23BE22477304EFD1E8E67CC0DF62DDEC7E1E96596386B052948` |
| `TEST-com.chimali.fido2.data.transport.BleNotificationWriterTest.xml` | 18 | 0 | 0 | 0 | `99224A05D6CAFBEF6DB8F3B11D9D6780320192ACB721B4483B6B3F2425451220` |
| `TEST-com.chimali.fido2.data.transport.BleSessionOwnerTest.xml` | 18 | 0 | 0 | 0 | `63E493A19E2CCFAE93FA4C8F6588C15F8E9D75D67255AB0629C702A37CC9EE64` |
| `TEST-com.chimali.fido2.data.transport.BluetoothHidTransportLifecycleTest.xml` | 20 | 0 | 0 | 0 | `21238343D6CCE11F575983C15B1FF3D9C79A755F2371CB33343F006493DB8566` |
| `TEST-com.chimali.fido2.data.transport.BluetoothHidTransportRequestLifecycleTest.xml` | 53 | 0 | 0 | 0 | `7A685CB0C394456B92726DFA90BF9FA174A414C6E5283004A9DCE4BB2FF11ED2` |
| `TEST-com.chimali.fido2.data.transport.BluetoothHidTransportSessionGenerationTest.xml` | 1 | 0 | 0 | 0 | `C7AF3B1200F074BC5B6FC0C0E8DC0AE402FB52A655E096D237636A68439D1D6B` |
| `TEST-com.chimali.fido2.data.transport.CtapHidCommandDispatcherPrivacyTest.xml` | 4 | 0 | 0 | 0 | `F8D330D6194DFD7AA3C5DF437C3D5E5E796F82408D093C3570FE58FA6D8A0A88` |
| `TEST-com.chimali.fido2.data.transport.CtapHidRequestOwnerTest.xml` | 4 | 0 | 0 | 0 | `169BC88AEFC0B2DEB28DC64ECB68D0A292E2FBF0483BDA45F0C85816358B24A1` |
| `TEST-com.chimali.fido2.data.transport.FidoBleAssertionTest.xml` | 10 | 0 | 0 | 0 | `0C2270F7B497402C1D6528D36F2E0917318EEE6AE5E5F0ECFA5E630F80374518` |
| `TEST-com.chimali.fido2.data.transport.FidoBleCancellationTest.xml` | 7 | 0 | 0 | 0 | `956183BE2FE3109912158216CB7C3F967FD0FDA88819D7B2A3C4A44E0585E221` |
| `TEST-com.chimali.fido2.data.transport.FidoBleFramingTest.xml` | 17 | 0 | 0 | 0 | `B4C725854DA78A79F3B5BD2B1144F9380F235FE3A83D936E848E881BD8FC0D88` |
| `TEST-com.chimali.fido2.data.transport.FidoBleGattContractTest.xml` | 17 | 0 | 0 | 0 | `9E31ED53EF5D0BDC32A8912F1B6B823EA6FB255A9411F46FD3DF4BAE6FA9B4D9` |
| `TEST-com.chimali.fido2.data.transport.FidoBleLifecycleTest.xml` | 17 | 0 | 0 | 0 | `35A625906AF5F08203E651DF10274186648B55B13E55E2208B8009DF79D60D9E` |
| `TEST-com.chimali.fido2.data.transport.FidoBleRecoveryTest.xml` | 7 | 0 | 0 | 0 | `629E2E6AF4EF7EC2D97B3CDBE6ED64970EA82DB24F80789447F5C74893467F65` |
| `TEST-com.chimali.fido2.data.transport.HidReportSenderTest.xml` | 3 | 0 | 0 | 0 | `15DEC648A35A6FDE4DD57FF2D360E31E8915001BB6415026E338AF73FF7A3021` |
| `TEST-com.chimali.fido2.data.transport.NeutralTransportContractTest.xml` | 4 | 0 | 0 | 0 | `E90850583A4596B263F99B4DC8BB7334B511751F371D9DF2A3091120705AD1FA` |
| `TEST-com.chimali.fido2.data.transport.NordicBleAdvertiserControllerTest.xml` | 9 | 0 | 0 | 0 | `040BB890F440CE58F733AA89ABED6D7ABEE6FADC7B2C756FEA1390B443FD2592` |
| `TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionRecoveryTest.xml` | 4 | 0 | 0 | 0 | `28E80157FB8FB08563B60513EA744A2BB0EE751274EB63DBB3CC183CA4DA5BB0` |
| `TEST-com.chimali.fido2.data.transport.ProcessTransportSelectionTest.xml` | 18 | 0 | 0 | 0 | `EC1CF140E4EB2120A4F734F38B17A3746AF03E034C697D9435EF747E4C34EB06` |
| `TEST-com.chimali.fido2.data.transport.RawCtapOperationTest.xml` | 9 | 0 | 0 | 0 | `5ADC52F19877C05A6C5A9045366B8CE92C9AD8B280AA607E3DCE69836C7EE761` |
| `TEST-com.chimali.fido2.data.transport.TransportSelectionCeremonyTest.xml` | 3 | 0 | 0 | 0 | `03463C1EF953BBADEE49DA7433E7483F2459208D4B92C1343FD19488CDF7873C` |
| `TEST-com.chimali.fido2.domain.exception.Fido2ExceptionPrivacyTest.xml` | 1 | 0 | 0 | 0 | `C74E62E7273FACB0E7A7EF2CF77C72799A554C616DCB68C97B5FC74EFD4753BD` |
| `TEST-com.chimali.fido2.domain.model.AttestationObjectTest.xml` | 11 | 0 | 0 | 0 | `C50B36115BA4C50A4B1F25232C1710E30DDABA8532BB380EE93EA691F75BE610` |
| `TEST-com.chimali.fido2.domain.model.AttestationStatementTest.xml` | 4 | 0 | 0 | 0 | `559E105CAE9020FCD7305A0F5FF160FF0076F17FAA14E565B8747AFE2E52EF21` |
| `TEST-com.chimali.fido2.domain.model.Fido2DomainModelsTest.xml` | 12 | 0 | 0 | 0 | `81485E4452BEA343EE390F55482FB4E230BAD1F31C2CE1461C04E1A66094B26E` |
| `TEST-com.chimali.fido2.domain.model.GetAssertionOptionsTest.xml` | 5 | 0 | 0 | 0 | `BE2D8AEFABB8BDC4A65C6E7E99C0C95825074D34CFECA78C9CEFECB7A5FC4598` |
| `TEST-com.chimali.fido2.domain.model.MakeCredentialOptionsTest.xml` | 11 | 0 | 0 | 0 | `15CE4F13DEAC36092C049164E1641A586F80F0CE67A7C613AF8FF23F387D6EBD` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialCopyOwnershipTest.xml` | 3 | 0 | 0 | 0 | `23E9559C87A8E2D8D4A491544758D9FE8FB8C19C6EE3F1BAA03C5220363A36D3` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest.xml` | 2 | 0 | 0 | 0 | `ECA4E4FA616396D6B8C708907F3A7F4E5284333D03D3C0E9D9EDAE7BB60A4AF8` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$BusinessLogicTests.xml` | 7 | 0 | 0 | 0 | `D9A9DD45839F53790CFED8A4CA94B4D7C092C14E614B831B8F871763904B3113` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$CompanionObjectTests.xml` | 2 | 0 | 0 | 0 | `B1847B81A40CEA6FC002C5C24BEAAAEFCE3D8D69FBBF4DF5C304541B128B5B29` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$EdgeCases.xml` | 2 | 0 | 0 | 0 | `4F2D9DA3B4AA34462229BEEA7B79685CFA9ACBB083DBA93A605484475F826281` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$EqualsAndHashCodeTests.xml` | 1 | 0 | 0 | 0 | `613A6F0C6DC137400E454169D495C99B0A20D67C9F03429E2F51E0CA69C429EC` |
| `TEST-com.chimali.fido2.domain.model.PasskeyCredentialTest$ValidationTests.xml` | 13 | 0 | 0 | 0 | `B93E1B563901E9AE803BC5DE2771CFA575432FB1F453874E6BFD6486FF98C7AE` |
| `TEST-com.chimali.fido2.domain.model.PrfExtensionInputTest.xml` | 12 | 0 | 0 | 0 | `2FD4705ED54614013222E1A4310F6E872329463A3117C496EF2AC23630311E33` |
| `TEST-com.chimali.fido2.domain.model.PublicKeyCredentialParametersTest.xml` | 13 | 0 | 0 | 0 | `9CD645A1F720D5D942C4A9C1E5D20FD6C4F8336244BCC111256E719BD7FD621C` |
| `TEST-com.chimali.fido2.domain.model.RelyingPartyTest$BusinessLogicTests.xml` | 9 | 0 | 0 | 0 | `79506F9557BB85BDA9598BCCA2AC67364330E073B48E4FF47D299CD53596B322` |
| `TEST-com.chimali.fido2.domain.model.RelyingPartyTest$CompanionObjectTests.xml` | 5 | 0 | 0 | 0 | `B932F476B051AE42B27C53DB4315C3EC6EFE67CD424182E66C1F952646DC7890` |
| `TEST-com.chimali.fido2.domain.model.RelyingPartyTest$EdgeCases.xml` | 4 | 0 | 0 | 0 | `34CB4B9DCC9F73913C717769AD6276B03959AB4348B5FE5CB5FD40670A0CE63D` |
| `TEST-com.chimali.fido2.domain.model.RelyingPartyTest$ValidationTests.xml` | 10 | 0 | 0 | 0 | `BC1844A8C431AB3B99471BD12AC85BE2057EFB67F5AE9AF21269B32D88F1F051` |
| `TEST-com.chimali.fido2.domain.model.RequestEntityOwnershipFailureTest.xml` | 2 | 0 | 0 | 0 | `D134ACF1EB413459BCA360E0FB74276DD11EE207AEF2D0C465B6372768F5329F` |
| `TEST-com.chimali.fido2.domain.model.SensitiveCredentialTextTest.xml` | 8 | 0 | 0 | 0 | `661D8F2B2507AB196B7B251631441C0BD3E83C0ED4C432DF5605BFAB80A062D2` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest.xml` | 1 | 0 | 0 | 0 | `26CE2EF3A063175C1C2F0B241D398B7350CC24CEF6960B47DADAEC6009CF4F13` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$BusinessLogicTests.xml` | 6 | 0 | 0 | 0 | `6B31A97934B74F4B1A63C91260CA5229FB24AB78A23870360BD1BA6BE1E4403A` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$CompanionObjectTests.xml` | 3 | 0 | 0 | 0 | `C032075F147DA76C1FFB3FFE624262E1DC81E21B14391DECC763118A122B63C6` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$EdgeCases.xml` | 3 | 0 | 0 | 0 | `72F5A7B5640B7EF19FE44161CDD73EE69B731FB530F98E702EE2A79CD9788DB4` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$IpAddressValidationTests.xml` | 3 | 0 | 0 | 0 | `60DF017FB06B3F4BE05C3ACAB2D51E3A8DBF34256BF2BF1C7E903CD45125E1F2` |
| `TEST-com.chimali.fido2.domain.model.UserConsentRecordTest$ValidationTests.xml` | 12 | 0 | 0 | 0 | `EA29FAA8A54744EC80D7F217B52FD4B515094FA83EB1A48ACDD86579FF517505` |
| `TEST-com.chimali.fido2.domain.service.AuthenticatorInfoProviderTest.xml` | 1 | 0 | 0 | 0 | `45859199916E2851121B3989FDFDC47032B626B9DCD31E3F4A54D0B2DDC8B01B` |
| `TEST-com.chimali.fido2.domain.service.impl.UserVerificationServiceCacheTest.xml` | 1 | 0 | 0 | 0 | `39727B4180A3C48B98BE41178C7F4727429E5C7AE63232652DF9B1DEA4435222` |
| `TEST-com.chimali.fido2.domain.service.UserVerificationUnusedResultApiTest.xml` | 1 | 0 | 0 | 0 | `101D1501E1DE9F93F98C8F829695731B33955D76353AD779CED998D716639413` |
| `TEST-com.chimali.fido2.domain.usecase.DeleteAllCredentialsUseCaseTest.xml` | 3 | 0 | 0 | 0 | `43ED5B67539B83841DDBDB4E24E211C183FAF01D5285538179AD443E438F5211` |
| `TEST-com.chimali.fido2.domain.usecase.DeleteCredentialUseCaseTest.xml` | 2 | 0 | 0 | 0 | `025D8C01A3AADDC2F948ABAAD37D57B36565AFDEC97ED419D47047359F5DFCDA` |
| `TEST-com.chimali.fido2.domain.usecase.GetAllCredentialsUseCaseTest.xml` | 3 | 0 | 0 | 0 | `26FD38C995DC293F58F7635880127CF9FF141EC6B5802840E2B7D0EF670E4660` |
| `TEST-com.chimali.fido2.domain.usecase.GetAssertionCandidateOwnershipTest.xml` | 2 | 0 | 0 | 0 | `A7E27EA3BA270ACDD2C000669B26BB1897B5262232A631C52C541EFEA0ABE55D` |
| `TEST-com.chimali.fido2.domain.usecase.GetAssertionCredentialMatchingTest.xml` | 4 | 0 | 0 | 0 | `9600F3C7A0C56AAE5EDDA51B705C99C6DDC7F751EC4F364A7F455288A1B2010E` |
| `TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml` | 24 | 0 | 0 | 0 | `7526BBE49913B318A0F5FCD0FA1741920A561E0DBE4752CFDB04B02596DD8149` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentRetrievalTests.xml` | 6 | 0 | 0 | 0 | `EAC5CB3C69FC56F3C24E70AE4C018FB47A7ACEF0A04EEDCCCEED102F0FB13E9D` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ConsentStatisticsTests.xml` | 5 | 0 | 0 | 0 | `265B12B4F03DD308019500B3868E02A72406DFC29E53931DF8E936C2E7F5C7C5` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$EdgeCases.xml` | 3 | 0 | 0 | 0 | `507A5A8F2623112F578375634F34637E2E05258B07D7BC96B7F79B3A37F4DC2A` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$OperationTypeTests.xml` | 2 | 0 | 0 | 0 | `C76A4263845C7948DF01DA5A17740F5D37E8D9589EB8D2E0EF3865FE5B7BF0B1` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$RecentConsentCheckTests.xml` | 5 | 0 | 0 | 0 | `5D20A787A98A280E706DAF76671AE32DE317BFA068204292EA545E9B42630805` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$SuccessfulConsentRecordingTests.xml` | 5 | 0 | 0 | 0 | `9A30BEAB9B2BD6A08DE9881F6E7E3871441A3E48F34A3CB6039304026EC10D60` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$UserVerificationFailureTests.xml` | 3 | 0 | 0 | 0 | `D71419FAF3E08DC9589CC4C92215B5349572071A259C5E02FCAD8496543C3E6B` |
| `TEST-com.chimali.fido2.domain.usecase.GetUserConsentUseCaseTest$ValidationFailureTests.xml` | 4 | 0 | 0 | 0 | `8BFA9E2554D6C8AEF5DB392A2EE254B9E38A0B04185FFBB5CA7B279587B5BCEA` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest.xml` | 6 | 0 | 0 | 0 | `F42C3A132B5460EFE1B7047A5D88C6849AD5C8871B373FA3C2384E68B722678C` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$AlgorithmSupportTests.xml` | 4 | 0 | 0 | 0 | `E822BB2D01E571C2C61082C7BF02D640C39FD4A77625DC8D8A677CC2C235D62C` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$CredentialLimitTests.xml` | 4 | 0 | 0 | 0 | `C42648BB2CA9D434B2EEF814C0D39C2CEB0AC0A857CD24839143E1A47CCBBE53` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$EdgeCases.xml` | 4 | 0 | 0 | 0 | `EE211350A7F1F670A99AF109FACBD8F611CF4352F7C218172441F301CA4EB669` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$StorageFailureTests.xml` | 2 | 0 | 0 | 0 | `5FAB16BD033538C1294937B3C5E13FE325E79DC1BB5427796DDE8353969B7282` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$SuccessfulRegistrationTests.xml` | 12 | 0 | 0 | 0 | `61B6774E79B761169210E0E59D1F1630F86FBE37373F6446EE12BAEBD287D2BF` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$UserVerificationFailureTests.xml` | 2 | 0 | 0 | 0 | `8BC80A51EF29D7B8DF5D92C40091EFF7242B27207E47B4B7F5357434012EC80A` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$ValidationFailureTests.xml` | 6 | 0 | 0 | 0 | `6884C27BD212568367B101A1F7690A2715353B15947ED0428D7B5C0168463A55` |
| `TEST-com.chimali.fido2.domain.usecase.RegisterCredentialUseCaseTest$VerificationPreferenceTests.xml` | 2 | 0 | 0 | 0 | `68D569F02A10A21D0A2FE48791D98B01CFCBB3E72D442A271FEE1CC2675FCBC7` |
| `TEST-com.chimali.fido2.domain.usecase.ResetAuthenticatorUseCaseTest.xml` | 2 | 0 | 0 | 0 | `D2B5F686567EB06B227DFFFEF825752222FA87EACAC99778F806D0B8DC9B6DD4` |
| `TEST-com.chimali.fido2.domain.usecase.SelectCredentialUseCaseTest.xml` | 6 | 0 | 0 | 0 | `3A7124EFEC83AA573ACFD8465DD723AAD0CE7457B8E337397AE54D452CA4287D` |
| `TEST-com.chimali.fido2.domain.util.CredentialIdComparisonTest.xml` | 4 | 0 | 0 | 0 | `99E87634FAD17D34E74B105858DB8C847D1E8E162B3627E370CA36FA28FCAAC6` |
| `TEST-com.chimali.fido2.integration.AuthenticationConsentStateOwnershipTest.xml` | 5 | 0 | 0 | 0 | `4DFFE582AA0D92E26C9D57188D9F5BD4A06BB860CFDC16940ACEDEA895C38371` |
| `TEST-com.chimali.fido2.integration.AuthenticationIntegrationTest.xml` | 27 | 0 | 0 | 0 | `790CFE62B29D83AFEDADAE2D43C20C6DFE203C285BAFF1405A3C18AD2D3D4B72` |
| `TEST-com.chimali.fido2.integration.Fido2StressTest.xml` | 3 | 0 | 0 | 0 | `8AC30C7B7BEA8C689A239E411E6BA008C7B5A4C1F05959184229C18BE085AE99` |
| `TEST-com.chimali.fido2.integration.ManagementIntegrationTest.xml` | 11 | 0 | 0 | 0 | `15696103D86CF4FD350DAC5EF7008C9CF8771D6BEDF9D8D47E0A813FDC3FB573` |
| `TEST-com.chimali.fido2.integration.MultiAlgorithmIntegrationTest.xml` | 4 | 0 | 0 | 0 | `499E589D079ADB0C3B505931B502A9BAF4696DCC42DED7674FE20AE11CCAF2B2` |
| `TEST-com.chimali.fido2.integration.RegistrationAuthenticationDataIntegrationTest.xml` | 3 | 0 | 0 | 0 | `6571D6F30651CD960B98053BDC9E810679535CBBFF2A0944C9AF5A2F89FF3508` |
| `TEST-com.chimali.fido2.integration.RegistrationOwnerIntegrationTest.xml` | 26 | 0 | 0 | 0 | `78C368DCC93BACCF0E1C4457E8640963A0176B485715E5EA0293611C552B45A0` |
| `TEST-com.chimali.fido2.integration.RequiredRegistrationVerificationIntegrationTest.xml` | 10 | 0 | 0 | 0 | `11F4DAF3EAF53EEE709CEC5AE9502310235AE9A03CAD663C3E3E7DE2A63B1FE5` |
| `TEST-com.chimali.fido2.integration.SearchableMetadataPerformanceTest.xml` | 3 | 0 | 0 | 0 | `D72F9673B8E2F8D3FF9ACD03D40C38A6F7F0139BA2B088D7C221F91DC6D69A87` |
| `TEST-com.chimali.fido2.performance.GetInfoResponseValidationTest.xml` | 1 | 0 | 0 | 0 | `07C7213FA3BD1C9397ED30A581F94EA723377202C793FB937E248B3E2B74AC42` |
| `TEST-com.chimali.fido2.performance.MeasurementReportTest.xml` | 12 | 0 | 0 | 0 | `97919EA2928AECC3345F0A080AFED8E3E7FE656ACF42E7CDAA03C34A3E5F7CCB` |
| `TEST-com.chimali.fido2.performance.SimulatedCeremonyTest.xml` | 7 | 0 | 0 | 0 | `C1086CC37CC90F3685DCA08FBC3959598C6C10CA6A7C18F95C7EE56F42CD5B72` |
| `TEST-com.chimali.fido2.performance.SimulatedLatencyAssessmentTest.xml` | 1 | 0 | 0 | 0 | `AC5ACC8379DEA167A5BD7FF55B54B553FBA90F9AA3DE68B898A6EF4850EAE729` |
| `TEST-com.chimali.fido2.performance.SimulatedRegistrationIntegrationTest.xml` | 1 | 0 | 0 | 0 | `5EF3D51D238545878866A20E1E2CE9EC588F20F77CD85045A25D10834D7A0E62` |
| `TEST-com.chimali.fido2.performance.SimulatedRelyingPartyTest.xml` | 2 | 0 | 0 | 0 | `19AD29D2171D169CBC057F4F56B1D38D9CA5A6ABC3C684D5E96CD555F32D8BAF` |
| `TEST-com.chimali.fido2.performance.SimulatedUserVerificationTest.xml` | 2 | 0 | 0 | 0 | `A5092F92C4897D9928DD73E8313DD35C7AF3CD9C4BFCDC4BDEEC10ABE1DF8164` |
| `TEST-com.chimali.fido2.performance.SimulatedWorkloadIntegrationTest.xml` | 1 | 0 | 0 | 0 | `536144D55A400F3C1069B228D235E78DD4D6F874BEACBC7128538C08094126FE` |
| `TEST-com.chimali.fido2.performance.TimingAssessmentTest.xml` | 11 | 0 | 0 | 0 | `0524ACB3273AEEAC7849D0080A8E297F41A132CA63AF24F111809ECB92DE18D0` |
| `TEST-com.chimali.fido2.presentation.error.Fido2ErrorHandlerTest.xml` | 7 | 0 | 0 | 0 | `69795539E812D68D4734D17B11BCC257CAF4D90D7ACF2E213862527475630D36` |
| `TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml` | 32 | 0 | 0 | 0 | `43CCE168CCA1C03063A7FC6FBFABC4FEE08B729D44C51A485B05D7E497AC8BDB` |
| `TEST-com.chimali.fido2.presentation.navigation.Fido2UiEventBusTest.xml` | 6 | 0 | 0 | 0 | `84A9BF8E53C453DF1DB8FCCDF66579FBDD28321B948903D7D5EEA169E6893FF5` |
| `TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml` | 3 | 0 | 0 | 0 | `3BEB03715DD2A92ECD6B36FC02A4D06BA609DDF63DADDF743C7F5C3C2E8FF84D` |
| `TEST-com.chimali.fido2.presentation.ui.MnemonicFrameLifecycleTest.xml` | 3 | 0 | 0 | 0 | `CB08F3F48BB9BE8337870B02984E478B65D88199912B17EA09CB788EF23C1667` |
| `TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest.xml` | 16 | 0 | 0 | 0 | `9C50F172D796BF4F613F86019E7965F7AEBF9417034AE9FE5B996E32F7CE90C3` |
| `TEST-com.chimali.fido2.presentation.viewmodel.DevToolsViewModelTest$BiometricLockoutTests.xml` | 4 | 0 | 0 | 0 | `1CB045EBAE04851B9683216E2461A9991B7570C30634A0BC06184B63614FAFDA` |
| `TEST-com.chimali.fido2.presentation.viewmodel.Fido2HomeViewModelTest.xml` | 5 | 0 | 0 | 0 | `DBF73162EE99F7A0E30B5656AA5DEED68C9CF3F67D2B6A3724A263EB80826088` |
| `TEST-com.chimali.fido2.presentation.viewmodel.PairedDevicesViewModelOwnershipTest.xml` | 5 | 0 | 0 | 0 | `018A843E8658BF254125C867DECA44B0D99AFC1EC09B348033A7C8BFBA446E0C` |
| `TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml` | 9 | 0 | 0 | 0 | `D3DF5259164D0131141A7FC47BB0DF227C407B6F43EEBBF890CC8CBFE066F98C` |
| `TEST-com.chimali.fido2.security.SecurityStorageIntegrityTest.xml` | 3 | 0 | 0 | 0 | `4CC1175BD27CCB0CE6086F41745CA18BA436B8292E5EC9AD7A85E3F27FFDFA5E` |
| `TEST-com.chimali.fido2.service.Fido2TransportServiceForegroundPermissionTest.xml` | 5 | 0 | 0 | 0 | `6FE9DE685E2546537BA416D8188264F17CC977BA46CF46A799BF282D070BD6CE` |
| `TEST-com.chimali.fido2.service.Fido2TransportServiceNotificationPrivacyTest.xml` | 4 | 0 | 0 | 0 | `D9EA0787DD1E06FC995EC0314904BCB7654170974640E3BBCA2B6EA8C88EE97E` |
| `TEST-com.chimali.fido2.testing.SensitiveCborCodecMockTest.xml` | 1 | 0 | 0 | 0 | `9B6F501733A90C14FC8324EF1D7CA1D7389734EDF2B45FA6879BBAA6D1AE53B2` |
| `TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml` | 12 | 0 | 0 | 0 | `91C32F79A95B42AF7952A219E13832E72A6691627D984B478D38D98F95A18E17` |
| `TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml` | 4 | 0 | 0 | 0 | `2661F7ECE979A5F7146E3BE1DE82CDA3ED626CAE2B10B128B0A6CBECCF84FC51` |
| `TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml` | 8 | 0 | 0 | 0 | `2C5F4DC06631FFED0D54C516CBA6DEAC8987419FE17065D50F449A3A2255B69A` |
| `TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml` | 1 | 0 | 0 | 0 | `27446E6FDD01FA2B7A6C94E80E1439800E648A5B4AAC9C9C79442706C78EE8F8` |
| `TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml` | 7 | 0 | 0 | 0 | `D29AC8C97199610686A5824FC47AF032BDB1FECC118FCBF8794A9D6C2E2CF25D` |
| `TEST-com.chimali.fido2.util.performance.InternalOperationTimingTest.xml` | 3 | 0 | 0 | 0 | `7EDE393EC2D467C1C25576A8DC25557E322A56AD198BA60D16EA4CF36D407293` |
| `TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml` | 4 | 0 | 0 | 0 | `0C3278AA58B644BC496E4F002D433900FCD86C0D4929E01248714359751C720D` |
| `TEST-com.chimali.fido2.util.performance.WarmUpHelperPrivacyTest.xml` | 2 | 0 | 0 | 0 | `D6CA58CBA46FF1079257D1B8978CB11D86BA3BE88A452B966B31F95562F4DE6C` |

## Limits

The full FIDO host run demonstrates those tests executed and passed on this candidate. It does not establish all-owner terminal-outcome completeness, platform/provider/native retention, UI/device behavior, diagnostic destination output, Android physical behavior, iOS runtime, or heap-root absence. T121 remains open. No product source or candidate tree was changed.
