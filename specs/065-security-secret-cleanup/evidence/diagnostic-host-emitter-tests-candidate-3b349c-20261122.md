# Focused diagnostic-emitter host tests — candidate 3b

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `
ea09d615a0386bf9ac4aef64b3356173d00e0774
`.
- Checkout: clean detached worktree `feature065-candidate-3b349c`; Gradle 9.6.0; launcher JDK 25.0.5.1; Gradle daemon JDK 21.
- Scope: host output assertions and related behavior for CTAP, BLE/Bluetooth, HMAC/PRF, metadata migration, transport settings, and coroutine/latency tracing. No Android device or application package was used.

## Invocations

```powershell
.\gradlew.bat :feature:fido2:testAndroidHostTest --tests '*BluetoothHidCallbackCoordinatorTest' --tests '*Ctap2GetAssertionHandlerTest' --tests '*Ctap2MakeCredentialHandlerValidationTest' --tests '*AndroidFidoBleGattServerHostPrivacyTest' --tests '*BluetoothHidConfigProviderPrivacyTest' --tests '*CtapHidRequestOwnerTest' --tests '*HmacSecretProcessorZeroingTest' --tests '*PrfKeyDerivationTest' --tests '*SearchableMetadataMigrationTest' --tests '*TransportSettingsViewModelTest' --tests '*WarmUpHelperPrivacyTest' --tests '*LatencyProfilerUserWindowTest' --tests '*CoroutineTraceLifecycleTest' --tests '*GetAssertionUseCaseTest' --tests '*PairedDeviceRepositoryPrivacyTest' --console=plain --no-daemon --rerun-tasks
.\gradlew.bat :core:bluetooth:test --console=plain --no-daemon --rerun-tasks
```

## Results

Both invocations completed successfully. The FIDO command executed 15 test classes and the core Bluetooth task executed the module suite, including the permission-failure diagnostic test. Combined result: **171 tests across 16 reports; 0 failures, 0 errors, 0 skipped**.

| Result XML | Tests | SHA-256 |
|---|---:|---|
| `candidate-3b-test-results/TEST-com.chimali.fido2.bluetooth.BluetoothHidCallbackCoordinatorTest.xml` | 43 | `FCBDB72D27B35236F553952C4EC0B25C8EA6A3089007EC62CAB4A9AEF960A572` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml` | 1 | `2B24123F4F4D0ADD576627A19BEEEF3A65F1D2256A4D8500AD4C8042381ECE44` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml` | 20 | `B087A8E8F639D0E699528315AC92372D52818013E193448958FE7E919A3D15ED` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml` | 25 | `F14BFB6C81DA8946BE11CDBF5713D6CFBD728CEFE86BD99E6A24BB42643DAD45` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.crypto.HmacSecretProcessorZeroingTest.xml` | 5 | `C46B17099642F3718FC91DE056733D92492219109F0403E777363BD3C95FCD7E` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.crypto.PrfKeyDerivationTest.xml` | 9 | `846AE9CD1F5326252DFE92231C7CBA867111935343BB75A0E3EB4FEE2C6000D3` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.database.SearchableMetadataMigrationTest.xml` | 11 | `7668EC8B8DB001788C4A1E1BAA09C0DA6168BD5930F855FD48AB54630BE72709` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.repository.PairedDeviceRepositoryPrivacyTest.xml` | 1 | `D8CFB0150AD48C90CEB3C86D09B8443E54334CDBE0A70E76E3EB3EF76FDD66C0` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml` | 3 | `39193564F8BAA28271A44F0744ECEEE89751868FA73AB6B9F5A1AC0621EB9F68` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.data.transport.CtapHidRequestOwnerTest.xml` | 4 | `7AFFBAA06B9FA10C0DD1B751945CA34597641B2FE77F74C53515660047878685` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.domain.usecase.GetAssertionUseCaseTest.xml` | 24 | `AC509FCF338EE7422A6EF7EFB25544179FD41C6BE59CD1AAD1011427973B7373` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml` | 9 | `293106F5ABD814C4B527A6C0C5A67553AB6D6E4B9887699C095C0A7142472D1C` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.CoroutineTraceLifecycleTest.xml` | 7 | `6B504D27B0B12ABEE3CCAC2617B1CF331212B8B9C3D50948276A3A941403860B` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.LatencyProfilerUserWindowTest.xml` | 4 | `D11CA7F6DE53BCFB37AA5AC71D3BD99C7B853CFA477166D785A591F1D95B5DB1` |
| `candidate-3b-test-results/TEST-com.chimali.fido2.util.performance.WarmUpHelperPrivacyTest.xml` | 2 | `4F15E65E3ED7CF1CBE126933674AFCC2859A66A30894288E1E5990229B301B94` |
| `candidate-3b-test-results/TEST-com.chimali.core.bluetooth.impl.BluetoothHidAuthenticatorImplTest.xml` | 3 | `EF13D1DB8C972D0C7FCF06528281EF6AF0495CD20DF58D85D9E6E58CD8EDEACC` |

## Limits

These host assertions inspect source/configured-writer behavior and synthetic logger captures. They do not prove Android Logcat/file output for every emitter, release reachability, failure destinations, iOS diagnostics, or overall T122 completion.
