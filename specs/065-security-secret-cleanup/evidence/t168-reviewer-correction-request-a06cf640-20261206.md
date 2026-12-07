# Reviewer follow-up — candidate `a06cf640`

**Purpose:** Request correction or confirmation of factual evidence-mapping statements in the independent review response. This follow-up preserves the reviewer-authored response, completed CSV, findings, and checksum manifest unchanged. It does not prescribe a disposition; the reviewer should determine whether each row remains unresolved, is accepted with a limited scope, or needs another rationale.

## Exact candidate and review response

- Candidate commit/tree: `a06cf6400fae57c991cbf2a4be97ded66fce269f` / `aeed8e59a53375f9da513773564584bb4ac2cd26`
- Capture run: `4fb9a9c4-3022-42bf-a643-c39ee818afc4`
- Trusted harness commit/tree: `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / `324b3a72d6701e425d8b827b458e393de64abfd4`
- Reviewer response: `evidence/t168-independent-review-response-a06cf640-20261206/`

## Evidence-mapping statements to reassess

### `U-APP-CLIPBOARD-DI-001`

The completed CSV says that no candidate-bound JUnit report or runtime supplement maps to this row and leaves it `Unresolved`. The source row is specifically `ChimaliApplication`'s production `ClipboardModule` registration.

The exact-candidate supplement `evidence/t168-candidate-a06cf640-20261206/clipboard-di-api29-api35-20261207/` binds `app/src/main/kotlin/com/chimali/ChimaliApplication.kt` at SHA-256 `a84919b46fcd152dd2f7ed12e2391f51c25ec505ad93d6d39dd563d309612b4c` and `VaultPasskeyWiringTest.kt` at SHA-256 `796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02`. Its named test obtains the production `ChimaliApplication` context, resolves `ClipboardManagerService` from the application Koin graph, asserts the `AndroidClipboardManagerService` implementation, and checks module-order resolution. The API 29 and API 35 reports are respectively `clipboard-di-api29-mia2.xml` (SHA-256 `9cbe3da803ebaec8fc35b3076e66f62fdfd57dab1f8fdfe229019b8df09725b9`) and `clipboard-di-api35-atd.xml` (SHA-256 `8bcb350374f0f3a7d1eb9f6806984e51efe605ea5f7133dd781d9212600776de`). The supplement verifier passes.

The same test and reports are accepted with limitations for `U-CLIP-DI-001`, whose source row is `ClipboardModule.kt`. Please reassess whether these results also support the narrower application-registration claim in `U-APP-CLIPBOARD-DI-001`. If it remains unresolved, please update the runtime-evidence statement to acknowledge the exact-candidate supplement and explain what assertion remains unsupported. Do not extend the DI result to clipboard publication, cleanup, process death, or erasure.

### `U-APP-DIAG-PROGUARD-PROBE-001`

The completed CSV says no candidate-bound test or runtime supplement maps to this row. However, `diagnostic-logcat-api29-api35-20261207/diagnostic-evidence-manifest.json` binds `app/proguard-rules-diagnostic-probe.pro` at the row's exact candidate SHA-256 `a9c65913a980f263ceb835da89563402c0ddba85675bcbdc5a2c660d171d2721`; that supplement records and verifies the diagnosticRelease direct-sink instrumentation on API 29 and API 35. The diagnostic-only R8 seam and devRelease signing limitations remain explicit. Please reassess the evidence mapping and either disposition only the narrow test-reachability claim or state why the evidence does not support it.

### `U-APP-SESSION-TRIM-001`

The completed CSV says no candidate-bound JUnit report or runtime supplement maps to this row. The exact-candidate `wallet-trim-api29-api35-20261207/wallet-trim-evidence-manifest.json` binds `ChimaliApplication.kt` at SHA-256 `a84919b46fcd152dd2f7ed12e2391f51c25ec505ad93d6d39dd563d309612b4c` and `app/build.gradle.kts` at SHA-256 `fe3060c492969a96ea0f162336a83d0e22a0a3739c755f80c61db62c8c33a31a`. Its test directly calls `ChimaliApplication.onTrimMemory` and observes the production `MasterSeedProvider` generation fence: API 29 report SHA-256 `06600cbeaec85b35157ceeab197f33aaf4921ee59efa7bc4658190b1049c839b`; API 35 report SHA-256 `d93aff877402bd0f900c5836db005f54ecd5373ec0a20d83144779b61c35f812`. The supplement explicitly does not simulate OS-delivered pressure or prove seed/key erasure. Please reassess whether the test supports a narrow callback-wiring assertion for this application-owned row, or update the evidence statement to explain why it does not.

### `U-APP-STARTUP-PERMISSION-LOG-001`

The completed CSV says no candidate-bound JUnit report or runtime supplement maps to this row. `diagnostic-logcat-api29-api35-20261207/diagnostic-evidence-manifest.json` binds the exact `MainActivity.kt` source hash (`62059b98d1b86964d582004252c348fae220f7e60dca742e5296e8241a05ac9e`) and the instrumentation test that invokes `logDeniedStartupPermissions` and checks the direct Android Logcat output. The API 29 report `diagnosticDebug-permission-api29-mia2.xml` is SHA-256 `f4d692b86cc4865e53cf28abd9d556bb21f0f403bda09bb975339b0dd066b303`; the API 35 report `diagnosticDebug-permission-api35-atd.xml` is SHA-256 `2f572174fa466335c2415a991079a795f6c0db4a5f825100fcf1845451f1ce03`. The test exercises the exact helper used by the permission callback and proves the fixed aggregate warning omits a synthetic permission name; it does not simulate Android permission-result delivery. Please reassess the narrow sanitization assertion or explain why this exact helper test does not support it.

### `U-FIDO-DB-SCHEMA-001`

The completed CSV says no candidate-bound JUnit report or runtime supplement maps to this row. The exact-candidate `local-profile-device-api29-api35-20261207/local-profile-evidence-manifest.json` binds `Fido2Database.sq` at SHA-256 `df6a7035a8748f76f93b88212e76481752a51d91dc7c78961e493c4c2d3ddeff`. `LocalProfileLifecycleTest` passes 7/7 on each device and instantiates the generated `Fido2Database.Schema` through `EncryptedDriverFactory`; its repository scenarios exercise selected credential, relying-party, consent, and encrypted-storage operations. The test does not cover every table listed by the inventory row or establish WAL/native/physical-media erasure. Please reassess only the exercised schema operations and retain untested tables/claims as unresolved, or explain why the current evidence does not map to this row.

### `U-APP-HEAP-AUDIT-VARIANT-001`

The completed CSV says no candidate-bound JUnit report or runtime supplement maps to this row. The exact-candidate `heap-vaultviewmodel-delete-a06cf640-20261206/evidence-manifest.json` records the `heapAudit` variant, its target APK digest, the candidate capture identity, and the `vaultViewModelDeleteClearsSyntheticListedItemOwners` run on API 29 and API 35. This is evidence that the audit variant was built and used for a synthetic heap cohort, while it does not by itself establish every inventory claim about isolated packaging or the lightweight application shell. Please reassess this narrow variant-use evidence or clarify the unsupported parts.

### `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001`

The completed CSV also says no candidate-bound report or runtime supplement maps to this row. The a06 diagnostic supplements bind `app/build.gradle.kts` at SHA-256 `fe3060c492969a96ea0f162336a83d0e22a0a3739c755f80c61db62c8c33a31a` and identify the executed `diagnosticRelease` target/test package IDs, variant, APK identities, and cleanup results. Please reassess whether those exact-candidate build/runtime artifacts support any narrowly scoped variant-configuration assertion; retain the production signing/R8 and release-behavior limits.

### `U-FIDO-INITIALIZER-WRITER-CONFIG-001`

The completed CSV says no candidate-bound JUnit report or runtime supplement maps to this row. However, `configured-writers-api29-api35-20261207/configured-writers-manifest.json` binds the exact-candidate `Fido2Initializer.kt` source at SHA-256 `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db`, `ChimaliApplication.kt`, and `ConfiguredFidoDiagnosticPrivacyTest.kt`. Its four API 29/API 35 `diagnosticDebug` and `diagnosticRelease` reports (8/8 tests) exercise the configured local and Logcat writers, redaction, rotation, and fixed fallback behavior. Please reassess this exact writer-configuration evidence for a narrow disposition. The row also covers stale authentication-notification cancellation and process-start behavior; these tests do not establish NotificationManager delivery/removal, production signing/R8, or broader startup behavior, which should remain unresolved unless separately supported.

### `U-SEC-MASTER-SEED-PROVIDER-API-001`

The completed CSV says `matching_suite_count = 0` for the interface source and leaves the interface-wide assertion unresolved. The exact-candidate `WalletMasterSeedProviderTest` report is present in capture `4fb9a9c4` (SHA-256 `f3124a3f6268b95ab9d5beb3344ae92b8335634108ea8fc682626cb3c3d10180`). Its test fixture declares the production instance as `MasterSeedProvider` and invokes the interface methods through that reference; the source is bound at `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/WalletMasterSeedProviderTest.kt` SHA-256 `b8ccf8e09ea824e5032ffb10f7bab36d807681cafdf5a381af65fd1a00945dac`. Repository search found one production implementation, `WalletMasterSeedProvider`; other implementations found are test doubles. Please reassess whether this supports a narrow current-implementation contract disposition. Do not generalize it to future or hypothetical implementations, or to external provider, native, persisted-copy, or full device-erasure guarantees.

### `U-FIDO-MNEMONIC-IME-POLICY-001`

The original response leaves this row unresolved because no candidate-bound report maps the IME/autofill policy source. A new exact-candidate supplement, `evidence/t168-mnemonic-ime-followup-a06cf640-20261206/`, records the focused `DevelopmentToolsScreenTest.manualRecoveryDisablesImeLearningAutofillAndExtractedText` on physical Mi A2/API 29 and API 35 ATD (1/1 each). It binds `SensitiveMnemonicInputPolicy.kt` at SHA-256 `4fc304c7e34e687b280bfa3e7e58f7b570959f0441b17eeb525c633f74f21676` and the test source at `e32a5b262c42bea7ec865db0b24367448227d01c838ce2b839273555a99ae919`, both identical to candidate `a06cf640`. The test submits only the synthetic word `synthetic` and verifies `EditorInfo` learning/extract/fullscreen flags, suggestion flags, empty surrounding text, and autofill exclusion. Please reassess the narrowly tested Android input-boundary behavior. Keep OEM keyboard/provider behavior, iOS, and external retention/erasure claims unresolved.

### `U-PREF-PROTO-SEED-001`

The response says no candidate-bound test or runtime supplement maps to `user_preferences.proto`. The exact-candidate `local-profile-device-api29-api35-20261207/` supplement binds `UserPreferencesSerializer.kt` at SHA-256 `b9746dec26dfb8033eb3dd9f97fca5d543a39a148af1fcb82b6526372606abb9`, `WalletMasterSeedProvider.kt`, and `LocalProfileLifecycleTest.kt`. Its `emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase` test passes on physical Mi A2/API 29 and API 35 ATD (7/7 class tests on each device); it writes through the production Android Keystore-backed provider and actual DataStore, asserts the persisted `encryptedWalletSeed` field is nonempty and does not contain the generated 24-word phrase, then clears/reconstructs the wallet. The candidate Kotlin model `UserPreferences.kt` binds as SHA-256 `425a2e508e3e2bedd55c982e6dcef139a4e83ecb75c80fcb4577f01ddcef5c4c`. The `.proto` file hash is `dced03ddba954f60bd2912fbad782ce3c2fa27d452e7d3397fa413376bceaa79`, but repository build/source inspection finds no protobuf Gradle plugin or source reference that compiles/consumes that file; the active runtime serializer is Kotlinx `ProtoBuf` over the Kotlin model. Please reassess whether the device test supports a narrow persisted-ciphertext/runtime-model assertion and whether the inventory row should be remapped from the non-executable `.proto` artifact. Retain unresolved claims about Okio/ProtoBuf/DataStore copies, heap/native/provider/WAL/file/media erasure, and any encryption guarantee beyond the tested provider path.

## Requested reviewer return

Please provide a reviewer-authored addendum or corrected response in a new sibling directory. Preserve the original response artifacts unchanged. For each row above, record the evidence mapping, any revised row disposition and rationale (or confirmation of the existing disposition with corrected factual wording), updated disposition totals if applicable, and the overall T168 status. T168 remains open unless all required review and evidence gates are satisfied.
