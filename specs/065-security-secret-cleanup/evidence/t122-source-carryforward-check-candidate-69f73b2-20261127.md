# T122 source carry-forward check — candidate 69f73b2

Date: 2026-11-27  
Prior reviewed candidate: 4c64e947bc9d06740c30068d764570d536a2a39  
Final candidate: 69f73b2e4f4b65f6f53f61f948cc3585588fa85e / tree 6a28c41d99581b7d54fb8af2eae30d193f449793

## Result

I extracted the 56 numbered rows from 	122-independent-review-matrix-candidate-e4c64e9-20261126.md and compared their Git object IDs in the exact e4 and candidate-69 trees. The 55 active source paths have identical blob IDs. Row 56's obsolete Bluetooth implementation path is absent in both e4 and candidate 69; its removal was already the subject of the candidate-e4 reviewer disposition. The active :feature:fido2 HID implementation is outside that removed path.

This confirms source-byte continuity for the 55 surviving rows and continuity of the row-56 removal state. It supports independent reviewer carry-forward but does not assign a disposition, prove candidate-e4 probes ran against candidate 69, or close live HID, production-signing/destination, or remaining emitter/branch coverage gaps. Row 56's disposition still needs explicit candidate-69 confirmation.

## Row-level Git object comparison

| Matrix row | Source path | e4 object ID | Candidate-69 object ID | Result |
|---:|---|---|---|---|
| 1 | `app/src/main/kotlin/com/chimali/MainActivity.kt` | fb68266adcefcd18b7210537f3ee8611807d9fc8 | fb68266adcefcd18b7210537f3ee8611807d9fc8 | Identical Git blob |
| 2 | `core/database/src/main/java/com/chimali/core/database/EncryptedDriverFactory.kt` | f495c5dbd2ddc9d457ff7c0780d7d9de136a7a6c | f495c5dbd2ddc9d457ff7c0780d7d9de136a7a6c | Identical Git blob |
| 3 | `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultRepositoryImpl.kt` | 30717bffef0fc309e1d328c0914381d38c015032 | 30717bffef0fc309e1d328c0914381d38c015032 | Identical Git blob |
| 4 | `core/common/src/commonMain/kotlin/com/chimali/core/common/result/Outcome.kt` | e9604313c65c1c61f53a1a25ed83e3f20980f5e5 | e9604313c65c1c61f53a1a25ed83e3f20980f5e5 | Identical Git blob |
| 5 | `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt` | 431e6d892002809f83e3c3e9f27dc20b5b283338 | 431e6d892002809f83e3c3e9f27dc20b5b283338 | Identical Git blob |
| 6 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/WarmUpHelper.kt` | 2d3319030552e8397225d651df084e8eda971581 | 2d3319030552e8397225d651df084e8eda971581 | Identical Git blob |
| 7 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/LatencyProfiler.kt` | 466eb19728613685c27de3cd912135f949e208e3 | 466eb19728613685c27de3cd912135f949e208e3 | Identical Git blob |
| 8 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` | 987f0cdcc0863c0f9cfdd3a028886d8131b6311b | 987f0cdcc0863c0f9cfdd3a028886d8131b6311b | Identical Git blob |
| 9 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt` | d48cdbe113cb5656912c524e8d71352d9d337097 | d48cdbe113cb5656912c524e8d71352d9d337097 | Identical Git blob |
| 10 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt` | 8d25043ffa3a0a3ab982193317819ea8a558dbef | 8d25043ffa3a0a3ab982193317819ea8a558dbef | Identical Git blob |
| 11 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` | 9e8c440977f1a694453e457d66a966248cebf908 | 9e8c440977f1a694453e457d66a966248cebf908 | Identical Git blob |
| 12 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` | 8ddcaee468401aad0ba59f86cdae434fc50c3fc5 | 8ddcaee468401aad0ba59f86cdae434fc50c3fc5 | Identical Git blob |
| 13 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt` | fbcffe7ad15d21b45a53df373610d1f62ee73068 | fbcffe7ad15d21b45a53df373610d1f62ee73068 | Identical Git blob |
| 14 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt` | f418e7fb22574d1714ad6e4352c8ae07ef0700c7 | f418e7fb22574d1714ad6e4352c8ae07ef0700c7 | Identical Git blob |
| 15 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidCallbackCoordinator.kt` | 8d4bb5c4c524bb6240a14e340a700ec574fd6039 | 8d4bb5c4c524bb6240a14e340a700ec574fd6039 | Identical Git blob |
| 16 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt` | f72bf66284497272e0ad799e5f306ad02e59e5eb | f72bf66284497272e0ad799e5f306ad02e59e5eb | Identical Git blob |
| 17 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | 1164d1a7bf9601f7839c670f0ac2002c0d5f204f | 1164d1a7bf9601f7839c670f0ac2002c0d5f204f | Identical Git blob |
| 18 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt` | 5ee451001398429e9e38319d3a9f78321de3d2ff | 5ee451001398429e9e38319d3a9f78321de3d2ff | Identical Git blob |
| 19 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResponseBuilder.kt` | b0a6de931fb41eb1ec2ed9e9f48b4a2dc2acf8d6 | b0a6de931fb41eb1ec2ed9e9f48b4a2dc2acf8d6 | Identical Git blob |
| 20 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt` | 1e3d03bdb4506a50b9e2036c75f16e839c56ca1e | 1e3d03bdb4506a50b9e2036c75f16e839c56ca1e | Identical Git blob |
| 21 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt` | 1eed9b529e2f483abe95bd0dc8b40742f8cea0e2 | 1eed9b529e2f483abe95bd0dc8b40742f8cea0e2 | Identical Git blob |
| 22 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt` | 80629c42e73bff15261f3a116996b510267454d3 | 80629c42e73bff15261f3a116996b510267454d3 | Identical Git blob |
| 23 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt` | bf8e46a86b982b69e3ee686afe4f46948ec260fc | bf8e46a86b982b69e3ee686afe4f46948ec260fc | Identical Git blob |
| 24 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/RegistrationPromptViewModel.kt` | 0c69d32868b0c262f325292c036bfbe22ee90595 | 0c69d32868b0c262f325292c036bfbe22ee90595 | Identical Git blob |
| 25 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/DevToolsViewModel.kt` | 636428e9559f83112707f8118dc676c77ca1a265 | 636428e9559f83112707f8118dc676c77ca1a265 | Identical Git blob |
| 26 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/AuthenticationPromptViewModel.kt` | 04ce5d504cdc9c3f4ef527b7efeb127cb82612ff | 04ce5d504cdc9c3f4ef527b7efeb127cb82612ff | Identical Git blob |
| 27 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/SelectCredentialUseCase.kt` | 8c0371d70f2d9d1155e40e6874454620e1f9ac25 | 8c0371d70f2d9d1155e40e6874454620e1f9ac25 | Identical Git blob |
| 28 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProvider.kt` | 7b55ed8d19fcf73f9b465a80e235785f36d16efe | 7b55ed8d19fcf73f9b465a80e235785f36d16efe | Identical Git blob |
| 29 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivation.kt` | 9e686b3b252bec563a4798575483da56a3ecb176 | 9e686b3b252bec563a4798575483da56a3ecb176 | Identical Git blob |
| 30 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/PostQuantumCrypto.kt` | 77653962a23a99da026d424189ea28204084172e | 77653962a23a99da026d424189ea28204084172e | Identical Git blob |
| 31 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt` | 0f304df2b50c965233af9cc6de2a37b796e6b47f | 0f304df2b50c965233af9cc6de2a37b796e6b47f | Identical Git blob |
| 32 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/Fido2CryptoService.kt` | d6e63f0a269ed64929f80afad0793854f97d51d8 | d6e63f0a269ed64929f80afad0793854f97d51d8 | Identical Git blob |
| 33 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/usecase/GetAssertionUseCase.kt` | 2bff7556710d33fab407022cd1362eb42239343a | 2bff7556710d33fab407022cd1362eb42239343a | Identical Git blob |
| 34 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleGattTransport.kt` | 0086e435cdcfd759ac0f17ad297b5cbf7eee0f88 | 0086e435cdcfd759ac0f17ad297b5cbf7eee0f88 | Identical Git blob |
| 35 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt` | 015a95577ab774ea450e4a4ce5e650bb3701e572 | 015a95577ab774ea450e4a4ce5e650bb3701e572 | Identical Git blob |
| 36 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidRequestOwner.kt` | 2c8d0808baf08454abea936409fda2d821045602 | 2c8d0808baf08454abea936409fda2d821045602 | Identical Git blob |
| 37 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcher.kt` | bdb98c629e5f3b19897dd5bea68761f5c2e8c678 | bdb98c629e5f3b19897dd5bea68761f5c2e8c678 | Identical Git blob |
| 38 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt` | 79f7365f3a87fbda587e6c32838eb462eb3255ff | 79f7365f3a87fbda587e6c32838eb462eb3255ff | Identical Git blob |
| 39 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleSessionOwner.kt` | dc37cf8b6a8a1ba334869707ad5bcc2dfeb03dd3 | dc37cf8b6a8a1ba334869707ad5bcc2dfeb03dd3 | Identical Git blob |
| 40 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BleNotificationWriter.kt` | fdfa586ed882e51482e94f95638461bedcc424bd | fdfa586ed882e51482e94f95638461bedcc424bd | Identical Git blob |
| 41 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/FidoBleGattServer.kt` | 130e7d76762e9709b6f8286ddd360b57eb87cf88 | 130e7d76762e9709b6f8286ddd360b57eb87cf88 | Identical Git blob |
| 42 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/NordicBleAdvertiserController.kt` | 2f079346301a54097703fafcc44fa252f94bb7af | 2f079346301a54097703fafcc44fa252f94bb7af | Identical Git blob |
| 43 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/HidReportSender.kt` | 55d13c8dac519e298b31ce5984a09b01496e13f7 | 55d13c8dac519e298b31ce5984a09b01496e13f7 | Identical Git blob |
| 44 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/ProcessTransportSelection.kt` | a71f24041d9c33631bf9de1456610f60b57135cb | a71f24041d9c33631bf9de1456610f60b57135cb | Identical Git blob |
| 45 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/U2fApduCommandHandler.kt` | d3d8d888c4927463d3b89e90fd4afca121f1cc68 | d3d8d888c4927463d3b89e90fd4afca121f1cc68 | Identical Git blob |
| 46 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/RawCtapOperation.kt` | f037d72c9fd7336399183b4b0fb3f4a3e8c24069 | f037d72c9fd7336399183b4b0fb3f4a3e8c24069 | Identical Git blob |
| 47 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt` | c4f0b81136f6bf7a96935709df4f0830fa5aeb9d | c4f0b81136f6bf7a96935709df4f0830fa5aeb9d | Identical Git blob |
| 48 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt` | bad0f53d1d33680fac125c164e88616f723cc15a | bad0f53d1d33680fac125c164e88616f723cc15a | Identical Git blob |
| 49 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryImpl.kt` | bb7a63fe08d66d5f1e8cd8daccc314b4aaeb50c0 | bb7a63fe08d66d5f1e8cd8daccc314b4aaeb50c0 | Identical Git blob |
| 50 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/CredentialRepositoryReadOperations.kt` | beb9acff9fe57c1bcafeebfed765cf9852945e46 | beb9acff9fe57c1bcafeebfed765cf9852945e46 | Identical Git blob |
| 51 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/DestructiveCredentialBatchReader.kt` | 331038fa49e6f0f40e6a7f4820e4117e33f103de | 331038fa49e6f0f40e6a7f4820e4117e33f103de | Identical Git blob |
| 52 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2SettingsRepositoryImpl.kt` | bd77560b279897b29cf3d1635fe5772011dc3a62 | bd77560b279897b29cf3d1635fe5772011dc3a62 | Identical Git blob |
| 53 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryImpl.kt` | 746f1da7790aa3e5c4c4fe2fe362718d91eb4a65 | 746f1da7790aa3e5c4c4fe2fe362718d91eb4a65 | Identical Git blob |
| 54 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialManagementViewModel.kt` | f2e3ad033770caec21026ba9670393d60b893c35 | f2e3ad033770caec21026ba9670393d60b893c35 | Identical Git blob |
| 55 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/management/CredentialListScreen.kt` | 57f1895ec31e3b0327c92e19bf73654d457d9175 | 57f1895ec31e3b0327c92e19bf73654d457d9175 | Identical Git blob |
| 56 | `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt` | (absent) | (absent) | Absent in both reviewed trees |
