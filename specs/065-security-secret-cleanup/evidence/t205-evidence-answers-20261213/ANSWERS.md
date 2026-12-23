# T205 — Evidence answers for the 12 R4 rows

Candidate `c90dcff6` / tree `fac6ddcd…`. Answers reference existing sealed evidence
(`../t190-t201-followup-evidence-20261013/`, abbreviated `R4/`) plus one new host
run artifact (`VaultViewModelTest` XML, copied here). No reviewer decisions are
issued here; these are implementation-agent clarifications for the reviewer.

## T190–T193 (variant / writer / clipboard rows)

- **T190 `U-APP-DIAGNOSTIC-VAULT-R8-001`** — The evidence is *static retention
  only*: R8 identity mappings + dex descriptor presence in
  `app-diagnosticRelease.apk` (built APK SHA-256 `691c300e…d5402`). **No executed
  dispatch** of the vault seam exists — no instrumentation invoked
  `VaultRepositoryImpl` on the minified variant. Production (non-diagnostic)
  release R8 coverage remains unproven; `proguard-rules-diagnostic-vault.pro`
  itself labels the seam test-only.
- **T191 `U-APP-PROGUARD-DIAG-WRITER-055-001`** — *Executed dispatch exists for
  the writer path only*: `ConfiguredFidoDiagnosticPrivacyTest
  #configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures`
  ran OK(1) via `am instrument` on target `com.chimali.clipboardaudit.minified`
  + test `com.chimali.clipboardaudit.minified.test` (non-debuggable,
  `flags=[HAS_CODE ALLOW_CLEAR_USER_DATA]` — transcript
  `R4/clipboard-runs/` and triage `variant-runs/instrument-clipboardAuditMinified.txt`
  SHA-256 `b37e4fff…a670`). Keep-rule → mapping → dex chain is in `R4/r8-variant/`.
  Other keep rules in `proguard-rules.pro` were not individually exercised.
- **T192 `U-CLIP-OBSERVER-TEST-MANIFEST-001`** — Isolation check ran on the
  **debuggable** pair `com.chimali.clipboardaudit` / `.test` (emulator-5554):
  merged manifest + `dumpsys` 0 providers + `ClipboardObserverIsolationTest`
  OK(1). Does not cover the minified test APK (see T193).
- **T193 `U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001`** — The scheduled-attempt
  on `com.chimali.clipboardaudit.minified` is **structurally Unverified**:
  `run-clipboard-observation.ps1` requires `run-as` file handoff
  (`ControlledPackageAccessUnavailable`), impossible on non-debuggable packages.
  Post-fix evidence proves provider removal only; **provider removal does not
  establish that the minified scheduled attempt ran** — it did not. The
  `run-as` limitation is retained as the definitive blocker.

## T194–T196 (host / render / schema rows)

- **T194 `U-CORE-CREDENTIAL-ID-HEX-001`** — Reconciliation: the canonical
  `CredentialId` representation is **Base64URL** (`encoded`,
  `core/domain/.../CredentialId.kt` L28–43), not hex. The test asserts
  `toString()` → `CredentialId([redacted])`, descriptor `toString()` omits both
  `encoded` and a `%02x` hex rendering of the raw bytes, and
  `fromEncoded` errors do not echo input. Hex appears in the codebase only as
  escaping internals (`SensitiveJsonFields`, `CredentialMetadataProtectionService`),
  not as a credential-ID rendering path. Covered: Base64URL `encoded`, raw-byte
  hex, `toString`, validation errors — host JVM only.
- **T195 `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`** — The test
  mounts the **real `CredentialListScreen` composable and real
  `CredentialManagementViewModel`**, but the data route is synthetic: use cases
  are `mockk()` mocks returning a generated 120-item `PasskeyCredential`
  dataset. Gestures = `performTouchInput` scrolls (6) with bidirectional
  traversal; frames counted via `Choreographer` on the main thread (288 frames).
  The real repository/network route did **not** run; this is a render-boundary
  workload, not an end-to-end credential-list measurement.
- **T196 `U-PAIRED-DEVICE-SCHEMA-001`** — Evidence scope: fresh in-memory SQLite
  (`JdbcSqliteDriver.IN_MEMORY`) with `Fido2Database.Schema.create` — the
  **current** schema. `deleteDevice` verified via raw `pairedDeviceQueries`
  (select_all/select_by_address) **and** the repository `Flow` — real queries,
  retained-field check (mac_address/name/deviceClass/alias/lastUsedAt/createdAt
  columns round-trip through `saveDevice`).
- **Migration coverage — CORRECTED:** an earlier draft of this answer flagged a
  migration gap; that was wrong. Committed
  `Fido2DatabaseCredentialMigrationTest` (2/2 green at c90, XML preserved in
  this dir) already exercises the real `Schema.migrate` path:
  `migration clears historical optional consent context` runs the 3→4
  identifying-field cleanup (`device_id`/`ip_address`/`user_agent` → NULL,
  other fields preserved) and `migration preserves credentials and allows
  multiple credentials for an account` runs 1→latest preserving all credential
  fields plus post-migration insert. The paired_device table itself is not
  touched by migrations 2/3/4 (added in base schema) — noted as residual scope.

## T197 (vault save-error renderer)

- Error flow traced: `VaultViewModel` maps **every** `Outcome.Error` to the
  constant `SAFE_VAULT_ERROR_MESSAGE = "Unable to complete the requested vault
  operation."` (`VaultViewModel.kt:33`; error branches at L91, L119, L235, L263,
  L279, L326, L381, L412, L424). The only other `errorMessage` value is the
  literal `"Item not found"` (L331). **No raw exception/`Throwable.message`
  reaches `EntrySaveError`** — sanitization occurs at the ViewModel boundary,
  not in the renderer. `EntrySaveError` (`EntrySaveError.kt`) is a plain
  `Text(message)` — it does not sanitize; it trusts its input.
- Failure-path assertion exists and passes: `VaultViewModelTest
  "failed password save retains error state for retry"` asserts
  `errorMessage == "Unable to complete the requested vault operation."`
  (VaultViewModelTest.kt L501–518). New host run: **20/20 pass** —
  `TEST-com.chimali.feature.vault.internal.VaultViewModelTest.xml` in this dir.
- The render test therefore establishes **display behavior only** (literal
  marker rendering incl. markup characters); the sanitization claim rests on
  the ViewModel constant-mapping + the 20/20 failure-path suite, cited above.
- Devices kept distinct: **OK(1) on emulator-5554 API 35 and Mi A2 API 29**;
  **moto API 33 blocked** by lockscreen (`mDreamingLockscreen=true`) — two
  instrument transcripts preserved as failures, not counted as passes.

## T198–T201 (fido2 device/host rows)

- **T198 `U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001`** — The host is **synthetic**:
  `BluetoothDevice.getRemoteDevice("02:00:00:00:00:01")` with
  `HidConnectionState.Connected` forced via reflection on `_connectionState`.
  No physical pairing, no real GATT link. What ran: real `BluetoothHidTransportImpl`
  dispatch → real `Ctap2GetAssertionHandler` → deferred UI completion →
  `publishSuccessEvent()` → `Fido2Event.InteractionSuccessful` with the host
  address asserted. Physical-peer interop remains an external gate.
- **T199 `U-FIDO-LOOKUP-TRACE-SINK-001`** — The device test drives
  `PerformanceTrace.section("Fido2.Registration.SettingsLookup")` inside a real
  `Fido2OperationTraceContext` and asserts correlation completion; the privacy
  check was an **external logcat pattern scan** of the ~20 captured sink lines
  (0 secret-pattern violations) — lines were not field-decoded; sampled-line
  coverage = whatever logcat retained during the run window, not an exhaustive
  sink-field enumeration.
- **T200 `U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001`** — Covers
  `dispose()` only: asserts `storedPublicKeyEncoding`, RP `credentialId`
  (private field read via `getCredentialId()`), `generatedKeyBytes` zeroed and
  `keyPair.private.destroy()` invoked (runCatching). **Interruption path not
  exercised** — no cancel/failure-during-assessment variant; key destruction
  is asserted via reflection on the fixture's keyPair, not via a crypto-level
  usability probe.
- **T201 `U-FIDO-UV-TYPES-OWNER-001`** — 7 host tests cover the
  `UserVerificationAvailability`/`BiometricEnrollmentStatus`/`PinConfiguration`/
  `BiometricType` model types: method precedence (biometric>PIN>device-lock),
  enrollment strength/type selection, PIN length+complexity validation,
  case-insensitive biometric parsing, enum contract surface. **Runtime paths
  NOT covered:** actual `BiometricPrompt`/`KeyguardManager` calls, the
  `UserVerificationService` cache/expiry paths (see T187 UV-cache finding),
  device-lock fallback at OS level — these remain device/precondition rows.
