# T161 Focused Host Regression Evidence — HEAD 5148c8b

- Date: 2026-11-29
- Exact tested revision: `5148c8b581237b4484b272d2a0bcdb772b031875` / tree `8a4c9e3e645aa5a5318e22175764cf9fda672a37`.
- Test scope: five targeted JVM/host test classes associated with changed security, data and FIDO2 code. The XML reports are retained in `evidence/t161-host-regression-head-5148-20261129/`; their bundle manifest SHA-256 is `cb327d98a44efdb066f148dde856c8dac42cd9394ee7d2bfa7f43bf20df936c0`.

| Gradle task and filters | Tests | Failures | Errors | Skipped |
|---|---:|---:|---:|---:|
| `:core:security:testAndroidHostTest` — `Bip39MasterSeedGeneratorTest`, `AesGcmEncryptedMetadataServiceTest` | 28 | 0 | 0 | 0 |
| `:core:data:testDebugUnitTest` — `VaultMutableJsonCodecTest` | 4 | 0 | 0 | 0 |
| `:feature:fido2:testAndroidHostTest` — `BluetoothHidTransportLifecycleTest`, `BaselineMeasurementsPrivacyTest` | 21 | 0 | 0 | 0 |
| **Total** | **53** | **0** | **0** | **0** |

These focused host tests provide current-revision regression evidence for the named classes only. They do not establish complete coverage of the 66-path delta, Android UI/device behavior, heap behavior, production signing/R8 behavior, live Bluetooth ceremony, or the T121/T122/T123 claims. T161 remains pending candidate-specific full impact mapping and independent review.
