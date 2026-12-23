# T181 reassessment request R4 — 12 rows resolved via T190–T201 follow-up evidence

**Candidate:** commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree
`fac6ddcd75d9f2b6b84023a50e7e010af0a956e2` (all work uncommitted on that candidate;
new test sources are listed per row and hashed in `SHA256SUMS.txt`).

**Scope:** exactly the 12 `usage_id`s below — the rows the R2/R3 review returned as
**Unresolved** (`reviewer_disposition=Unresolved` in
`../t186-reviewer-response-c90dcff6-20261213/R2.csv` / `R3.csv`). Each row now has
row-specific evidence produced after the review. Dispositions in
`t181-tracking-r2.csv` are unchanged; this packet requests fresh decisions.

**Evidence root:** this directory (`t190-t201-followup-evidence-20261013/`),
manifest `reassessment4-SHA256SUMS.txt` (54 entries at seal time — see file).
Row-level mapping: `r4-row-crosswalk.csv`.

## Environment

- Host tests: `:feature:fido2:testAndroidHostTest` (JVM, Robolectric-free unit
  target), results XML under `host-runs/`.
- Device tests: `am instrument` on three attached devices —
  `emulator-5554` (API 35 AVD `sec065_candidate3b_aosp35`, userdebug),
  `2ac6876` Mi A2 (API 29), `ZY22G3FJSX` moto g stylus (API 33) — raw transcripts
  and result XMLs preserved per run.
- Variant artifacts: c90 builds from
  `../t181-unresolved-review-triage-20261213/variant-runs/` (hashes in
  `apk-sha256.txt`); post-fix minified test APK hash recorded in
  `clipboard-runs/README.md`.

## R2-origin rows (8)

- **U-APP-DIAGNOSTIC-VAULT-R8-001** — `r8-variant/diagnosticRelease-vault-seam-mapping.txt`
  + `diagnosticRelease-dex-seam-descriptors.txt`: R8 identity mappings and raw dex
  descriptors prove `VaultRepositoryImpl`, `VaultService`, `VaultItem`,
  `Outcome$Success`, `MasterSeedProvider` survive optimization in the
  diagnosticRelease APK. *Limitation:* proves the test-only diagnostic seam, not
  production release retention (stated in the proguard file itself).
- **U-APP-PROGUARD-DIAG-WRITER-055-001** — `r8-variant/*-writer-keep-mapping.txt` +
  dex scan + minified `ConfiguredFidoDiagnosticPrivacyTest` dispatch OK(1):
  keep rules (`proguard-rules.pro` L20–32) → identity mappings → dex descriptors
  for `LocalCrashReportingLogWriter`, `LogDirectoryProvider`,
  `AndroidLogDirectoryProvider`, `logDeniedStartupPermissions`, kermit in BOTH
  clipboardAuditMinified and diagnosticRelease APKs.
- **U-CLIP-OBSERVER-TEST-MANIFEST-001** — `clipboard-runs/`: merged
  clipboardAudit androidTest manifest (provider absent via `tools:node="remove"`),
  runtime `dumpsys` 0 providers, `ClipboardObserverIsolationTest` OK(1).
- **U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001** — `clipboard-runs/`:
  scheduled-attempt against `com.chimali.clipboardaudit.minified` returns
  **Unverified (ControlledPackageAccessUnavailable)** — the harness's run-as
  contract cannot operate on a non-debuggable package (structural, by design).
  Post-fix merged manifest + dumpsys prove provider removal; isolation test still
  fails only at the run-as boundary. *No pass is claimed for the minified
  scheduled-attempt; the row's runtime path remains unproven by design.*
- **U-CORE-CREDENTIAL-ID-HEX-001** — `host-runs/CredentialIdRepresentationPrivacyTest`
  (2/2): `CredentialId.toString()` redacts the encoded id; descriptor `toString`
  and `CredentialId.fromEncoded` validation errors do not disclose raw bytes.
- **U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001** —
  `device-runs/` `CredentialListRenderBoundaryDeviceTest` OK(1) on API 35:
  120-credential LazyColumn dataset (unique IDs), 6 scroll gestures, 288 frames
  counted via Choreographer — a real FIDO credential-list render workload.
- **U-PAIRED-DEVICE-SCHEMA-001** — `host-runs/PairedDeviceSchemaCleanupTest` (1/1):
  real in-memory SQLite via SQLDelight driver — `saveDevice` ×2,
  `deleteDevice` removes exactly the targeted row (raw queries + Flow agree).
- **U-VAULT-SAVE-ERROR-TEXT-001** — `vault-render/`: `EntrySaveErrorRenderTest`
  OK(1) on API 35 + Mi A2 API 29; literal marker string (incl. `<b>` markup)
  asserted via semantics and rendered to PNG screenshot. Moto API 33 blocked by
  lockscreen — environment precondition, transcript retained.

## R3-origin rows (4)

- **U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001** —
  `device-runs/paired-event-3devices/`: `BluetoothHidTransportPairedEventDeviceTest`
  OK(1) on all three devices — a successful GetAssertion publishes
  `Fido2Event.InteractionSuccessful` carrying the connected host address. Directly
  exercises the publication path the disconnect test could not reach.
- **U-FIDO-LOOKUP-TRACE-SINK-001** — `device-runs/` `LookupTraceSinkPrivacyDeviceTest`
  OK(1) on API 35 under Perfetto atrace: 20 emitted sink lines scanned against
  secret patterns, 0 violations; logcat transcript preserved.
- **U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001** —
  `host-runs/SimulatedAssessmentFixtureDisposeOwnershipTest`: `dispose()` zeroes
  `storedPublicKeyEncoding`, RP `credentialId` (via getter), `generatedKeyBytes`,
  and destroys the private key — post-disposal buffer state asserted directly.
- **U-FIDO-UV-TYPES-OWNER-001** — `host-runs/UserVerificationTypesOwnershipTest`
  (7/7): direct ownership/contract assertions for `UserVerificationTypes`
  including enrollment and PIN-model diagnostics paths.

## Preserved limitations (not upgraded)

- T193 minified scheduled-attempt: structurally Unverified (run-as contract);
  no claim of minified clipboard lifecycle coverage.
- T197: moto API 33 run blocked by lockscreen; 2-device pass only.
- T190: diagnostic seam retention only; production release R8 remains an
  external gate.
- New test sources are uncommitted worktree files (hashes in manifest); the
  candidate commit/tree are unchanged.
