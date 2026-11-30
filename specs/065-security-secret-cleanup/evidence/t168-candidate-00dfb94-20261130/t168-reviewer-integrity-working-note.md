# T168 reviewer integrity check — working note

Candidate reviewed: commit `00dfb94b8cbf41214b93302b99f5924e2cc34a38`.

On 2026-11-30, independently hashed the 56 distinct test source blobs referenced by the 347 response rows using `git show` on the candidate. All referenced source hashes matched. Checked each row's retained report paths and SHA-256 values against `t161-full-host-regression-candidate-00dfb94-20261129`; every row's set of report digests matched its files. The crosswalk's path and digest lists are independently ordered, so positional pairing gives false mismatches (for example, the legacy metadata fixtures list two report hashes in reverse path order). This check establishes file integrity, not assertion adequacy or candidate build provenance.

For five rows that previously noted an unchecked candidate report, inspected the XML suite counts, failures, errors and skips, verified their hashes appear in the T161 manifest, and checked the listed method names are present. The response entries now record those checks. Device execution and heap coverage remain separate questions.

All 347 rows have provisional entries. The row-level review and reviewer independence have not been fully audited; T168 remains open. The initial packet manifest records the original blank template digest and should not be represented as the digest of the edited response. A final response digest and reviewer record must be captured once the review is complete.

## Candidate and retained-report audit

Verified the repository HEAD is `00dfb94b8cbf41214b93302b99f5924e2cc34a38` and its tree is `1ff8840a2709104eae2eb42a68e91d25304881c3`. Recomputed candidate Git-blob SHA-256 for all 347 response rows (313 distinct source paths): zero mismatches. Verified all 200 files in the T161 SHA-256 manifest: zero mismatches; manifest digest is `c2efef2804f0f54fbfab4eea9f0bc22368e6546adcbb6bc59bcd7d5dc8030e26`. The 56 reports linked by the rows contain every one of the 1,035 usage-to-method links, with no reported failures, errors or skips. These figures are integrity and reported execution checks, not a finding that every assertion is sufficient.

As of this audit, the response has 347 unique rows and no empty reviewer cells; all 347 dispositions are unresolved. 123 assertion entries say not assessed, and none of those rows has a crosswalk-linked test source. A missing crosswalk link is not evidence that no relevant tests exist. The remaining evidence review, adequacy decisions, independence record and final response digest remain open.

## Focused finding recheck

Re-inspected the exact candidate clipboard observer and isolation-test sources. The observer always writes `sensitiveFlag` (using JSON null when unavailable), while `assertMetadataOnly` compares an exact key set that omits it. A completed observer control record therefore fails that assertion; an assumption skip cannot be counted as a pass. Also rechecked the candidate credential-list macrobenchmark: its target package has a replace-with-actual-package comment, and navigation and scrolling are conditional, so the benchmark can proceed without proving it exercised the intended list.

Corrected `U-FIDO-U2F-CID-LOG-001`: the carried-forward named test file is absent, but the relevant short-APDU CID diagnostic assertion is in candidate `CtapHidCommandDispatcherPrivacyTest`. Its retained T161 XML reports four passing tests and is listed in the manifest. The assertion does not exercise valid CBOR handoff.

## Response-to-crosswalk consistency

Compared all 347 response rows with the candidate gap/report crosswalk by usage ID. All 29 shared non-reviewer fields match in content. There are 21 textual differences in the ordering of pipe-delimited method/source lists; comparing each such list as a set yields no content differences. The response and crosswalk each contain 347 unique usage IDs. These ordering differences are navigational, not evidence that report paths correspond positionally to digest entries.

This consistency check does not assess the semantic correctness of each carried-forward owner or requirement mapping. The review must not infer that those mappings are accepted merely because source and crosswalk hashes agree.

## T161 capture scope audit

Parsed every retained host XML suite: core-security 75 tests/13 reports, core-data 56/9, and feature-fido2 1,373/176, totaling 1,504/198 with zero reported failures, errors or skips. The manifest-verified `device-api29/diagnosticRelease-instrumentation.xml` records one passing `DirectFidoPerformanceLogcatPrivacyTest.diagnosticReleaseSuppressesDirectPerformanceLogcat` case. The exact candidate release-test source creates a synthetic marker-bearing packet, invokes the direct measurement sink, checks the debug/release flags and captured Logcat window, and asserts raw/Base64/hex marker and direct timing output are absent; it also checks a disconnect window.

The report and README bind this result to the named candidate and one API 29 diagnostic-release device; the XML alone does not prove a signed production artifact, universal logging/privacy behavior, other platform destinations or heap cleanup. Test report counts and absence of failures are not substitutes for per-owner assertion review.

## T167 process-termination timing correction

Verified all 19 entries in the T167 SHA-256 manifest. In `process-termination-api29.json`, publication elapsed time is 679906649 ms, observer `marker-match` is at 679910469 ms (3,820 ms later), scheduled deadline is 679936649 ms, and test cleanup observed `absent` at 679910720 ms. The observation and cleanup both precede the deadline. Corrected the response and preliminary findings to avoid claiming that this run observed retention after 30 seconds or by itself violated FR-006; the requirement allows a verified, correctly handled platform limitation. The capture-controller versus candidate-controller identity limitation remains.

## Follow-up reachability checks

Candidate `Fido2ServiceImpl.registerNewCredential` delegates to `Fido2RepositoryImpl.registerCredential`, whose placeholder encoded ID decodes to 13 bytes; `CredentialId` requires at least 16 and throws before `Outcome.Success` is returned. Exact-name search of candidate app/core/feature sources found no caller of `registerNewCredential` beyond the interface and implementation. Dependency-injection registration alone does not prove a live production route. The corresponding response row now records this scope.

Candidate `Ctap2ResponseBuilder` advertises `hmac-secret`; `Ctap2GetAssertionHandler` processes extension inputs, modifies the returned authenticator data's ED flag and appends encoded extension data, but returns the already-produced assertion signature. `GetAssertionUseCase` signs its original authenticator data concatenated with the client-data hash. Therefore an extension-bearing response appears to change signed bytes after signing and should fail ordinary signature verification; an end-to-end verification run is still needed. The processor also explicitly documents a simplified raw-salt mode. This observation is not a claim that a standards-compliant client successfully reaches that path or that the full protocol security impact has been established.

## Extension-signature assertion coverage

Rechecked candidate `Ctap2GetAssertionHandlerTest`: the extension response cleanup case uses a fixed synthetic signature and asserts buffer cleanup and output contents, not cryptographic signature verification. Its missing-seed case asserts extension omission. `Ctap2GetAssertionHandlerPrfTest` tests PRF input/output model and map structure, not a signed end-to-end response. Retained T161 XML reports 20 and 9 passing tests respectively, both with manifest-listed hashes. Consequently neither passing suite resolves the signed-authenticator-data concern; the response row now identifies this limitation.

## Unlinked error-boundary test

The crosswalk does not link a suite to U-CORE-FUNCTIONAL-CATCHING-001, U-CORE-DOMAIN-ERROR-MODEL-001 or U-CORE-OUTCOME-ERROR-CAUSE-001. Candidate `FunctionalCatchingPrivacyTest` nevertheless asserts the default helper returns a fixed UnknownError with null cause, rethrows cancellation and fatal errors, and does not invoke the mapper on fatal error. Updated those three response rows to reflect the partial source-level assertion coverage. No candidate-bound test report was verified in the T161 bundle, and the assertions do not guarantee safety of caller-supplied error text or mappers. This illustrates why an absent crosswalk link is not proof that no test exists.

## Additional unlinked candidate tests

Inspected candidate tests for the Bluetooth configuration diagnostic, Bouncy Castle warm-up diagnostics, custom field representation, wallet trim policy, assertion candidate selection, deletion use cases, credential page ownership, assertion request options, make-credential challenge decoding, CBOR test mock cleanup, attestation model, paired-device repository diagnostics, security dependency injection and vault navigation. Updated the corresponding 15 rows with assertion-specific limitations. The relevant FIDO and core-security suites have candidate-bound T161 reports where recorded in the rows; app and vault suite reports were not located in that bundle. A missing crosswalk link alone does not establish an absence of tests. These remain provisional assessments: their unresolved dispositions do not certify completion of all required row-level source, requirements, assertion, runtime and heap comparisons.

## Synthetic fixture dispositions

Reassessed the four vault legacy JSON resources as test-only usages. Candidate VaultMetadataLegacyCompatibilityTest constructs synthetic events and snapshot, compares encoder output against the four frozen resources, checks decoded fields, and invokes owner cleanup in finally; the tests do not assert post-cleanup zeros and setup before the try has exceptional-path limits. The two linked candidate host suites have retained T161 reports. These four rows are accepted with limitations for the synthetic fixture use only; production persistence, heap, and cleanup are separate unresolved claims. Updated seven more rows with unlinked candidate test assertions and their evidence boundaries, including the fact that the measurement report field-name test does not inspect arbitrary string values.

## Additional diagnostic and preferences evidence

Candidate ConfiguredFidoDiagnosticPrivacyTest uses AndroidLogDirectoryProvider with isolated and failing Context wrappers and checks rotation redaction and fixed fallback without synthetic marker or private path. Earlier-candidate device XML was located, but no candidate-bound T161 report for this test was found. Updated the Android provider and provider-contract rows without extending the result to all implementations or runtime destinations.

Candidate Git search found the production encryptedWalletSeed writer sites in WalletMasterSeedProvider. Its import and bootstrap paths call encryptMnemonic before DataStore update. The candidate WalletMasterSeedProviderTest uses a fake encryption wrapper that returns a copy of plaintext and the bootstrap assertion checks that the stored value is nonempty; it does not prove ciphertext confidentiality. Candidate UserPreferencesSerializerTest tests round-trip and preservation of synthetic string values. Updated the DataStore, preference-model, and proto rows to distinguish these observations from provider, filesystem and heap guarantees.

## FIDO schema, migration, and driver evidence

Candidate CredentialAuditSchemaTest and SearchableMetadataDaoTest exercise SQLDelight with in-memory SQLite, including synthetic credential/RP fields, audit updates, token matching and logical deletion; their candidate-bound T161 reports pass. Candidate Fido2DatabaseCredentialMigrationTest migrates a synthetic version-1 database to the current version and checks preservation and multiple credentials; the candidate-bound report records two passing tests. These do not observe on-disk pages, WAL, backup or every migration path.

Candidate Fido2Module binds Fido2Database.Schema to EncryptedDriverFactory, whose createDriver derives a key from the wallet root, calls SQLiteMCDriver with Key.raw, and clears its owned seed and derived key. Candidate SQLiteMCDriverIntegrationTest checks correct-key reopen and wrong-key failure for a temporary VaultDatabase; only an older candidate-3b report was located for that suite. This source-level configuration and differently scoped test do not establish actual candidate FIDO database encryption or physical deletion on Android. Updated the database composition, migration and schema rows accordingly.

## Vault ownership tests outside the crosswalk

Candidate VaultStateOwnershipTest asserts title and payload buffers are zero after clearSensitiveMemory, while VaultDeciderTest exercises command/event values but its Deleted case starts with default empty title/payload and checks only deleted status and sequence. No candidate-bound T161 common-test report was located for these suites. Candidate VaultRepositoryImplIntegrationTest checks synthetic create/update/delete and a second read after clearing the first returned item, using in-memory SQLite and a copying fake encryptor; no candidate-bound T161 vault report was located. Candidate VaultMetadataBufferOwnershipTest has a retained T161 core-data report and checks selected event/snapshot byte and key cleanup on success, failure and cancellation. Updated the state, command, repository, item and event/snapshot contract rows without extending those results to untested consumers, implementations or physical storage.

## Registration model assertions

Candidate Fido2DomainModelsTest checks selection criteria flags, description, equality and size validation but not credential-ID erasure. Candidate RegisterCredentialUseCaseTest has a result-cleanup case that checks selected attestation response arrays are erased while the request challenge remains intact. Verified its exact testcase in the candidate-bound T161 nested-suite XML with no failure. The selected assertions do not prove all production caller paths or provider copies. Updated the corresponding criteria and result rows.

## Finding-record consistency check

Rechecked that the clipboard observer unconditionally writes sensitiveFlag, including JSONObject.NULL, while the isolation test asserts an exact key set that excludes it. Added candidate source locations for this mismatch and the post-signature authenticator-data modification. Corrected the preliminary findings to reflect the current four limited fixture acceptances and 343 unresolved rows. Confirmed candidate BRD NFR-SEC-010, 030, 040, 041 and 050 and Feature 065 FR-002 through FR-016: these are broader than host-test success, and missing evidence or a platform limitation must remain explicitly scoped rather than represented as a passing production claim.

## Inventory file-rationale misattribution

The e703 refresh source-inventory.json contains the exact Fido2Initializer logging-and-stale-notification rationale on 38 file records. Only the initializer path describes that initializer; 37 records name other files. The candidate-tree source-inventory.json has the same 38 descriptions. Twenty-three of those file descriptions appear in the 347-row crosswalk, including the correct initializer row; flagged the other 22 in their reviewer rationales without altering the carried-forward canonical fields. The other 15 misattributed files are outside this response set. Matching raw source hashes do not establish semantic correctness of these file descriptions. The finding is also recorded in the preliminary findings.

## Direct e703 inventory comparison

Compared all 347 response usage IDs and candidate paths directly against the e703 refresh source-inventory.json, rather than only against the derived crosswalk. Every ID and file path is present; each file lists the usage ID. The carried-forward file source set, platform, disposition and rationale, and usage symbol, classifications, boundaries, requirements, categories, owner, borrowers, transfer, terminal events, persistence/logging restrictions, evidence references and status match their e703 records. This validates transcription and linkage only: the 22 flagged initializer-rationale misattributions demonstrate that faithful transcription does not establish semantic accuracy.

## Reset and synthetic performance tests

Candidate SimulatedAssessmentFixture invokes Ctap2ResetAuthenticatorHandler with an empty synthetic request and checks a success status; SimulatedLatencyAssessmentTest verifies synthetic attempt outcomes and calls fixture.dispose in finally. ResetAuthenticatorUseCaseTest separately verifies repository delegation and success/failure results. Candidate T161 reports for both suites pass. Candidate source search finds handler use in the synthetic fixture but no production call site; the handler source expressly warns not to route it until the required user-presence and power-up checks are implemented. The tests do not prove those checks or real storage cleanup.

SimulatedLatencyAssessmentTest serializes and parses a synthetic measurement report and checks attempt count and disposition; it does not test arbitrary strings for sensitive values or verify every fixture buffer and provider key is erased. Updated the reset, synthetic fixture, workload metadata and JSON-output rows with these bounded assertions.

## Unlinked cryptographic fixture and CTAP builder tests

Candidate PostQuantumCryptoTest reads the checked-in ML-DSA synthetic reference fixture, compares the derived public-key digest, verifies the reference signature and rejects an altered message. Its exact candidate-bound T161 testcase passes; the test does not rerun the reference generator or establish provider/string cleanup. Candidate Ctap2ProtocolTest verifies normal-completion clearing of serialized authenticator data and status-prefix staging while borrowed inputs remain intact; Ctap2Fido21FlagsTest explicitly checks GetInfo advertises hmac-secret. Both candidate-bound T161 suites pass. These do not test all exceptional cleanup paths or a signature over the extension-bearing handler response. Updated the corresponding fixture and response-builder rows.

## Bluetooth platform-exception path

Inspected candidate BluetoothHidCallbackCoordinatorTest: its adapter-waiter privacy test injects a SecurityException and asserts a nonempty diagnostic without the synthetic marker or attached throwable. The exact candidate T161 testcase passed; updated the previously unlinked adapter-waiter row.

In contrast, candidate BluetoothHidDeviceWrapper.initialize catches a getProfileProxy SecurityException and passes the original throwable to Logger.e, then retains it as the cause of BluetoothPermissionDenied. Candidate Fido2Initializer installs a privacy wrapper for debug Logcat and a local writer that omits throwable details, so this source observation alone does not show an actual sensitive production output. Other configured logger/error consumers can receive the original object. The linked wrapper initialization test starts with a proxy already set and does not exercise this catch, and Fido2ExceptionPrivacyTest checks eight fixed identifier messages without a cause rather than this Bluetooth exception. Updated both response rows and the preliminary findings; production exposure remains unproven.

## Bluetooth exception propagation follow-up

Candidate BluetoothHidTransportImpl.connect calls initialize().getOrThrow(), catches Fido2Exception, logs fixed text and returns that same exception. ProcessTransportSelection passes the failure to the attempt owner and concurrent waiters, then clears its activationDeferred reference in finally. Fido2TransportService passes failed connect results to logTransportLifecycleFailure, which emits only a fixed operation label and does not attach the error. Updated the two response rows and finding to distinguish demonstrated propagation from an unproven sensitive-message or production-output claim.

## Authentication state ownership assertions

Candidate AuthenticationConsentStateOwnershipTest checks that consent-state RP owners are independent from their source and erased after verification, cancellation, replacement or ViewModel teardown while the source remains intact. A separate test directly erases a synthetic SelectingCredential state and asserts RP text and credential metadata/ID buffers are zero. The candidate-bound T161 XML records all five parameterized and ordinary cases passing. Updated the state owner and the two related chooser/dialog rows, distinguishing direct host-state assertions from unproven Compose, accessibility and caller-handoff lifetime.

## Credential repository contract and implementation

Candidate CredentialRepositoryImplTest checks rejected credential and summary admission, selected owner cleanup after failed result-wrapper creation, cancellation propagation with source row bytes zeroed, and independent concurrent search collectors whose selected user-name owners are erased separately while the query stays intact. The candidate-bound T161 report exists. Updated the repository API row to identify these implementation-specific assertions without treating them as proof for every implementation, operation or caller.

## Historical physical heap cohort comparison

Inspected heap-candidate-physical-api35-20261122.md and verified all 16 listed sanitized analysis-file SHA-256 digests. That cohort is bound to older commit 2627644, not the reviewed 00dfb94. It reports wallet, passkey, vault-note and vault-password/card synthetic observations, including terminal unrooted marker matches; no root path is not evidence of overwrite or native/provider erasure. Git comparison shows WalletMasterSeedProvider, DevToolsViewModel and CredentialManagementViewModel source files unchanged, but app/build.gradle.kts and Bip39MasterSeedGenerator changed, and VaultViewModel changed. Updated five relevant heap fields to cite the bounded historical observations without treating unchanged individual files as proof that the old device build or complete runtime path is equivalent to this candidate.

## Response-field reconciliation

After the unlinked-test review, seven runtime-evidence cells still described the relevant candidate host test as unverified or used ambiguous production applicability. Corrected them for MakeCredentialOptions, measurement report, ML-DSA fixture, simulated ceremony, timing assessment, authenticator selection and assertion candidate selection. Test-only helpers and fixtures now explicitly say production runtime is inapplicable, while their actual candidate host-test evidence and its limitations are stated. This correction does not turn those rows into production acceptance.

## Bounded direct-throwable logger scan

Searched the candidate Kotlin source files referenced by the response rows for direct Kermit Logger e/w/i/d calls whose first argument is named e, exception, error, throwable, cause or failure. The sole matching production-file site was BluetoothHidDeviceWrapper.kt:404, already recorded. This is a lexical, scoped search: it does not cover other variable names, indirect logger wrappers, interpolated messages, non-Kotlin files, unlisted files or runtime sinks, and is not a finding of universal log safety.

## Clipboard error and binding assertions

Candidate AndroidClipboardManagerServiceTest checks sanitized synthetic publication and clear failures and preservation of a previous pending deadline when ownership-token acquisition fails. It uses mocked Android calls and virtual time; located reports bind to older candidate 3b rather than 00dfb94. Candidate VaultPasskeyWiringTest includes ClipboardModule in isolated graphs in both module orders but asserts only that the Koin object is non-null and never resolves the clipboard service. A located instrumentation report binds to older e703. Updated the clipboard error and two DI rows; none of these checks establishes current-candidate physical clipboard behavior or actual binding resolution.

## Parameterized report-name ambiguity

Re-read all 56 crosswalk-linked T161 XML reports. They contain 651 testcase elements, but only 646 unique (report path, class name, displayed testcase name) tuples: five display-name collisions occur across BluetoothHidCallbackCoordinatorTest, BluetoothHidDeviceWrapperIncomingReportTest and AuthenticationIntegrationTest. For example, the callback suite reports 43 case elements but the crosswalk records 42 distinct display names. Thirty-six usage-to-display-name links in the crosswalk did not have their literal displayed text in any of the 56 candidate test sources; they include JUnit parameter displays such as numbered argument values. XML label presence and aggregate passing counts therefore cannot uniquely attribute each parameterized case to a specific source method. The reported suite outcomes are not invalidated, and named non-parameterized assertions remain individually inspectable. Flagged the six affected response rows. A fourth T161 report with duplicate names, AuditTimestampMappingTest, is not among the 56 linked reports.

## Benchmark target identity

Compared candidate CredentialListScrollBenchmark.kt with candidate app/build.gradle.kts. The benchmark hard-codes com.chimali.app, while defaultConfig uses com.chimali and no listed build-type suffix produces com.chimali.app. A candidate Git text search for macrobenchmark and the benchmark class found the source file itself but no explicit registration in the searched app, feature/fido2, settings and version-catalog files; this is not proof against indirect Gradle configuration. Updated the response and preliminary finding. No benchmark was executed, so observed launch or workload behavior remains unverified.

## Crypto output transfer exceptional path

Candidate Fido2CryptoService.sign assigns its signature to a local result, nulls the finally-owned reference, then constructs Outcome.Success. generateCredentialPublicKey constructs a public-key model, nulls its finally-owned array reference, then constructs Outcome.Success. Outcome.Success is a data class, so a subsequent allocation failure leaves those output arrays outside the local finally cleanup. This is a source-derived exceptional condition, not a demonstrated live leak; signatures and public keys are not private-key material and their classification and impact require assessment. The linked Fido2CryptoServiceTest checks signature verification and selected session-fence cleanup but does not inject success-wrapper allocation failure. Updated the response and preliminary finding.

## Backup declarations

Inspected the exact candidate main manifest and both referenced XML resources. The manifest sets allowBackup=false; the backup and data-extraction resources exclude their listed root, file, database, shared-preference, external and device-protected domains, including both cloud and device transfer in the latter. Updated the manifest and two preferences rows to credit those static controls while retaining the lack of candidate-bound merged-release and OS/OEM verification. No candidate-bound test or capture proving effective backup policy was located in the T161 bundle.

## Android Bluetooth receiver scope

Candidate BluetoothHidDeviceWrapper dynamically registers an exported receiver on API 33+ for adapter-state, bond-state and ACL-connected actions; NordicBleAdvertiserController does so for adapter-state. [Android broadcast guidance](https://developer.android.com/develop/background-work/background-tasks/broadcasts) explains that some Bluetooth broadcasts originate from privileged framework apps and require an exported receiver, while unprotected broadcasts sent to exported receivers can be spoofed. The [current AOSP framework manifest](https://android.googlesource.com/platform/frameworks/base/+/refs/heads/main/core/res/AndroidManifest.xml) lists all three candidate actions as protected broadcasts. This is current AOSP source, not proof of behavior on every supported API or OEM device. No app-originated forged broadcast or exploitable receiver path was demonstrated. Updated the two associated source rows without treating RECEIVER_EXPORTED alone as a confirmed vulnerability.

## Independent synthetic fixture regeneration

Compared the candidate generator, requirements and two fixture files with HEAD; no working-tree changes were present in those four files. Created a separate temporary Python environment and installed the generator's pinned cryptography 50.0.2, mnemonic 0.21 and dilithium-py 1.5.1 dependencies. On Python 3.14.10 with Python ssl reporting OpenSSL 3.5.9, the unmodified read-only --check exits 1 because the local-profile JSON differs. The frozen file records Python 3.14.7 and OpenSSL 3.5.7, and candidate generator references those runtime values only in the provenance object. Re-ran the same generator in-process with only platform.python_version() and ssl.OPENSSL_VERSION set to the frozen provenance strings; its independent reference checks and full structured comparisons for both frozen fixtures then passed. Thus every compared fixture field, including synthetic derived outputs, was reproduced under the current dependencies after that explicit metadata normalization. This does not verify the historical execution environment, demonstrate current production derivation behavior, or prove provider/heap cleanup.

Verified input SHA-256: generator `2d830fc3d031202f5949e9d5e48f295a297171f2b02cc55a69bf7f6536874236`; requirements `ab765a9513d0efb915afb60eb91bfe45e0023bc9620f7433ac18bf6dee0a9ac7`; local fixture `d06822dec1d141c9b885ecb6ada9b9d454825cade408e8a4d326074ac92b713a`; ML-DSA fixture `0c9b0a202ac28f0253abacbeedcabcabd54fc264d907e0f3d89ccef8354ae044`. The temporary environment is at `%TEMP%\chimali-t168-fixture-review-00dfb94`; no generator output file was written. Updated both affected response rows.

## Focused hmac-secret response signature probe

Ran a review-only test in a detached worktree at candidate commit 00dfb94b8cbf41214b93302b99f5924e2cc34a38. The only worktree modification was a test method added to Ctap2GetAssertionHandlerTest; no product source was changed. The command `gradlew.bat :feature:fido2:testAndroidHostTest --tests '*Ctap2GetAssertionHandlerTest*' --no-daemon --no-configuration-cache --console=plain` succeeded. XML reports 21 tests, 0 failures, 0 errors, 0 skipped. The probe generated an ECDSA P-256 key pair and signed the original synthetic 37-byte authenticator data plus zero client-data hash; it exercised the candidate handler with mocked assertion/CBOR collaborators. Verification succeeded on original bytes and failed on the modified authenticator data returned by the handler, which had ED set and extension bytes appended. This demonstrates a signature/data mismatch in the handler path under these mocked conditions, not remote-client reachability or full protocol interoperability. The patch, XML, and method/results are retained as `t168-hmac-response-signature-probe.patch`, `t168-hmac-response-signature-probe-result.xml` and `t168-hmac-response-signature-probe.md`. It is an observation probe, not a test that candidate behavior is correct.
