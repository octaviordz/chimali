# T168 inventory rationale remediation register

**Status:** implementation-author reconciliation aid; not a reviewer disposition or candidate approval. The candidate-bound source inventory and reviewer response remain unchanged.

**Source inventory:** `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`. Snapshot: `specs/065-security-secret-cleanup/evidence/candidate-e703-t121-inventory-refresh-20261128/source-inventory.json`. Entries checked: 732. Repeated rationale occurrences: 38.

The repeated rationale accurately describes only `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt`. The other entries now have source-specific implementation-author proposals below, including explicit scope limits and non-applicability where appropriate. These proposals still require independent review before being treated as corrected canonical inventory rationales.

| # | Candidate file path | Source set | Candidate blob SHA-256 | T168 response row(s) |
|---:|---|---|---|---|
| 1 | `app/src/main/res/xml/backup_rules.xml` | main | `865cae97840e81b9950d70457a05c5c1125a68364b0a83f44cd3daa030bc7e96` | — |
| 2 | `app/src/main/res/xml/data_extraction_rules.xml` | main | `cb029b35db0e976c087100424e16e14a6256b46962398887520e51508c3b5842` | — |
| 3 | `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt` | androidMain | `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371` | U-CORE-BUILDVARIANT-ANDROID-001 |
| 4 | `core/common/src/androidMain/kotlin/com/chimali/core/common/di/DataStoreModule.kt` | androidMain | `e1019b85496d3747474396ea22a4708c06db1fac9350b82e7263d5586fdcb0ca` | U-PREF-DI-ANDROID-001 |
| 5 | `core/common/src/commonMain/kotlin/com/chimali/core/common/BuildVariant.kt` | commonMain | `a4f3efea7ace05aefd18fca8c0546a2d0227f39ae1ea1b1dc295dc8f30a01962` | U-CORE-BUILDVARIANT-API-001 |
| 6 | `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferences.kt` | commonMain | `425a2e508e3e2bedd55c982e6dcef139a4e83ecb75c80fcb4577f01ddcef5c4c` | U-PREF-MODEL-001 |
| 7 | `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesDataStore.kt` | commonMain | `478cb2114e92b0afbb52e8fbca1e3a007cbf800d1b7297eb2d3a517521df1764` | U-PREF-DATASTORE-001 |
| 8 | `core/common/src/commonMain/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializer.kt` | commonMain | `aa59d2b7928cbab62ff606ce20f69754a4abbda4da0f5ed3cc11b5f741870cb1` | U-PREF-SERIALIZER-001 |
| 9 | `core/common/src/commonMain/kotlin/com/chimali/core/common/di/DataStoreModule.kt` | commonMain | `8e8b87eb764b1feffd9f281de5c9dcecd995bce6adb1217761e180a8b634cca9` | U-PREF-DI-EXPECT-001 |
| 10 | `core/common/src/commonTest/kotlin/com/chimali/core/common/datastore/UserPreferencesSerializerTest.kt` | commonTest | `3f22789e4cbda408ebf3f03135bebafdc1fda127033f2819ffbbac7abb3d5510` | — |
| 11 | `core/common/src/iosMain/kotlin/com/chimali/core/common/BuildVariant.kt` | iosMain | `a207a7f10bebd7b9091f1b162ee300e1a8e3fac83b04160079dae1b4117d900f` | U-CORE-BUILDVARIANT-IOS-001 |
| 12 | `core/common/src/iosMain/kotlin/com/chimali/core/common/di/DataStoreModule.kt` | iosMain | `1d9f577271118e4fc1c430e998ee8f31ae9c28079ddf812833c7120612c52f07` | U-PREF-DI-IOS-001 |
| 13 | `core/common/src/main/proto/user_preferences.proto` | main | `dced03ddba954f60bd2912fbad782ce3c2fa27d452e7d3397fa413376bceaa79` | U-PREF-PROTO-SEED-001 |
| 14 | `core/database/src/test/java/com/chimali/core/database/EncryptedDriverFactoryTest.kt` | test | `34609d781d5c6837f813491ae42aad7d07da177c38638e552b351c5c4df9757c` | — |
| 15 | `core/domain/src/commonMain/kotlin/com/chimali/core/domain/model/UserConsentRecord.kt` | commonMain | `373c094b1c13134687bb9fc26d15ec7c05185137f4136b9b4279aa65a40e7f8a` | — |
| 16 | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/data/crypto/LocalProfileLifecycleTest.kt` | androidDeviceTest | `cd1d41899bf83e34283c9b4238e4ee69b1cb89cac0bf5b3dcece38d8e0533b28` | U-FIDO-LOCAL-PROFILE-DB-TEST-001 |
| 17 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2GetAssertionHandlerPrfTest.kt` | androidHostTest | `e7455fd5fc35b40cb1a28e0cba80aef0de731f0d55eed209d6a48b154ad32267` | — |
| 18 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2MakeCredentialPrfInputTest.kt` | androidHostTest | `527ad710b550ef60f531eadbab6e509f4fd70d55eff30024a4d8f2fc72745ec2` | — |
| 19 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/PrfKeyDerivationZeroingTest.kt` | androidHostTest | `c1dd50812f5a412faaa1791325c453599e8453b08b9dc336ef21ef3388600be9` | — |
| 20 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/database/CredentialAuditSchemaTest.kt` | androidHostTest | `a8345e751c97093ba7a825fe37bce3f898304833aae7f747e86b2bdd2697932e` | — |
| 21 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/repository/CredentialRepositorySearchableMetadataTest.kt` | androidHostTest | `adf40ceeaa60e238e72e3c96b2f8a25f59a7d3d44fd43c09301cfb92a7e938ef` | — |
| 22 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/integration/AuthenticationConsentStateOwnershipTest.kt` | androidHostTest | `858d9a527c4540d74d11c0abdb5e30c5b3628f437c6bc624e6ef0d675125ffb7` | — |
| 23 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/error/Fido2ErrorHandlerTest.kt` | androidHostTest | `7737ed6989dbbc910091cd61519f5696ecfdd1da362987d305662847aa32ac23` | — |
| 24 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/viewmodel/Fido2HomeViewModelTest.kt` | androidHostTest | `5a578c523ca31aa4b9db81b9f48aa38975613b6edcd71c4b0a90ba2ba8fdeffa` | — |
| 25 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/security/SecurityStorageIntegrityTest.kt` | androidHostTest | `f71d75978762288aa1b426caf8690997dcc3e8da08d4b70d5b09437490931646` | — |
| 26 | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriterTest.kt` | androidHostTest | `19c839d71d5d8718c8ce249222e2b7dc1c768e3a811a49901864b8566ac88df9` | — |
| 27 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt` | androidMain | `074c73cb958a5be7c3bfddf2f4b2a73c8912aa9d9706246b6057ba38c9fa4201` | U-FIDO-BT-CONFIG-DEVICE-LOG-001 |
| 28 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/PasskeyCredentialDao.kt` | androidMain | `1b563f4b204595d07488999ead358cf4a3b538bba48704ba8b40d0f81d094183` | U-PASSKEY-DAO-WRITE-001 |
| 29 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/dao/UserConsentRecordDao.kt` | androidMain | `6f32fa8ae89f5aa2c6e75cf018975bb5ebb9cc924ede848d12d94597464dd20b` | U-CONSENT-DAO-001 |
| 30 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/repository/Fido2RepositoryImpl.kt` | androidMain | `b40db4db8a7818422e0539bb52814fdd8588d699efb4cd93501857239bc34c87` | U-FIDO-LEGACY-REPOSITORY-IMPL-OWNER-001 |
| 31 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/Fido2Transport.kt` | androidMain | `6a25770a0a8843cafb1e145d7845856cc02ba85715c9de99c75f97a4aba17acd` | U-FIDO-CONNECTED-HOST-TRANSPORT-001 |
| 32 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/repository/Fido2Repository.kt` | androidMain | `edb54031368fe3f95e861aef736d0f8230662ec0c75b0ef7d6a8088f85d8c827` | U-FIDO-LEGACY-REPOSITORY-API-OWNER-001 |
| 33 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/Fido2Service.kt` | androidMain | `06c14ffe67d4bc5d5c86b86a4d72eccd66c45046016a80d2362b319cec9a94ef` | U-FIDO-LEGACY-SERVICE-API-OWNER-001 |
| 34 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/service/impl/Fido2ServiceImpl.kt` | androidMain | `ffee49e5eea6f497ba834c0d783836e20ef0dd9b1adb95b0972275dfeb9a368d` | U-FIDO-LEGACY-SERVICE-IMPL-OWNER-001 |
| 35 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` | androidMain | `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db` | U-FIDO-INITIALIZER-WRITER-CONFIG-001 |
| 36 | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/viewmodel/Fido2HomeViewModel.kt` | androidMain | `2fd52a003284e1c01e40af4ee8e9a0a753334b4e3a4915fb50c86cce0cdbbc57` | U-FIDO-CONNECTED-HOST-VM-001 |
| 37 | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt` | androidTest | `a76e8e3d2789e7f388a851a9f9ac34f2ba6b63c9971e93c62e333beb1bc17d9f` | U-FIDO-AUTH-PROMPT-TEST-OWNER-001 |
| 38 | `feature/fido2/src/commonMain/sqldelight/com/chimali/fido2/data/database/Fido2Database/2.sqm` | commonMain | `d3660d090fcb1da96ba598d44e882485f15973e4edba5a2fdea6f44c307ef9ae` | U-FIDO-MIGRATION-2-001 |

## Source-specific rationale proposals

On 2026-11-30, all 38 listed content SHA-256 values were recomputed from exact candidate `e70363d947cf8245d59dd750fe6294daf93f0a21` blobs; **38 matched, 0 mismatched**. Git blob identity was also compared between that source inventory and reviewed candidate `00dfb94b8cbf41214b93302b99f5924e2cc34a38`; **all 38 paths are byte-identical across both candidates**. The following descriptions are implementation-author proposals grounded in those unchanged candidate files. “Not a direct byte owner” means the file describes a contract, configuration, or test boundary; it is not evidence that runtime or platform copies are absent. These are not reviewer dispositions.

| # | Candidate-specific rationale proposal |
|---:|---|
| 1 | Android full-backup rules exclude root, files, databases, shared preferences, external storage, and device-protected counterparts. This is static configuration; merged-manifest and OS behavior are not tested by this XML. |
| 2 | Android data-extraction rules exclude the same storage domains for cloud backup and device transfer. This is a static export policy; it does not prove release or OEM behavior. |
| 3 | Android `isDebug` reads `FLAG_DEBUGGABLE`, falls back to a system property when the application context is unavailable, and logs fixed diagnostics on reflection failures. It gates debug behavior; it does not own credential buffers. |
| 4 | Android Koin bindings create preferences DataStore under the app files directory and provide `EncryptionWrapper`. This chooses persistence dependencies; the module alone does not prove every sensitive preference is encrypted. |
| 5 | Common code declares the expected `isDebug` platform property. It is a cross-platform build-state contract and has no secret-byte ownership. |
| 6 | `UserPreferences` models serialized settings, including `encryptedWalletSeed` plus feature and transport preferences. It can carry encrypted seed text; the data class performs no encryption or string-copy erasure. |
| 7 | The common DataStore factory binds the serializer to an Okio file at a caller-supplied path. It defines preference I/O, not cryptographic protection or path-specific backup policy. |
| 8 | The common serializer reads and writes protobuf preferences, returns defaults for empty input, and maps decode/I/O corruption to `CorruptionException`. It serializes the seed field as provided; it does not encrypt or wipe immutable serializer copies. |
| 9 | Common Koin code declares the expected platform-specific `dataStoreModule`. It is a DI contract, not a runtime storage owner. |
| 10 | Common tests round-trip preferences and assert defaults, transport settings, and unrelated-field preservation with synthetic values. They validate serialization, not encryption or platform file lifetime. |
| 11 | iOS `isDebug` delegates to `Platform.isDebugBinary`. It exposes platform build state and does not own secret material. |
| 12 | iOS Koin bindings create preferences DataStore under the user Documents directory. This defines a persistent path; it does not set file-protection attributes or establish backup exclusion. |
| 13 | The protobuf schema defines preference fields, including `encrypted_wallet_seed` as a string. It is a persistence schema, not proof the value is encrypted or memory copies are erased. |
| 14 | `EncryptedDriverFactoryTest` exercises deterministic database-key derivation and encrypted-driver/session behavior with synthetic seeds, temporary files, and a mocked master-seed provider. It cannot prove Android Keystore or disk erasure. |
| 15 | `UserConsentRecord` owns its RP association as `SensitiveText`, validates construction, and exposes explicit erasure for that owner. It does not prove UI, persistence, or platform copies are erased. |
| 16 | `LocalProfileLifecycleTest` is Android device-test coverage for local credential/profile persistence, session/key-provider lifecycle, database access, and terminal cleanup using test fixtures. Source presence alone is not execution evidence. |
| 17 | `Ctap2GetAssertionHandlerPrfTest` validates PRF input/output model encoding, salt-count constraints, and synthetic-output cleanup. It does not exercise live CTAP key agreement, salt authentication, or encrypted output. |
| 18 | `Ctap2MakeCredentialPrfInputTest` verifies registration ignores unused PRF derivation and clears decoded synthetic salts on failure/cancellation. It does not demonstrate hmac-secret protocol support. |
| 19 | `PrfKeyDerivationZeroingTest` retains synthetic PRF output arrays and checks `PrfExtensionOutput.clear()` zeros them. This does not cover provider, UI, or protocol copies. |
| 20 | `CredentialAuditSchemaTest` checks credential/consent audit-time columns and updates against the generated database schema. It covers persistence metadata, not credential-payload secrecy or deletion. |
| 21 | `CredentialRepositorySearchableMetadataTest` exercises lookup-token ownership, searchable metadata encryption/hydration, query failure/cancellation, and projection rollback with synthetic database fixtures. It does not establish driver or disk erasure. |
| 22 | `AuthenticationConsentStateOwnershipTest` checks RP and credential owners in synthetic consent/selection states across replacement, terminal outcomes, and cleanup. It does not establish Compose accessibility-tree or renderer erasure. |
| 23 | `Fido2ErrorHandlerTest` checks fixed user-facing messages and CTAP status mapping. It is not a secret owner and cannot alone prove upstream exception text is never logged. |
| 24 | `Fido2HomeViewModelTest` exercises transport state and connected-host display-name cache lifecycle with synthetic device/alias values. It covers display metadata, not passkey key ownership. |
| 25 | `SecurityStorageIntegrityTest` checks a plain SQLite file baseline and documents a separate Android encrypted-driver assertion. The host test itself uses a plain test driver; it is not evidence production storage is encrypted. |
| 26 | `LocalCrashReportingLogWriterTest` exercises creation, append, and rotation of a temporary local log file. It covers writer/file lifecycle, not every runtime sink or end-to-end redaction. |
| 27 | `BluetoothHidConfigProvider` lazily resolves shared HID tuning configuration and emits a fixed informational message. It owns configuration state, not credentials or host-address data. |
| 28 | `PasskeyCredentialDao` persists credential metadata, derives RP/user lookup tokens, encrypts searchable metadata, and uses temporary byte-array projections around database operations. External SQL/JDBC copies remain outside its local cleanup proof. |
| 29 | `UserConsentRecordDao` persists RP consent data using a derived lookup token, omits optional IP/user-agent/device fields, and clears temporary RP bytes/token after insertion. It does not prove driver or disk erasure. |
| 30 | `Fido2RepositoryImpl` is a legacy adapter: list/delete delegate to `CredentialRepository`, while registration is a mock placeholder returning a fixed encoded ID. It is not the key-derivation owner; the placeholder must not be mistaken for a completed ceremony. |
| 31 | `Fido2Transport.kt` defines transport states, device references, and the transport lifecycle interface. It is a connection contract; downstream transport implementations own callback/report buffers. |
| 32 | `Fido2Repository` declares legacy register/list/delete operations over credential/domain types. It is an abstraction boundary without concrete persistence or erasure behavior. |
| 33 | `Fido2Service` declares the FIDO service API for registration, assertion, listing/deletion, and support status. It is a contract, not an owner or proof implementations behave identically. |
| 34 | `Fido2ServiceImpl` delegates MakeCredential to `RegisterCredentialUseCase` and legacy operations to `Fido2Repository`. It routes calls but does not own key bytes or prove registration reachability. |
| 35 | `Fido2Initializer` clears stale authentication notifications, configures debug privacy-scrubbed Logcat and local log writers, and starts crypto warm-up. It owns process initialization, not ceremony buffers or every logger sink. |
| 36 | `Fido2HomeViewModel` exposes transport state and a while-subscribed connected-host display name from current device/paired-device aliases. It can retain display metadata for the stop timeout; it does not own passkey keys. |
| 37 | `AuthenticationPromptScreenTest` drives the prompt with synthetic consent text, checks UI semantics, and erases its synthetic `SensitiveCredentialText` owners in teardown. It does not establish accessibility, IME, screenshot, or renderer-copy cleanup. |
| 38 | SQLDelight migration 2 copies credential rows, replaces the table/index/view, and removes the RP/user uniqueness constraint. It migrates persistent data; it is not a zeroization routine and does not prove migration/runtime copies are erased. |

These proposals correct the file-to-description mismatch but do not retroactively alter the pinned inventory or resolve affected T168 rows. Reviewer acceptance and a corrected candidate-bound inventory digest remain separate gates.

## Reconciliation guardrails

- Do not edit the reviewer-owned T168 response, historical T121 inventory snapshots, or their pinned manifests in place.
- For each path, verify its candidate blob hash against candidate `00dfb94` and inspect that source before writing a source-specific rationale.
- Any correction to a candidate-bound canonical inventory requires a refreshed inventory digest and independent review; it cannot inherit the old candidate disposition.
- This register is a work aid only. It does not resolve the 343 open T168 dispositions or establish reviewer independence.
