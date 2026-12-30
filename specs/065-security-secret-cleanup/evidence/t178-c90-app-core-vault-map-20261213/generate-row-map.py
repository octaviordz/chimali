#!/usr/bin/env python3
"""Generate the c90-bound T178 app/core/vault evidence map.

Reads the T177 c90 owner decision worklist plus the owner reconciliation row
for U-PREF-DATASTORE-001 and merges it with the hand-mapped assertion/evidence
fields below. Dispositions are preserved verbatim; this artifact maps evidence
only and does not accept or reject any row.
"""

import csv
import pathlib

EVIDENCE = pathlib.Path(__file__).resolve().parent
T169 = EVIDENCE.parent / "t169-c90dcff6-20261212"
WORKLIST = T169 / "t169-c90-owner-decision-worklist.csv"
RECONCILIATION = T169 / "t168-owner-reconciliation-c90dcff6.csv"
OUT_CSV = EVIDENCE / "t178-c90-app-core-vault-row-map.csv"

C90_PACKET = "c90-packet/"
VAULT_HOST = (
    C90_PACKET
    + "successful-run/reports/tests/feature/vault/build/test-results/testDebugUnitTest/"
)
APP_ROUTING = (
    C90_PACKET
    + "successful-run/reports/tests/app/build/test-results/testShrunkDebugUnitTest/"
    "TEST-com.chimali.navigation.AppRoutingTest.xml"
)
APP_POLICY = (
    C90_PACKET
    + "successful-run/reports/tests/app/build/test-results/testShrunkDebugUnitTest/"
    "TEST-com.chimali.security.AndroidManifestPermissionPolicyTest.xml"
)
APP_CONNECTED = (
    C90_PACKET
    + "successful-run/reports/tests/app/build/outputs/androidTest-results/"
    "connected/shrunkDebug/TEST-sec065_candidate3b_aosp35(AVD) - 15.xml"
)
PREFS_HOST = (
    C90_PACKET
    + "successful-run/reports/tests/core/common/build/test-results/"
    "testAndroidHostTest/TEST-com.chimali.core.common.datastore."
    "UserPreferencesDataStoreTest.xml"
)
CLIP_HOST = (
    C90_PACKET
    + "successful-run/reports/tests/core/common/build/test-results/"
    "testAndroidHostTest/TEST-com.chimali.core.clipboard."
    "AndroidClipboardManagerServiceTest.xml"
)
CORE_CONNECTED = (
    C90_PACKET
    + "successful-run/reports/tests/core/common/build/outputs/"
    "androidTest-results/connected/androidMain/"
    "TEST-sec065_candidate3b_aosp35(AVD) - 15.xml"
)
HDK_HOST = (
    C90_PACKET
    + "successful-run/reports/tests/core/security/build/test-results/"
    "testAndroidHostTest/TEST-com.chimali.core.security.api."
    "HdkTypesOwnershipTest.xml"
)
T170_VAULT = "supplements/t170-vault-copy-c90dcff6-20261212/"
T172_HEAP = "supplements/t172-vault-ownership-candidate-c90dcff6-20261212/"
T170_PROCESS = "../t170-process-c90dcff6-20261213/"
T170_PROCESS_OBS = T170_PROCESS + "process-evidence/"
T176_REVIEW = "supplements/t168-independent-review-response-t176-c90-20261213/"
AUDIT_8183 = "supplements/t168-clipboard-audit-review-8183b9d-20261211/"
CLIP_REVIEW_8183 = "supplements/t168-c90-t170-t172-review-20261213/"
T174 = "prior-8183/t174-diagnostic-tests-8183b9d-20261212/"
CLIP_RUNTIME_DOC = C90_PACKET + "runtime-docs/t168-clipboard-runtime.md"
VAULT_OWNERSHIP_DOC = C90_PACKET + "runtime-docs/t168-vault-ownership.md"
DIAG_BOUNDARIES_DOC = C90_PACKET + "runtime-docs/t168-diagnostic-boundaries.md"
WORKLIST_REL = "../t169-c90dcff6-20261212/t169-c90-owner-decision-worklist.csv"

# usage_id -> (c90 assertions/terminal events, c90 evidence, prior/supplemental
# evidence, applicability limits and gaps)
MAP = {
    # ---------------- app/ historical rows ----------------
    "U-APP-DIAG-DIRECT-SINK-DEBUG-001": (
        "No c90 testcase; diagnosticDebug source set is outside the canonical shrunkDebug workload. Prior T174 diagnosticDebug run asserted synthetic values are omitted from direct logcat/file sinks.",
        "",
        T174 + "manifest.json (diagnosticDebug device XMLs for Mi A2/Nokia/API35 ATD under diagnosticDebug/)",
        "Source unchanged between baseline and c90 (identical sha256), so prior 8183 evidence carries content-wise; no c90-bound diagnosticDebug execution exists. Gap: rerun diagnostic variant on c90 if T168 requires build-bound proof for every variant.",
    ),
    "U-APP-DIAG-DIRECT-SINK-TEST-001": (
        "No c90 testcase; diagnosticRelease source set outside canonical workload. Prior T174 diagnosticRelease run asserted redaction under R8/minification.",
        "",
        T174 + "manifest.json (diagnosticRelease device XMLs for Mi A2/Nokia/API35 ATD under diagnosticRelease/)",
        "Source unchanged; prior release-variant evidence carries. Gap: no c90 diagnosticRelease run; minified diagnostic behavior not re-proven on c90.",
    ),
    "U-APP-DIAG-PROGUARD-PROBE-001": (
        "No dedicated c90 testcase. Static keep/assumenosideeffects probe rules; nearest c90 coverage is AndroidManifestPermissionPolicyTest (3/3) and the T174 host suite.",
        APP_POLICY,
        T174 + "host/TEST-com.chimali.security.AndroidManifestPermissionPolicyTest.xml; " + T174 + "manifest.json",
        "Static configuration row; no runtime assertion owns terminal events. Source unchanged. Limit: probe rules only matter when diagnostic variants build; c90 canonical build did not exercise them.",
    ),
    "U-APP-DIAGNOSTIC-RELEASE-VARIANT-001": (
        "No dedicated c90 testcase. Variant wiring in app/build.gradle.kts; T174 manifest records diagnosticDebug/diagnosticRelease/overlay run totals on three devices.",
        "",
        T174 + "manifest.json",
        "Build-configuration row; unchanged source. Limit: c90 canonical run covers shrunkDebug only; diagnostic variant totals are prior-candidate evidence.",
    ),
    "U-APP-DIAGNOSTIC-VAULT-R8-001": (
        "No dedicated c90 testcase. diagnostic-vault ProGuard rules are static; nearest coverage is the vault host suite (23 TEST-*.xml, 0 failures) which does not exercise R8 output.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml",
        T174 + "manifest.json; " + T174 + "diagnosticRelease/TEST-sec065_candidate3b_aosp35(AVD) - 15.xml",
        "Static rule row; unchanged source. Limit: no c90 R8/minified vault diagnostic artifact was produced or tested.",
    ),
    "U-APP-FIDO-LOG-ORDER-001": (
        "Partial c90 coverage: connected ConfiguredFidoDiagnosticPrivacyTest (2/2) asserts configured writers redact synthetic values and omit throwable details; MainActivityPermissionDiagnosticInstrumentedTest (1/1) asserts denied-permission warning omits synthetic key from logcat. Neither asserts the ChimaliApplication FIDO log-ordering claim directly.",
        APP_CONNECTED,
        "c90-packet/runtime-docs/t168-diagnostic-boundaries.md; T174 host suite",
        "Source unchanged. Limit: initialization-order/log-order assertion remains prior-review evidence only; c90 proves redaction outcomes, not ordering.",
    ),
    "U-APP-NAV-PREFERENCES-001": (
        "c90 AppRoutingTest 6/6: 'from maps onboarding and selection flags', 'normalizedLastVisitedMainScreen falls back to passkey when both features are enabled', 'from projects routing fields without retaining recovery payload', 'route persistence copies source and propagates update failure and cancellation'. Changed source; pending reassessment.",
        APP_ROUTING,
        "prior-8183/t168-diagnostic-boundaries.csv; " + T174 + "host/TEST-com.chimali.navigation.AppRoutingTest.xml",
        "Changed in c90; canonical host report binds the new routing/persistence behavior. Limit: preferences-specific edge (corrupt snapshot defaults) covered only by 'defaults only on corruption' case; device-level nav preferences flow not separately run.",
    ),
    "U-APP-PROCESS-RESTART-TEST-001": (
        "c90 connected ProductionAppProcessRestartTest 2/2: 'registerSyntheticCredentialInProductionAppProcess', 'recoverAndSignInFreshProductionAppProcess'. T176 build-bound interruption evidence: 'am kill' observed +7,251 ms and 'am force-stop' +1,774 ms past the 30 s deadline, marker-match EXTRA_IS_SENSITIVE=true, no app cleanup receipt. Independent T176 review: Accepted with limitations (retained marker past 30 s; no app cleanup observed).",
        APP_CONNECTED + "; " + T170_PROCESS_OBS + "clipboard-observation-t176kill20261212.json; " + T170_PROCESS_OBS + "clipboard-observation-t176force20261212.json; " + T176_REVIEW + "review-response-completed.csv",
        T170_PROCESS + "README.md; " + T170_PROCESS + "run-ordinary-kill.json; " + T170_PROCESS + "run-force-stop.json",
        "Pending source reassessment preserved. Limit: process death does not run app cleanup by design; marker retention past deadline is expected OS behavior, reviewer accepted with limitations. No additional c90 device matrix beyond API 35 ATD + Mi A2 T176 runs.",
    ),
    "U-APP-PROGUARD-DIAG-WRITER-055-001": (
        "No dedicated c90 testcase. Static proguard-rules.pro keep rules for diagnostic writers; nearest c90 coverage AndroidManifestPermissionPolicyTest 3/3 and T174 host suite.",
        APP_POLICY,
        T174 + "host/TEST-com.chimali.security.AndroidManifestPermissionPolicyTest.xml; " + T174 + "manifest.json",
        "Static rule row; unchanged source. Limit: rules affect only builds that consume them; canonical shrunkDebug R8 mapping not diffed against rules.",
    ),
    "U-APP-PROGUARD-STARTUP-LOG-047-001": (
        "No dedicated c90 testcase. Static proguard-rules.pro startup/logging keep rules; nearest coverage AndroidManifestPermissionPolicyTest 3/3.",
        APP_POLICY,
        T174 + "host/TEST-com.chimali.security.AndroidManifestPermissionPolicyTest.xml; " + T174 + "manifest.json",
        "Static rule row; unchanged source. Limit: no runtime assertion; relies on prior review of rule intent.",
    ),
    "U-APP-ROUTING-PROJECTION-001": (
        "c90 AppRoutingTest 6/6 including 'routing flow projects borrowed snapshots and defaults only on corruption', 'from projects routing fields without retaining recovery payload', 'route persistence copies source and propagates update failure and cancellation'. Changed source; pending reassessment.",
        APP_ROUTING,
        "prior-8183/t168-diagnostic-boundaries.csv",
        "Changed in c90; canonical host report binds projection/copy semantics including corruption defaults and cancellation propagation. Limit: host-only JVM test; no device rendering of routed screens in canonical run beyond AppShellWithOverlayTest.",
    ),
    "U-APP-SHELL-OVERLAY-001": (
        "c90 connected AppShellWithOverlayTest 2/2: 'systemBackClosesSettingsAndRestoresPendingCeremonyPrompt', 'ceremonyRequestDismissesSettingsWithoutDisposingMainShell'.",
        APP_CONNECTED,
        "prior-8183/t168-diagnostic-boundaries.csv",
        "Unchanged source. Limit: overlay/shell focus behavior proven on API 35 ATD only; Mi A2/Nokia not rerun for this row in c90 packet.",
    ),
    "U-CLIP-OBSERVER-MANIFEST-001": (
        "c90 connected ClipboardObserverIsolationTest 1/1 'observerUsesSeparateProcessAndMetadataOnlyControls' plus host AndroidClipboardManagerServiceTest 35/35 (ownership token, stale due callback, custodian handoff, cleanup outcomes). Manifest declares observer in :clipboardObserver process.",
        APP_CONNECTED + "; " + CLIP_HOST,
        CLIP_RUNTIME_DOC + "; " + AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json",
        "Unchanged source. Limit: manifest row proven indirectly via isolation test and audit observations; no dedicated manifest-merge test on c90.",
    ),
    "U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001": (
        "No c90 testcase; clipboardAuditMinified variant outside canonical workload. Prior T168 clipboard audit review ran the isolated copy activity on API 29 and API 35.",
        "",
        AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json; " + AUDIT_8183 + "reviewer-instructions.md",
        "Unchanged source. Gap: no c90-bound clipboardAuditMinified execution; minified audit package behavior rests on 8183 evidence plus identical source hash.",
    ),
    "U-CLIP-TARGET-MINIFIED-MANIFEST-001": (
        "No c90 testcase; clipboardAuditMinified manifest outside canonical workload. Prior audit review verified DUMP permission and :clipboardAuditCopy process isolation on API 29/35.",
        "",
        AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json",
        "Unchanged source. Limit: manifest merger not re-run on c90; relies on unchanged hash + prior device observations.",
    ),
    "U-DIAG-AUDIT-APP-001": (
        "No c90 testcase; clipboardAudit Application outside canonical workload. Prior audit review verified the minimal Koin graph and adapter lifecycle on API 29/35.",
        "",
        AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json",
        "Unchanged source. Limit: no c90 audit-package process run; Application class behavior proven only on 8183 candidate.",
    ),
    "U-DIAG-AUDIT-APP-MINIFIED-001": (
        "No c90 testcase; clipboardAuditMinified Application outside canonical workload. Prior audit review covered the minified variant's short-lived clipboard-only graph.",
        "",
        AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json",
        "Unchanged source. Limit: R8-minified audit Application not re-verified on c90.",
    ),
    # ---------------- app/ c90-affected rows (prior accepted -> pending) ----------------
    "U-APP-ROUTING-PROJECTION-001-c90": None,  # placeholder removed below
    # ---------------- core/ historical rows ----------------
    "U-CORE-BUILDVARIANT-IOS-001": (
        "No c90 iOS execution; iosMain BuildVariant returns the platform debug-binary flag. Nearest c90 coverage is the Android host/device matrix only.",
        "",
        "external:t168-independent-review-response-419e47e5-20261211/review-response-completed.csv",
        "Unchanged source. Hard limit: no iOS toolchain run exists in any candidate packet; row can only carry prior acceptance with explicit iOS-unverified limitation.",
    ),
    "U-CORE-PASSKEY-REPOSITORY-API-001": (
        "Source still removed in c90 (no candidate sha256). Canonical fido2 host suite 90/90 and shrunkDebug app 27 tests/5 skips/0 failures build and pass without the legacy common-domain Passkey contract.",
        "c90-packet/successful-run/summary.md; c90-packet/assessment/decision.md",
        "t169-c90-owner-decision-worklist.csv row source_status=still removed; prior review response 419e47e5",
        "Pending source reassessment preserved. Limit: removal proven by absence + green build/tests; no dedicated 'no references' grep artifact bound to c90 commit in this packet.",
    ),
    "U-CORE-PASSKEY-SERVICE-API-001": (
        "Source still removed in c90. Same build/test binding as repository row: fido2 90/90, shrunkDebug 0 failures without Fido2Service common-domain contract.",
        "c90-packet/successful-run/summary.md; c90-packet/assessment/decision.md",
        "t169-c90-owner-decision-worklist.csv row source_status=still removed; prior review response 419e47e5",
        "Pending source reassessment preserved. Same absence-proof limitation as repository row.",
    ),
    "U-CORE-PASSKEY-USECASE-API-001": (
        "Source still removed in c90. Same build/test binding; no legacy PasskeyUseCases references remain in candidate source set.",
        "c90-packet/successful-run/summary.md; c90-packet/assessment/decision.md",
        "t169-c90-owner-decision-worklist.csv row source_status=still removed; prior review response 419e47e5",
        "Pending source reassessment preserved. Same absence-proof limitation.",
    ),
    "U-KEY-DATASTORE-WRAPPER-DEVICE-TEST-001": (
        "c90 connected androidMain EncryptionWrapperTest 1/1 'testEncryptionAndDecryption'. Changed test source; pending reassessment.",
        CORE_CONNECTED,
        "prior-8183/t168-diagnostic-boundaries.csv",
        "Changed in c90; device test binds wrapper encrypt/decrypt round-trip on API 35 ATD. Limit: single testcase; keystore-backed failure paths not exercised in c90 run.",
    ),
    "U-PREF-DI-ANDROID-001": (
        "Partial c90 coverage: host UserPreferencesDataStoreTest 2/2 ('testDataStoreCreateAndUpdate', 'failedOrCancelledRouteUpdatePreservesCommittedBorrowedPayload') exercises the DataStore the androidMain module provides; no dedicated Koin graph test on device.",
        PREFS_HOST,
        "prior review response 419e47e5; U-PREF-DATASTORE-001 reconciliation row",
        "Unchanged source. Limit: DI wiring proven by host test + prior review; androidDeviceTest does not instantiate the Koin module directly.",
    ),
    "U-PREF-DI-EXPECT-001": (
        "Partial c90 coverage: commonTest UserPreferencesDataStoreTest 2/2 runs on Android host; expect/actual DI contract unchanged across platforms.",
        PREFS_HOST,
        "prior review response 419e47e5",
        "Unchanged source. Limit: iOS actual DI module unexercised; common expect contract covered only via Android host compilation.",
    ),
    "U-PREF-DI-IOS-001": (
        "No c90 iOS execution; iosMain DataStoreModule selects the iOS path. Nearest c90 coverage is common host test only.",
        "",
        "prior review response 419e47e5",
        "Unchanged source. Hard limit: iOS path selection never executed in any candidate packet.",
    ),
    "U-SEC-HDK-MANAGER-API-001": (
        "c90 host HdkTypesOwnershipTest 2/2 ('key pair erases caller-owned private scalar and keeps public point', 'child erases caller-owned factor and keeps public point') covers HDK type ownership; manager API surface itself has no dedicated c90 testcase.",
        HDK_HOST,
        "prior review response 419e47e5; c90-packet/runtime-docs/t168-core-ownership.md",
        "Unchanged source. Limit: API-level manager behavior (lifecycle, error mapping) rests on prior review + type-ownership tests.",
    ),
    "U-SEC-HDK-SYNTHETIC-FIXTURE-001": (
        "Fixture consumed by c90 host HdkTypesOwnershipTest 2/2 and the fido2 90/90 host suite; no standalone fixture testcase.",
        HDK_HOST,
        "prior review response 419e47e5",
        "Unchanged source (resource). Limit: fixture realism reviewed statically; no negative-path fixture variants added in c90.",
    ),
    "U-SEC-HDK-TYPES-API-001": (
        "c90 host HdkTypesOwnershipTest 2/2 directly asserts caller-owned scalar/factor erasure and public-point retention for HDK types.",
        HDK_HOST,
        "prior review response 419e47e5; c90-packet/runtime-docs/t168-core-ownership.md",
        "Unchanged source. Strongest c90 binding in the core set; limit: JVM host test, not on-device HDK hardware path.",
    ),
    "U-SEC065-CORE-035-DOMAIN-EVENT": (
        "Partial c90 coverage: vault host suites (VaultSubmissionOwnershipTest 6/6, VaultViewModelTest 20/20) exercise event-sourced vault flows; DomainEvent.kt itself has no dedicated testcase.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultSubmissionOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml",
        "prior review response 419e47e5",
        "Unchanged source. Limit: commonMain event type covered only transitively; serialization/back-compat not asserted in c90.",
    ),
    "U-SEC065-CORE-036-FAKE": (
        "Partial c90 coverage: FakeCredentialRepository underpins commonTest/unit suites that ran green in c90 (fido2 90/90, vault 23 suites); no dedicated fake-behavior testcase.",
        "c90-packet/successful-run/summary.md",
        "prior review response 419e47e5",
        "Unchanged source. Limit: test-double fidelity reviewed statically; fake used by tests that all passed on c90.",
    ),
    "U-VAULT-COMMAND-OWNER-001": (
        "Partial c90 coverage: VaultSubmissionOwnershipTest 6/6 ('failureConsumesEachAttemptAndRetryKeepsIdentityAndEveryDraftField', 'neverStartedJobAndRejectedDuplicateAreErasedWithoutErasingDraft', 'lateSaveCompletionCannotPublishSuccessIntoAnotherSession') exercises command ownership/terminal events through the vault command path.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultSubmissionOwnershipTest.xml",
        "prior review response 419e47e5; " + VAULT_OWNERSHIP_DOC,
        "Unchanged source. Limit: command owner proven via submission flows; direct VaultCommand unit assertions not separately enumerated.",
    ),
    # ---------------- vault/ historical rows ----------------
    "U-SEC065-VAULT-010-LABEL-DRAFT": (
        "c90 vault host: VaultViewModelTest 'password save persists selected labels', 'decryptItem loads existing labels for edit'; DraftOwnershipTest 4/4 and MutableDraftFieldTest 4/4 cover draft handoff/erasure; T172 heap run: 16 HPROFs, zero strongly-rooted post-disposal/deletion/terminal matches.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.DraftOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.MutableDraftFieldTest.xml; " + T172_HEAP + "heap-results.csv",
        VAULT_OWNERSHIP_DOC + "; " + T172_HEAP + "README.md; " + T170_VAULT + "api29-mi-a2-vault-copy.xml",
        "Unchanged source. Limit: label draft UI (LabelManagerScreen) has no dedicated device testcase on c90; heap evidence is candidate-bound but vault device suite absent from canonical c90 workload.",
    ),
    "U-VAULT-CRYPTO-DI-BINDING-001": (
        "c90 connected VaultPasskeyWiringTest 5/5 ('productionGraphKeepsVaultAndPasskeyAggregatesQualified', 'productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder', 'productionGraphPersistsVaultTypesAndPasskeyIndependently') plus host VaultRepositoryImplIntegrationTest and crypto suites (PasswordCryptoTest, CreditCardCryptoTest, SecureNoteCryptoTest, VaultCryptoServiceTest).",
        APP_CONNECTED + "; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultRepositoryImplIntegrationTest.xml",
        VAULT_OWNERSHIP_DOC,
        "Unchanged source. Limit: Koin binding proven on API 35 ATD connected run; no iOS/desktop DI graph execution.",
    ),
    "U-VAULT-LABEL-SELECTION-TEXT-001": (
        "c90 vault host: VaultViewModelTest label cases + DraftOwnershipTest 'dirtyComparisonHandlesEmptyNullAndChangedContentsWithoutCopies' + MutableDraftFieldTest 'typedDraftsOwnAllMainFieldsAndRedactDiagnostics'.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.DraftOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.MutableDraftFieldTest.xml",
        VAULT_OWNERSHIP_DOC + "; " + T172_HEAP + "heap-results.csv",
        "Unchanged source. Limit: selection text composable has no screenshot/semantics testcase; coverage is via draft-field ownership tests.",
    ),
    "U-VAULT-LABEL-UI-MODEL-001": (
        "c90 vault host: VaultViewModelTest 'password save persists selected labels', 'decryptItem loads existing labels for edit'; CustomFieldPrivacyTest and VaultInputPolicyTest in same suite run green.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.model.CustomFieldPrivacyTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.VaultInputPolicyTest.xml",
        VAULT_OWNERSHIP_DOC,
        "Unchanged source. Limit: UI model mapping reviewed via ViewModel tests; no dedicated LabelUiModel testcase.",
    ),
    "U-VAULT-LEGIBLE-SECRET-RENDERER-001": (
        "c90 vault host SecretRenderingAdapterTest 2/2 ('revealedGroupingAndHighlightingPreserveCharacters', 'maskedSecretProducesOnlyBullets') + ComposeSecretRetentionTest 1/1 ('resolvedComposeTextFieldStateRetainsImmutableSnapshotAfterClear').",
        VAULT_HOST + "TEST-com.chimali.feature.vault.ui.SecretRenderingAdapterTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.ComposeSecretRetentionTest.xml",
        VAULT_OWNERSHIP_DOC,
        "Unchanged source. Strong c90 binding for masking/grouping; limit: visual legibility on device not screenshot-verified.",
    ),
    "U-VAULT-LIST-CLEAR-INTENT-001": (
        "c90 vault host VaultClipboardOwnershipTest 13/13 covering clear-request submission, unconfirmed removal presentation, custodian handoff, receipt acknowledgement; VaultViewModelTest 'automatic and manual cleanup outcomes never claim clipboard removal'.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml",
        VAULT_OWNERSHIP_DOC + "; " + T170_VAULT + "api29-mi-a2-vault-copy.xml",
        "Unchanged source. Limit: clear-intent MVI action proven at ViewModel/service level; no dedicated Mvi reducer testcase enumerated.",
    ),
    "U-VAULT-LIST-LIFECYCLE-001": (
        "c90 vault host VaultDetailOwnershipTest 12/12 ('deliveredDetailsAreErasedOnClearAndViewModelDisposal' x3 types, late-fetch/late-decode erasure) + VaultViewModelTest 'clearing ViewModel erases list item buffers', 'clearing list items for background erases buffers and removes state references'; VaultEditingPayloadCleanupTest 1/1.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultDetailOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.ui.navigation.VaultEditingPayloadCleanupTest.xml",
        VAULT_OWNERSHIP_DOC + "; " + T172_HEAP + "heap-results.csv",
        "Unchanged source. Limit: NavGraph lifecycle proven via ViewModel disposal tests; actual navigation back-stack device behavior not separately run on c90.",
    ),
    "U-VAULT-LIST-RENDERING-001": (
        "c90 vault host suites cover list state erasure (VaultViewModelTest list cases); T170 device run VaultListScreenTest#passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds 1/1 on API 29 (MetadataConfirmed -> ClearRequestSubmitted ~30 s -> observer absent) and API 35 sharing-on (SkippedReplaced -> observer replaced). VaultListScreenTest NOT in canonical c90 workload.",
        T170_VAULT + "api29-mi-a2-vault-copy.xml; " + T170_VAULT + "api35-atd-vault-copy.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml",
        VAULT_OWNERSHIP_DOC + "; " + T172_HEAP + "heap-results.csv; " + T170_VAULT + "README.md",
        "Unchanged source. Key gap recorded honestly: canonical c90 capture lacks feature:vault androidTest; device evidence is T170 supplemental on Mi A2 API 29 + API 35 ATD only.",
    ),
    "U-VAULT-LIST-RENDERING-TEST-001": (
        "Changed test source; pending reassessment. T170 c90-bound run: passwordDetailMarksAndAttemptsForegroundCleanupAfterThirtySeconds 1/1 API 29 (MetadataConfirmed -> ClearRequestSubmitted ~30 s -> observer absent) and 1/1 API 35 sharing-on (SkippedReplaced -> observer replaced). Not executed in canonical 2f69a7b6 capture.",
        T170_VAULT + "api29-mi-a2-vault-copy.xml; " + T170_VAULT + "api35-atd-vault-copy.xml; " + T170_VAULT + "api29-mi-a2-status.json; " + T170_VAULT + "api35-sharing-on-status.json",
        T172_HEAP + "heap-results.csv; " + VAULT_OWNERSHIP_DOC,
        "Pending source reassessment preserved. Limit: single testcase per device config; vault device suite absent from canonical workload; API 35 result is SkippedReplaced (sharing on) not a positive cleanup observation.",
    ),
    "U-VAULT-PASSWORD-DETAIL-COPY-001": (
        "c90 vault host VaultClipboardOwnershipTest 13/13 ('copy password reports success only after clipboard service succeeds' analogue at service level: 'neverStartedCopyIsErasedWithoutCallingClipboard', 'cancelledPlatformCopyErasesItsOperationBuffer', 'completionAndFailureEraseCopyWithoutErasingDetails') + VaultViewModelTest 'copy password reports failure when clipboard service fails' and 'copy password reports success only after clipboard service succeeds'; T170 device copy-cleanup run.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultClipboardOwnershipTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + T170_VAULT + "api29-mi-a2-vault-copy.xml",
        VAULT_OWNERSHIP_DOC + "; " + CLIP_RUNTIME_DOC,
        "Unchanged source. Limit: copy feedback strings ('Password copied. We'll try to clear the clipboard in 30 seconds.', 'Copy couldn't be confirmed...', 'Clipboard cleanup couldn't be confirmed.') asserted via ViewModel/service tests; on-device clipboard contents not dumped in c90.",
    ),
    # Related evidence row (decision_required=false): the c90-changed
    # UserPreferencesDataStoreTest.kt is mapped here against its owner row.
    "U-PREF-DATASTORE-001": (
        "Owner row unchanged in c90 (decision not required). Related changed file core/common/src/commonTest/.../UserPreferencesDataStoreTest.kt is covered by c90 host UserPreferencesDataStoreTest 2/2: 'testDataStoreCreateAndUpdate', 'failedOrCancelledRouteUpdatePreservesCommittedBorrowedPayload'.",
        PREFS_HOST + "; ../t169-c90dcff6-20261212/t169-c90-changed-source-assessment.csv",
        "t169-c90-changed-source-assessment.csv row for UserPreferencesDataStoreTest.kt (related_usage_ids=U-PREF-DATASTORE-001); prior review response 419e47e5",
        "Accepted with limitations preserved; decision_required=false so no reassessment sought. Limit: changed test file binds DataStore behavior, not the unchanged owner source directly.",
    ),
    "U-VAULT-SAVE-ERROR-TEXT-001": (
        "c90 vault host VaultViewModelTest 'failed password save retains error state for retry', 'cancellation during password save is not converted to failure'; EntrySaveError renders fixed SAFE_VAULT_ERROR_MESSAGE='Unable to complete the requested vault operation.' and 'Item not found' for missing detail — no secret interpolation.",
        VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml; " + VAULT_HOST + "TEST-com.chimali.feature.vault.internal.VaultRepositoryDiagnosticsPrivacyTest.xml",
        VAULT_OWNERSHIP_DOC + "; prior review response 419e47e5",
        "Unchanged source. Limit: EntrySaveError is a simple Text composable; no screenshot test proves rendered string on device; privacy proven by fixed-message source + diagnostics privacy test.",
    ),
}

# c90-affected app rows (prior accepted -> pending source reassessment)
MAP.update({
    "U-APP-ROUTING-PROJECTION-001": MAP["U-APP-ROUTING-PROJECTION-001"],
    "U-CLIP-OBSERVER-ACTIVITY-001": (
        "Changed source; pending reassessment. c90 connected ClipboardObserverIsolationTest 1/1 'observerUsesSeparateProcessAndMetadataOnlyControls' asserts :clipboardObserver process isolation and metadata-only key set (sensitiveFlagPresent, ownershipTokenPresent, capabilityControl*). Host AndroidClipboardManagerServiceTest 35/35 covers ownership token, stale due callback, custodian handoff, cleanup outcomes. T168 clipboard runtime doc binds observer terminal events.",
        APP_CONNECTED + "; " + CLIP_HOST + "; " + CLIP_RUNTIME_DOC,
        CLIP_REVIEW_8183 + "t170/api29-mi-a2-vault-copy.xml; " + AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json",
        "Changed in c90; pending source reassessment preserved. Limit: observer activity proven via isolation test + host service suite; no c90 on-device control-match/mismatch clipboard injection run (audit review covers 8183).",
    ),
    "U-CLIP-OBSERVER-ISOLATION-TEST-001": (
        "Changed test source; pending reassessment. c90 connected ClipboardObserverIsolationTest 1/1 is the changed file itself — asserts separate process and metadata-only controls on API 35 ATD.",
        APP_CONNECTED,
        "prior review response 419e47e5; " + CLIP_RUNTIME_DOC,
        "Changed in c90; pending source reassessment preserved. Limit: single-device (API 35 ATD) execution; Mi A2/Nokia isolation not rerun for the changed test.",
    ),
    "U-CLIP-OBSERVER-TEST-MANIFEST-001": (
        "Unchanged source; prior accepted with limitations now pending reassessment per c90 worklist. c90 connected ClipboardObserverIsolationTest 1/1 + host AndroidClipboardManagerServiceTest 35/35; androidTestClipboardAudit manifest declares ClipboardTargetCopyActivity in :clipboardAuditCopy process with DUMP permission.",
        APP_CONNECTED + "; " + CLIP_HOST,
        AUDIT_8183 + "api29/observation.json; " + AUDIT_8183 + "api35/observation.json; " + CLIP_REVIEW_8183 + "README.md",
        "Pending source reassessment preserved despite unchanged hash — flagged because sibling observer sources changed in c90. Limit: manifest merger for the audit variant not re-run on c90.",
    ),
})
MAP.pop("U-APP-ROUTING-PROJECTION-001-c90", None)

# VaultListScreenTest / VaultListRendering-TEST already historical; EncryptionWrapper already set.

FIELDNAMES = [
    "usage_id",
    "t178_group",
    "source_path",
    "candidate_commit",
    "candidate_tree",
    "candidate_source_sha256",
    "source_status",
    "prior_disposition",
    "effective_disposition",
    "decision_required",
    "owner_assertion_and_terminal_events",
    "c90_exact_assertions_and_terminal_events",
    "exact_c90_evidence_paths",
    "prior_or_supplemental_evidence",
    "applicability_limits_and_gaps",
    "t178_disposition_effect",
    "next_action",
]


def group_for(row):
    if row["decision_required"] == "false":
        return "related-evidence"
    path = row["source_path"]
    if path.startswith("app/"):
        module = "app"
    elif path.startswith("core/"):
        module = "core"
    elif path.startswith("feature/vault/"):
        module = "vault"
    else:
        module = "other"
    if row["prior_disposition"] in ("Unresolved", "Pending source reassessment"):
        return f"historical-{module}"
    return "c90-affected"


def next_action(row):
    if row["decision_required"] == "false":
        return "Carry prior row disposition and limits; changed test file mapped as related evidence only."
    if row["effective_disposition"] == "Pending source reassessment":
        return (
            "Obtain independent c90-bound source reassessment for this row; "
            "do not carry prior acceptance or self-accept from mapped evidence."
        )
    return (
        "Retain Unresolved; supply mapped c90/prior evidence to the T168 review "
        "without changing disposition in this artifact."
    )


def owner_text(row):
    owner = row.get("canonical_owner", "")
    borrowers = row.get("canonical_borrowers", "")
    text = owner or row.get("prior_scope_and_limits", "")
    if borrowers:
        text += " Borrowers: " + borrowers
    return text


def main():
    with WORKLIST.open(newline="", encoding="utf-8") as f:
        worklist = list(csv.DictReader(f))
    selected = [
        r
        for r in worklist
        if r["source_path"].startswith(("app/", "core/", "feature/vault/"))
        and r["decision_required"] == "true"
    ]
    with RECONCILIATION.open(newline="", encoding="utf-8") as f:
        related = [
            r
            for r in csv.DictReader(f)
            if r["usage_id"] == "U-PREF-DATASTORE-001"
        ]
    rows = selected + related
    missing = [r["usage_id"] for r in rows if r["usage_id"] not in MAP]
    if missing:
        raise SystemExit("missing map entries: " + ", ".join(missing))

    with OUT_CSV.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        for r in rows:
            c90_assert, c90_evidence, prior_evidence, limits = MAP[r["usage_id"]]
            writer.writerow(
                {
                    "usage_id": r["usage_id"],
                    "t178_group": group_for(r),
                    "source_path": r["source_path"],
                    "candidate_commit": r["candidate_commit"],
                    "candidate_tree": r["candidate_tree"],
                    "candidate_source_sha256": r["candidate_source_sha256"],
                    "source_status": r["source_status"],
                    "prior_disposition": r["prior_disposition"],
                    "effective_disposition": r["effective_disposition"],
                    "decision_required": r["decision_required"],
                    "owner_assertion_and_terminal_events": owner_text(r),
                    "c90_exact_assertions_and_terminal_events": c90_assert,
                    "exact_c90_evidence_paths": c90_evidence or "none bound in c90 packet",
                    "prior_or_supplemental_evidence": prior_evidence,
                    "applicability_limits_and_gaps": limits,
                    "t178_disposition_effect": "preserved:" + r["effective_disposition"],
                    "next_action": next_action(r),
                }
            )
    print(f"wrote {OUT_CSV} rows={len(rows)}")
    print("worklist source:", WORKLIST_REL)


if __name__ == "__main__":
    main()
