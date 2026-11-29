# Candidate 3b diagnostic emitter host-only supplement 2 — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: six further candidate per-source dispositions: CTAP HID command dispatcher, Android BLE GATT server host, paired-device repository, MakeCredential handler, GetAssertion handler and transport-settings view model.
- Six retained exact-candidate host XML reports contain 62 passing cases with zero failures/errors. Tests inject synthetic channel IDs, packet bytes, platform status numbers, RP/account values, database/provider failures and settings errors, then inspect captured diagnostics. No tests were run during this review.
- All results are Host-only. Captured Kermit diagnostics do not establish production Logcat or other configured Android destinations, Bluetooth/GATT device behavior, or iOS/native output. GetAssertion coverage is specifically limited to the recorded no-credential diagnostics and does not prove every handler terminal path.

## Candidate source hashes

| Source | SHA-256 |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcher.kt` | `F4E669716CD76FAF4CA72DDF1E2EBD53731355C7A469098EFB10C73C6175E997` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt` | `82A1315DE4807646B48EBC0483F43414214A2FC02D835A0D910E0BB8A07050B3` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryImpl.kt` | `D27C2893CEABAC4B3D20F8F29A4664CB4E7AD9B4081C66F91ED1AC4A4EE5C196` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt` | `C0DF52DB3DF34EEBDC53395E123848B1422E4D0380809ED7CD3AE258350172D0` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt` | `380D96C0F38BF60375B5C34BB0A88D6D9627B479B32016610540A66786C5EBD9` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt` | `76D06AD872A9F20578905A2D92AC7BBD97CD99D56C77B9B8FF0AE3664F086B30` |

## Candidate test-source hashes

| Test source | SHA-256 |
|---|---|
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcherPrivacyTest.kt` | `6404D451C3D296735BC9954065DB107099F3E26352B636F76965A6F52AEA24FF` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHostPrivacyTest.kt` | `3AFE9496BA6040E1351D6AD7D79AF98BCB7553EE2AE77FECC328C80051302961` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryPrivacyTest.kt` | `95E255DE0BE95F9A24F106560D369EB64F4BD0809DD91D7C7C78D9953F15168D` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandlerValidationTest.kt` | `665E7B1C0D8F6DB4427B733B5BAE5939A1AE93571760830E4E15E277B644903F` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerTest.kt` | `458AEF8129403B471D3261906D0FFDFB6ABE0ACD0DB5FC108B1AAA4F0AA68EBE` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModelTest.kt` | `6129C526025232A27EAA77CDC8DB53F313B7209CA071F0C7F1ECE713C5C6CA24` |

## Retained candidate XML

| XML path | Tests | Failures | Errors | SHA-256 |
|---|---:|---:|---:|---|
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.CtapHidCommandDispatcherPrivacyTest.xml` | 4 | 0 | 0 | `F8D330D6194DFD7AA3C5DF437C3D5E5E796F82408D093C3570FE58FA6D8A0A88` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.transport.AndroidFidoBleGattServerHostPrivacyTest.xml` | 3 | 0 | 0 | `EF06A59C0DF6A23BE22477304EFD1E8E67CC0DF62DDEC7E1E96596386B052948` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.data.repository.PairedDeviceRepositoryPrivacyTest.xml` | 1 | 0 | 0 | `E86C3FEF6CE223CA81E646FAD761878557D3615CA9D43DB420189E4A23849857` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2MakeCredentialHandlerValidationTest.xml` | 25 | 0 | 0 | `221F3D5CA5BC8868EBD5247284305FEFAB1E274AB715F4CD9D4803D50F06657D` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.ctap2.Ctap2GetAssertionHandlerTest.xml` | 20 | 0 | 0 | `40D33224F4F98404C712E37CAD9E8F4E6706816BC24F01D090D16888E469E0CB` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.viewmodel.TransportSettingsViewModelTest.xml` | 9 | 0 | 0 | `D3DF5259164D0131141A7FC47BB0DF227C407B6F43EEBBF890CC8CBFE066F98C` |

## Source dispositions

| Source path | Assertion scope and limit |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/CtapHidCommandDispatcher.kt` | Host-only: captured diagnostics omit synthetic channel IDs, packet-byte markers and provider exception detail. Actual HID destination/device output remains open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/AndroidFidoBleGattServerHost.kt` | Host-only: status number, startup exception and cleanup exception details are absent from captured diagnostics. Physical GATT/device output and production destination remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/PairedDeviceRepositoryImpl.kt` | Host-only: update/delete diagnostics omit paired-device address and synthetic database exception details. Production destination and database/provider retention remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialHandler.kt` | Host-only: parameterized registration failure/success terminal-path assertions omit synthetic RP/account values and credential-ID labels from captured diagnostics. Configured Android destination and platform/provider output remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandler.kt` | Host-only, narrow: no-credential response diagnostics omit a synthetic RP association. Other handler paths and configured Android destinations remain open. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/TransportSettingsViewModel.kt` | Host-only: settings read/save failure diagnostics omit injected exception detail. Production Android destination remains open. |

The per-source register now has twelve additional Host-only paths across the two supplements. They do not close T122; configured destinations and remaining emitters still require evidence.
