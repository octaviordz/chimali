# Diagnostic source and destination reconciliation — candidate 3b349c90

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Previous reviewed candidate: `2627644114f95f7f0c33e7448abc5e0f3961cc26` / tree `82661bc30660c8ca77a69207e2c246f83caf3109`.
- Scope: candidate-inventory usages linked to diagnostic/error findings, configured writers and direct sinks; assessment crosswalk and source census are checked as companion records.

## Source and build identity comparison

The candidate inventory contains 137 distinct file paths used by 141 diagnostic/error inventory rows. For each path below, the SHA-256 is the candidate 3b inventory value; the path was also compared between candidates 26276441 and 3b349c90. Unchanged proves source-byte equality for that path only, not runtime or destination output.

| Candidate source path | Candidate SHA-256 | Linked findings | 262→3b source delta |
|---|---|---|---|
| `app/build.gradle.kts` | `4f15deeaa78c299f0031e4e458ef9f7413d4549b188043a84b909469dfab017f` | SEC065-LOG-055 | Unchanged |
| `app/proguard-rules.pro` | `aeca9d7ce6763909e5ae0002f8c1da7ad0711ba38702cf1e50edd95d86cc452d` | SEC065-LOG-047, SEC065-LOG-055 | Unchanged |
| `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt` | `7e4704c37e2173a861613f8ffbd1de2d37c87ce803aafdfc54f90e857f94bf67` | SEC065-DIAG-CONFIGURED-001, SEC065-LOG-055, SEC065-LOG-057 | Unchanged |
| `app/src/androidTest/kotlin/com/chimali/security/MainActivityPermissionDiagnosticInstrumentedTest.kt` | `624845a7c5933183aeb142d14662864a4928e63792f520f479463b584a3f95f9` | SEC065-LOG-047 | Unchanged |
| `app/src/clipboardAudit/java/com/chimali/security/ClipboardAuditApplication.kt` | `218598e07a80bfedf77eabd0db0f31537ae1efa73c3ae052e04e990f661a7cbe` | SEC065-DIAG-ROTATION-FALLBACK-001 | Unchanged |
| `app/src/clipboardAuditMinified/AndroidManifest.xml` | `2d8b803a2bea0f98c3f92cc5a2505683df655a3a9c960170ef170087c5bf47a0` | SEC065-LOG-055 | Unchanged |
| `app/src/clipboardAuditMinified/java/com/chimali/security/ClipboardAuditApplication.kt` | `218598e07a80bfedf77eabd0db0f31537ae1efa73c3ae052e04e990f661a7cbe` | SEC065-LOG-055 | Unchanged |
| `app/src/clipboardAuditMinified/java/com/chimali/security/ClipboardTargetCopyActivity.kt` | `d3253a4795d9ff6ab06081badfab04a64a49e9a7c8c60ea97b8926a2c48a19fc` | SEC065-LOG-055 | Unchanged |
| `app/src/main/kotlin/com/chimali/ChimaliApplication.kt` | `be99800640df71415b346bed5b7972551e2a9839b37001188542b3df2349f7c5` | SEC065-LOG-053 | Unchanged |
| `app/src/main/kotlin/com/chimali/MainActivity.kt` | `62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e` | SEC065-LOG-047 | Unchanged |
| `app/src/test/kotlin/com/chimali/MainActivityPermissionDiagnosticTest.kt` | `4724d09b6a9f6a63f209819e12051778d0f52d4e9857c24508c4d236ee4cf692` | SEC065-LOG-047 | Unchanged |
| `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt` | `2d9724bd70da9c924177edbb46cf1cc9eb771ebb0f791af78b0bff85a220add9` | SEC065-LOG-033 | Unchanged |
| `core/bluetooth/src/test/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImplTest.kt` | `0bb3708ef9054b8c4d3b5a83c551118f917e87711944bd500f8f540b65f6f9a5` | SEC065-LOG-033 | Unchanged |
| `core/common/src/androidHostTest/kotlin/com/chimali/core/common/BuildVariantPrivacyTest.kt` | `b5d7d22ab2ef0afbea7f069de5da1049a27372812074de318287bbce72cca508` | SEC065-LOG-029 | Unchanged |
| `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt` | `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371` | SEC065-LOG-029 | Unchanged |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/BuildVariant.kt` | `d941bf37fb1537dc97e7d9962629aa980fabf5e8f2a4d6a8e98f21da2f6c4902` | SEC065-LOG-029 | Unchanged |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/result/DomainError.kt` | `12071edde398743fd4e2e0ab2632315073f3376223b8aeb162cad4c3a12b4b62` | SEC065-ERR-012 | Unchanged |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/result/FunctionalCatching.kt` | `d07732565c38cd50e547ffedae4662e239bac970ef488b43824972b12b4b9b2c` | SEC065-ERR-012, SEC065-ERR-026 | Unchanged |
| `core/common/src/commonMain/kotlin/com/chimali/core/common/result/Outcome.kt` | `ba1b768eb2481e8dad04b85d15b48b9f3d7eb10e1c89082471147207ba7371c4` | SEC065-ERR-012 | Unchanged |
| `core/common/src/commonTest/kotlin/com/chimali/core/common/result/FunctionalCatchingPrivacyTest.kt` | `4664a56903c68a7bca3d9ee94d1cf28379da99bd6ed883ecd7380849599f05ff` | SEC065-ERR-012, SEC065-ERR-026 | Unchanged |
| `core/common/src/iosMain/kotlin/com/chimali/core/common/BuildVariant.kt` | `597aa28e12a147a25b99b55e4d7b60ea887c7f9de04d54d2ccf9618382912e82` | SEC065-LOG-029 | Unchanged |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImpl.kt` | `4a4d9c673347782081ebe9d1450b181189b09e31e5747bdfb9073bd4e3863642` | SEC065-ERR-017 | Unchanged |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImpl.kt` | `3d6e6088b01dacc9a14d87c908605a32e118ea618e2a4ad01b2f762c305c00a8` | SEC065-ERR-018 | Unchanged |
| `core/data/src/main/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImpl.kt` | `18d0a23726eb0792b1a951dc473db9411a1d16b55063605ecb359b28712b60ed` | SEC065-ERR-016, SEC065-ERR-020 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/EventStoreRepositoryImplTest.kt` | `dfd59f1f12c88e2f0cfa7dcee56ab3ebe83a76c416742ee8cea83808b5fc0c7e` | SEC065-ERR-017 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/SnapshotRepositoryImplTest.kt` | `46948288e41cd4775a4272dffd6b7f7c2988a5907f06f7dae9f8a70bf1a47f19` | SEC065-ERR-018 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateServiceImplTest.kt` | `2fc82001e1432eb63be7d1b7536b3f08fc4aa2c54ee67e17a7b8010c94fe7358` | SEC065-ERR-016, SEC065-ERR-020 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultAggregateSnapshotReplayOwnershipTest.kt` | `8ef99f781bbc303bd04dc5830c57f1727f7f0e12188b63b6c41db04328a60fab` | SEC065-ERR-020 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMetadataBufferOwnershipTest.kt` | `0bc568d299d6db0162ec0765b29e046fccdbd91ad7066f150d0188c33c12ede5` | SEC065-ERR-018 | Unchanged |
| `core/data/src/test/kotlin/com/chimali/core/data/eventsourcing/VaultMutableJsonCodecTest.kt` | `dd3354fe52ae4cf65214b806a9c31e8a5e30136db06c1166c09b5ad85ea6f7c6` | SEC065-ERR-015 | Unchanged |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyException.kt` | `94aa97b41a3d9aa45665de59fef1a36eb949d6869da4a85f8cab13623a66fe65` | SEC065-ERR-027 | Unchanged |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt` | `373c094b1c13134687bb9fc26d15ec7c05185137f4136b9b4279aa65a40e7f8a` | SEC065-ERR-011 | Unchanged |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/CredentialId.kt` | `28104c28cec6419127abc9757afd54af9105b9adb502d1c68ce9ff37b5966108` | SEC065-ERR-021 | Unchanged |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/eventsourcing/OptimisticConcurrencyExceptionPrivacyTest.kt` | `5252a071632d7cd987f1d45912283fb3a38c3e81d58e3bc086c43cd6bc035195` | SEC065-ERR-027 | Unchanged |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/model/UserConsentRecordBehaviorTest.kt` | `1b88435682d1aede8577c7d24f7e2ad876bddac3f6b1ecbd70ea0d0b3c51e665` | SEC065-ERR-011 | Unchanged |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/CredentialIdTest.kt` | `98c747a1cc199271a3a3d563c1e0fdd731af8e2296f039316041fcf70fcf352d` | SEC065-ERR-021 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/transport/FidoBlePhysicalCorpusClientDeviceTest.kt` | `93d1e45e13700ebeb11b251421b745312d8f439355fa4986b0b7965a0f7487c5` | SEC065-LOG-056 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/performance/AndroidSimulatedLatencyAssessmentTest.kt` | `474ca37ece32b67b613228482e0c8a479fdf5f372077836cab9e862769726c3d` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/EmpiricalCalibrationDeviceTest.kt` | `e2dca6f37a3055cdd0ec24a2256cc346c2a63b0051d1b75c9239e74f1b740acd` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/FilteredMeasurementPilotDeviceTest.kt` | `0e59b3293b85197b0cef3aad913af386b92bb74287042b0a5c78d6e02911efff` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/LowerOverheadControlExplorationDeviceTest.kt` | `4a2e6148736a4b2e1768602f03915b4577b4f52e0a398dcb6817c59767d148b4` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/PerformanceTraceDeviceTest.kt` | `1a0bf8a1b82008f7975679db0a386781494ee761898f745fa7f450c23d914a79` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/util/performance/TraceOverheadExplorationDeviceTest.kt` | `68c6f15bdbe4fdf9be8bd737f14112d176c3368cc63f6f4966a0e84c1d3bda8d` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinatorTest.kt` | `40354f59041e6dfc0dbad13619de05e196e2f16a68a294589fcd53f0778e3d6c` | SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProviderPrivacyTest.kt` | `74929fa58e3236f5dc3bc4a9e5386c58161a5656ede3db5f5315ac36bdb9a010` | SEC065-LOG-044 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapperIncomingReportTest.kt` | `2bc25521efb98691f3348a6b646dbb670dc484d32cefa29fe6151de458079696` | SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSenderPrivacyTest.kt` | `aa71f50cb6295c11ac330b022131fcfe6625cbe20bcbae7d4d8f69174f50e94e` | SEC065-LOG-026 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerPrfTest.kt` | `e7455fd5fc35b40cb1a28e0cba80aef0de731f0d55eed209d6a48b154ad32267` | SEC065-FIDO-006 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerTest.kt` | `458aef8129403b471d3261906d0ffdfb6abe0acd0db5fc108b1aaa4f0aa68ebe` | SEC065-LOG-042 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandlerValidationTest.kt` | `665e7b1c0d8f6db4427b733b5bae5939a1ae93571760830e4e15e277b644903f` | SEC065-LOG-058 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PublicKeyDecoderTest.kt` | `9de44d3f00e89baef4df453689b6b59f4d36b948f3655e7944c4746ba111f032` | SEC065-ERR-013 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/database/SearchableMetadataMigrationTest.kt` | `feefde6da0af2c603e3b919b9c7780a80cf8823bcb88c75d8a869612970c3df5` | SEC065-LOG-045 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImplTest.kt` | `6827eef875437646957d039c48d49cabdbfed9e75014b60bf5af29bfcc10e5c3` | SEC065-ERR-019 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceLifecycleTest.kt` | `d57c86c38e249b2406205e0858bb9058e99795a377131e1c02569fd5f4582676` | SEC065-ERR-019 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyEventStorageOwnershipTest.kt` | `f391ad84acbb7ca4022ca1bcf0fd537688f89e9f5a32b399dca9a64022f26e48` | SEC065-ERR-024 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryDestructiveBatchTest.kt` | `4b39256fa24eac30bde73b95d6246410a6ecddd20d34b62393a50be6f94d0a11` | SEC065-ERR-014 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryPrivacyTest.kt` | `95e255de0be95f9a24f106560d369eb64f4bd0809dd91d7c7c78d9953f15168d` | SEC065-LOG-039 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/RelyingPartyRepositoryFlowOwnershipTest.kt` | `5786d0f757481ade5c144115cda6c558e7be9ddd3e6b8b912ad710d97bdbc255` | SEC065-ERR-023 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/TransportPreferenceRepositoryTest.kt` | `1bf9288c724f4cc469066e58882c3efdc656ae8824ad8074397ff5f408569c66` | SEC065-ERR-025 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHostPrivacyTest.kt` | `3afe9496ba6040e1351d6ad7d79af98bcb7553ee2ae77fecc328c80051302961` | SEC065-LOG-024, SEC065-LOG-025 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportLifecycleTest.kt` | `c69406a6ca31b48706627afb1c7c26018baf54d9371884d507b39eb7f5860abf` | SEC065-LOG-040 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcherPrivacyTest.kt` | `6404d451c3d296735bc9954065db107099f3e26352b636f76965a6f52aea24ff` | SEC065-LOG-034 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/FidoBleGattContractTest.kt` | `3ce541c142a2d88f8b87802464e42d9555e3f2d31eaf6421157479af0b4e0633` | SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelectionRecoveryTest.kt` | `2566d8f32e4c3c8672e86639db92e5598e6e420c5a6a7362dec05433696421a8` | SEC065-ERR-025 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/exception/Fido2ExceptionPrivacyTest.kt` | `4126fdeedc7bb9b523c34bca1480198c5876cb337142301b0e0b9efec0f8d49d` | SEC065-ERR-006 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/MakeCredentialOptionsTest.kt` | `d9b4b639b087d031b32be4be7ba41ae83395b42bdd47d706b9bc78129750e535` | SEC065-ERR-022 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PrfExtensionInputTest.kt` | `ce77adc3bb4404ce34e2f328fc5bc69a200bf8d76c6bc8df5f8b469cb36a2179` | SEC065-FIDO-006 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCaseTest.kt` | `caccfff44493c49583620bcccbcc64164bf8689737c455979c841c2f6367b559` | SEC065-LOG-050 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCaseTest.kt` | `60d47940c75b6587d22c60b381a6896a6a912dc22783d5dfa4c6d4fdf34392a4` | SEC065-ERR-010 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/error/Fido2ErrorHandlerTest.kt` | `7737ed6989dbbc910091cd61519f5696ecfdd1da362987d305662847aa32ac23` | SEC065-ERR-003 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModelTest.kt` | `4bd111a27882e4c7ef67d124db0b1a0d6d14a183f1a00ba3188317e02c8a78af` | SEC065-LOG-037 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/ui/DiagnosticEmissionPrivacyTest.kt` | `dad9a56f38c92221b924cbad38dd5235ee9724fee2734bae9279924f3804a37f` | SEC065-LOG-030, SEC065-LOG-031, SEC065-LOG-032 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModelTest.kt` | `6129c526025232a27eaa77cdc8db53f313b7209ca071f0c7f1ece713c5c6ca24` | SEC065-ERR-025 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/testing/CapturedDiagnostics.kt` | `dc2ee59331f9d775ee1597f0316d89e6a7c77d2dcaa6bbb4a0a4c3cbdd943cb3` | SEC065-LOG-040 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriterTest.kt` | `19c839d71d5d8718c8ce249222e2b7dc1c768e3a811a49901864b8566ac88df9` | SEC065-LOG-052 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubberTest.kt` | `108c6cf53a5b89eedc805bbf9c91e4c27f2872dd0073478a3c3a53238977c548` | SEC065-LOG-054, SEC065-LOG-057 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/CoroutineTraceLifecycleTest.kt` | `b9b7898baa783394db903d4d7e60ecc0d730ee71213a949209a206b95c26b529` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/LatencyProfilerUserWindowTest.kt` | `da0f237e7bdcae0107f40b9554ab7dbc629e7684a236b8e893f92b1a688d1a72` | SEC065-LOG-035 | Unchanged |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/WarmUpHelperPrivacyTest.kt` | `e6d3d943788afb82c3a1428d4d816c52bffebb43c167d4ea35980476c03eac00` | SEC065-LOG-002 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt` | `0c72c0e9e6c8648daf5fece98d85208435c83664cce6e6e9544945a70bda91fc` | SEC065-LOG-002, SEC065-LOG-041, SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt` | `074c73cb958a5be7c3bfddf2f4b2a73c8912aa9d9706246b6057ba38c9fa4201` | SEC065-LOG-044 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f` | SEC065-LOG-002, SEC065-LOG-012, SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt` | `c649136713b365ca23a536f1e365143edf662b9cf691548551e01d98c680bfae` | SEC065-LOG-011 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt` | `380d96c0f38bf60375b5c34bb0a88d6d9627b479b32016610540a66786c5ebd9` | SEC065-LOG-042 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt` | `c0df52db3df34eebdc53395e123848b1422e4d0380809ed7cd3ae258350172d0` | SEC065-LOG-058 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt` | `c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982` | SEC065-LOG-016 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivation.kt` | `a03bbd60079334237ac9f5c203241eafe1cf98472c54d35dd2b9999a00f484eb` | SEC065-LOG-007 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PublicKeyDecoder.kt` | `359f75ff93208d0ca4af060c70c072df4e0fb69f5d52310c3652de56c3e32dee` | SEC065-ERR-013 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/database/SearchableMetadataMigrationState.kt` | `1c9901beb1de34b590f46f27a2c09172d71ec8e4f2feb1458798269765a75781` | SEC065-LOG-045 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/eventsourcing/StorageResult.kt` | `99c1846df745b016e98d99455ecb5c25172d6c54d854ad4f864dc75b7c26c255` | SEC065-ERR-024 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt` | `1660784396bc9433b5e3a0f47d5f96fb164b10fe6cc521ebfe1262a14d15964b` | SEC065-ERR-014 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt` | `fb2672c1a31d3c980fecb2e049f4c9a279d8210fcdf5273d7487ba5da25bfbe7` | SEC065-ERR-025 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryImpl.kt` | `d27c2893ceabac4b3d20f8f29a4664cb4e7ad9b4081c66f91ed1ac4a4ee5c196` | SEC065-LOG-005 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/RelyingPartyRepositoryImpl.kt` | `9746648b9bdb60496ed250cd4b11ca6284a615d82909495fe06954420e4ab7e0` | SEC065-ERR-023 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt` | `82a1315de4807646b48ebc0483f43414214a2fc02d835a0d910e0bb8a07050b3` | SEC065-LOG-025 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt` | `5bad4400d3951551a121bf4b2841711927909294fd87d1e9da028553ba787039` | SEC065-LOG-009 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleSessionOwner.kt` | `e1585a02b574cd033dc4cc5a4930cdb1c3c762520c3a3e5bddd3d190e5e61750` | SEC065-LOG-008 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt` | `ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488` | SEC065-LOG-010, SEC065-LOG-040 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcher.kt` | `f4e669716cd76faf4ca72ddf1e2ebd53731355c7a469098efb10c73c6175e997` | SEC065-LOG-004 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleGattServer.kt` | `d001f88c68f0e4c2e8db0398e18958557110a4ba7ac4dada2c6cbecc0c96b286` | SEC065-LOG-048 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/RawCtapOperation.kt` | `b1a391de2388bd2c948cd25ee366fd0ba0efa992609e7f00531f5bf098e873dc` | SEC065-LOG-004 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt` | `b1398deb49827e5a57f6cce1f66d77b7cd0d3a552ce8d41725a0e22f24f95df7` | SEC065-LOG-034 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/exception/Fido2Exception.kt` | `80d0b78abde931233dc89821ef92f8dac953bb918e02fbd4f31650b99f791f8c` | SEC065-ERR-006 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/MakeCredentialOptions.kt` | `c0da18912cfd697b31adf7844db3062958abe75a962a6a51d68ed20a4f2ef7bb` | SEC065-ERR-022 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/Fido2SettingsRepository.kt` | `b8c34ed540fa744ecae64e025518c50d6bcb6e837a0ffcb16a034daa2de8d50d` | SEC065-ERR-025, SEC065-LOG-028 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/RelyingPartyRepository.kt` | `e68576cff3149cdc5b99bd0c8fd1088d4f5cbd9fe427d188e638532ac86ea9ed` | SEC065-ERR-023 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCase.kt` | `caf867734e05103e508e1bb1d380ed56abdca8cfe8328eea9ebd35b07c293d7d` | SEC065-LOG-050 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetUserConsentUseCase.kt` | `6141769e825ed0bcbb5479872bb8edd099d6483f7161be58b1eb92361a19b273` | SEC065-ERR-010 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` | `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db` | SEC065-LOG-053 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/error/Fido2ErrorHandler.kt` | `9e1f53612dffa352178467bec584e01753c5ec9b63aef41c809791a1ef96114f` | SEC065-ERR-003 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt` | `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d` | SEC065-ERR-003 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/DevToolsViewModel.kt` | `5ed3e95f58b399a9e0106037e38319c438c3c9446d46fba0b851fb5d7981dc9a` | SEC065-LOG-043 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt` | `76d06ad872a9f20578905a2d92ac7bbd97cd99d56c77b9b8ff0ae3664f086b30` | SEC065-ERR-025, SEC065-LOG-028 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt` | `49b53662bd1eb2af38236e1c6ce3ea68970e93172819bf4ebe4c6009a4481006` | SEC065-LOG-030 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` | `99bf70df98749d97c19d707c171f5d6cdb258ddd991e33c0eb6d75a39b0f6d76` | SEC065-LOG-002 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/AndroidLogDirectoryProvider.kt` | `a6f3df2a9b09570aee889f69279d120aa497ec2b726b7a1ed14e14244d420977` | SEC065-LOG-055 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt` | `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036` | SEC065-LOG-001 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/PrivacyScrubbingLogWriter.kt` | `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518` | SEC065-LOG-001 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt` | `3c60b71de8a090fa92c2e2e79f583dbdc36400df126332fc95ec17a8c311c0b4` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/CoroutineTraceLifecycle.kt` | `e226b832b060e28e8fe281ff140d479408863ff2861edcb6a94a7e6ba4281249` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/Fido2OperationTraceContext.kt` | `01294f1d8091c59545bda6cae6efde5ae107f79ee455c62c81eae29197320227` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/LatencyProfiler.kt` | `733d43ed13ed89579e820e73df23f5f95475660ed14568bf13f5e044c290be83` | SEC065-LOG-035 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/PerformanceTrace.kt` | `8965d7d712ca1de17336ec1448939719c0a0627c91cf986e312de657afbd6e26` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/WarmUpHelper.kt` | `85c179208b56b2b8986359970247af24836a76c506145a4ffdad956ec351221c` | SEC065-LOG-002 | Unchanged |
| `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/MeasurementReport.kt` | `5240ef94ee8e716969481cc5fa6cadbb66c3fe60e36e38e0ab3dcf4ffb8bb52a` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/MeasurementReportJson.kt` | `daeb2428786ee5983cd602267b66f0392d433306b61492a17bbf31f2a2e9aa88` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedCeremony.kt` | `256725fef827ee883cc3721c23d62dc5e79274dc75218c54153794495e79f66e` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/SimulatedWorkload.kt` | `4738b1ce75ba7a67eaaca8165e2352bf1366f13b44a4118685fad60bea5348ce` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/androidSharedTest/kotlin/com/chimali/fido2/performance/TimingAssessment.kt` | `702df3a235d2f69f12eade5146c9f624f06c3cb3bac457c318cd429477dd69ac` | SEC065-LOG-046 | Unchanged |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/data/eventsourcing/PasskeyAggregateServiceImpl.kt` | `9ad56d3db5ccec1ce73d9214b71910841ad459d1ca4e4a3c80f29b9fe5a93fdf` | SEC065-ERR-019 | Unchanged |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubber.kt` | `b5105885eca0fcde0109fe8cfdc44f118837a25a888ca2f6720a5ef6059f7e48` | SEC065-LOG-054, SEC065-LOG-057 | Unchanged |
| `feature/onboarding/src/main/kotlin/com/chimali/feature/onboarding/presentation/model/OnboardingUiState.kt` | `2a95bf81906cdc316e824edade12e99f3398f2a6a8a05fcd1a2ed0e1df84c8b6` | SEC065-ERR-008 | Unchanged |
| `feature/onboarding/src/main/kotlin/com/chimali/feature/onboarding/presentation/navigation/OnboardingNavGraph.kt` | `d45fa4b8ac28bc9c3a5ceef1adff87f10598e7dcc7f3a8d31d55a49b0a2c1009` | SEC065-ERR-008 | Unchanged |
| `feature/onboarding/src/main/kotlin/com/chimali/feature/onboarding/presentation/ui/FeatureSelectionScreen.kt` | `970480fe51ac42964f6439bc60f91c0120ec72ebb3694057578e88abfe25fe10` | SEC065-ERR-008 | Unchanged |
| `feature/onboarding/src/main/kotlin/com/chimali/feature/onboarding/presentation/viewmodel/OnboardingViewModel.kt` | `cdaadd6268c825e485e0dda182c5dfcf67c37d80ff65892b129594ca73c0cbcb` | SEC065-ERR-008 | Unchanged |
| `feature/onboarding/src/test/kotlin/com/chimali/feature/onboarding/presentation/viewmodel/OnboardingViewModelTest.kt` | `8f7c3bbb84aa3ed481ab80f77f54413a4c04497bb8edf1bcf36702f173cbf9c7` | SEC065-ERR-008 | Unchanged |
| `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultRepositoryDiagnosticsPrivacyTest.kt` | `b5cee3ca4c7ad2d472d4764eb1283de51ea2f9f681800b9812aa722887cc1832` | SEC065-LOG-013 | Unchanged |

Build and release configuration paths `app/build.gradle.kts`, `feature/fido2/build.gradle.kts`, `app/proguard-rules.pro` and `feature/fido2/proguard-rules.pro` were compared directly between the two candidate commits; each is unchanged. `app/src/clipboardAudit/java/com/chimali/security/ClipboardTargetCopyActivity.kt` is a source delta in candidate 3b, but it contains no logger or diagnostic sink call and is not part of configured FIDO writer/direct-sink behavior. The candidate APK bytes are therefore not asserted identical to earlier probe APKs.

## Candidate-bound host verification

- Checkout: clean detached candidate 3b worktree. No app was installed or modified; device checks were skipped for this host-only command.
- Environment: Windows; Gradle 9.6.0; JetBrains JDK 21; Android SDK platform 37.0 revision 2 / build tools 37.0.0 with temporary SDK links to the already-installed build tools 36.0.0 and accepted license file.
- Command: `:feature:fido2:testAndroidHostTest --tests '*PrivacyLogScrubberTest' --tests '*LocalCrashReportingLogWriterTest' --tests '*DiagnosticEmissionPrivacyTest' --tests '*BaselineMeasurementsPrivacyTest' :app:testShrunkDebugUnitTest --tests 'com.chimali.MainActivityPermissionDiagnosticTest' --console=plain --no-daemon --rerun-tasks`.
- Result: BUILD SUCCESSFUL; 30 tests passed, zero failures/errors/skips across six reports.

| Candidate 3b test report | Tests | Failures/errors/skips | SHA-256 |
|---|---:|---:|---|
| `candidate-3b-test-results/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml` | 3 | 0 | `ac910768a2bb81e0810798dea77f9e90c9d9de82806431e03a3d539746d66001` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T012WriteContract.xml` | 12 | 0 | `5f0002ab11c542213b0b749f4dc0e9c19a922b81a6d2a49ae520bca322371412` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.LocalCrashReportingLogWriterTest$T013LogBurstAndRotation.xml` | 4 | 0 | `5a5582589b82d02504f1565e1a459359afc7df3ce4cc30e36d3bd65ad7869de4` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.logging.PrivacyLogScrubberTest.xml` | 8 | 0 | `7609d867df1b94f2870da4232e60c91c2f04f0c7c217b525a8e0b474b981f7a6` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.BaselineMeasurementsPrivacyTest.xml` | 1 | 0 | `e1bccd20d41e8b621a378a4fc1cb7b452e4a278a329051285fe970842ea59dda` |
| `candidate-3b-test-results/TEST-com.chimali.MainActivityPermissionDiagnosticTest.xml` | 2 | 0 | `004dae549f9e60aaffc8799d92928cea9d9de0caa1b896c7f24dbd82e47a9741` |

## Destination dispositions and remaining limits

| Destination/emitter group | Candidate 3b evidence | Disposition |
|---|---|---|
| Configured Kermit writers: debug Logcat and app-private current file | Exact candidate `diagnosticRelease` APKs (app SHA-256 `1e0f00e51089c2fe01b8684115abfc4505e8ebc7e33436b7757e960b43d9300f`; test SHA-256 `0c1f97a033d323e0027737c079ee52eb940e98bff82e19bad186d4526bdc5886`) were exercised on API 35 AVDs, Mi A2/API 29 and Moto/API 33. App-private INFO/WARN redaction and throwable omission assertions passed on all four. Broad Logcat assertion passed on API 35 AVDs and Mi A2; on Moto, the UID-scoped follow-up found zero synthetic run-ID/marker hits for the app and instrumentation packages, while the only full-buffer hit was `adbd` PID 20863. The broad JUnit assertion still fails and remains Unverified because the helper includes the instrumentation command line. | Candidate app-private output Passed on tested devices; Moto app/test UID-scoped no-marker observation Passed, but broad configured Logcat test Failed/Unverified. The four-device initial connected run was not device-isolated. |
| Crash writer current and rotated file, fixed stderr fallback | Exact candidate APK probes passed current/`.bak` redaction plus fixed stderr fallback on the new and existing API 35 AVDs and Mi A2/API 29 in the connected run; the isolated Moto/API 33 rerun passed 1/1. Candidate-bound host write-contract and rotation suites also passed. | Candidate app-private current/rotated and fallback output Passed on these tested cohorts. The initial API35/API29 invocations shared a connected Gradle task and are not independent device-isolation evidence. |
| Direct Android sinks: `MainActivity` permission warning and `BaselineMeasurements` | Exact candidate APK process-filtered direct-sink tests passed 1/1 on API 35 AVD, Mi A2/API 29 and Moto/API 33 for fixed operation/timing and disconnect reason with raw/Base64/hex markers absent. The startup permission-warning test passed 1/1 on Moto/API 33 and the isolated API 35 AVD, requiring the fixed warning and rejecting the synthetic permission marker. | Bounded direct-sink output Passed on tested devices. Other direct emitters and failure variants remain unverified. |
| Remaining per-emitter FIDO/Bluetooth/repository/presentation/startup/lookup-trace emissions | Candidate inventory and `evidence/diagnostic-source-census.md` map paths, static hits and findings; source-level assessment remains in `assessment.md`. The six-test command does not exercise every emitter or every failure edge. | Per-emitter raw-output coverage and release reachability remain Unverified where not individually evidenced. |
| iOS native/framework destinations | Source census only; no Kotlin/Native build or iOS runtime output capture. | Unverified. |

Candidate 3b release-derived APK probes were run on API 35 AVDs, Mi A2/API 29 and Moto/API 33 as detailed in `evidence/diagnostic-output-candidate-3b349c-20261122.md`. Diagnostic packages were uninstalled and verified absent after the runs; the normal app package remained installed, and no app data or Logcat buffers were cleared. These results cover configured writers, current/rotated crash files, stderr fallback, the BaselineMeasurements direct sink, and startup permission warnings on API 35 and API 33. The Moto UID-scoped follow-up narrows the configured-writer false-positive to the `adbd` command record, but does not turn the failing broad JUnit assertion into a passing result. The probes do not close all 137 diagnostic-linked source paths, all confirmed unsafe emitters/failure procedures, or iOS native destinations. T122 remains open pending the residual emitter/destination matrix and iOS output evidence.
