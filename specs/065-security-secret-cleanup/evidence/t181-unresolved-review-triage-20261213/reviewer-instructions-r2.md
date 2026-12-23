# T181 reassessment request R2 — 20 rows with newly supplied c90 evidence

**To:** independent reviewer of record for the T180 consolidated review.
**Candidate:** `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` / tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.
**Scope:** exactly the 20 `review_item_id`s below. The earlier four removal rows were already accepted with limitations (`reviewer-response-20261213-removal-rows.md`) and are out of scope here.

Verify `reassessment2-SHA256SUMS.txt` before relying on any listed file. All runs were executed 2026-12-13 on the c90 worktree plus uncommitted T181 test-only additions.

**Provenance added after first R2 pass:** `host-runs/PROVENANCE.md` binds the uncommitted `VaultCommandOwnershipTest.kt` source (copy + SHA-256 `9d52492b…2003c`) to its 3/3 host run; `variant-runs/PROVENANCE.md` records build commands, APK hashes, and raw `am instrument` transcripts with install/uninstall receipts (`instrument-*.txt`). `benchmark-c90/` and `device-runs/` contain raw result XML/JSON.

## Group A — variant builds + Mi A2/API 29 device runs (`variant-runs/`)

Rows: `U-APP-DIAG-DIRECT-SINK-DEBUG-001`, `U-APP-DIAG-DIRECT-SINK-TEST-001`, `U-APP-DIAG-PROGUARD-PROBE-001`, `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001`, `U-APP-DIAGNOSTIC-VAULT-R8-001`, `U-APP-PROGUARD-DIAG-WRITER-055-001`, `U-CLIP-OBSERVER-TEST-MANIFEST-001`, `U-CLIP-TARGET-AUDIT-MINIFIED-ACTIVITY-001`, `U-CLIP-TARGET-MINIFIED-MANIFEST-001`, `U-DIAG-AUDIT-APP-001`, `U-DIAG-AUDIT-APP-MINIFIED-001`.

Evidence: `variant-runs/README.md`, `apk-sha256.txt` (8 APKs), `merged-manifest-*.xml` (4 variants), observation JSON `clipboard-observation-c90_mia2_sched03.json` (**Passed** scheduled-attempt), two retained `*-powershell51-failed.json` preflight failures (harness PS-version issue, not product), and `am instrument` OK(1 test) results for `DirectFidoPerformanceLogcatPrivacyTest` on diagnosticDebug and diagnosticRelease and `ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` on clipboardAuditMinified (non-debuggable).

## Group B — macrobenchmark (`benchmark-c90/`)

Row: `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`.

Evidence: `benchmark-c90/README.md`, `result.xml` (1/1 pass), `com.chimali.macrobenchmark-benchmarkData.json` (median frameCount 161.0, 5 runs; P50 10.31/P90 24.3/P95 28.054/P99 247.354 ms), five `*.perfetto-trace`, `apk-sha256.txt`. Prior 8183b9d API 35 `FrameTimingQuery` failure remains an execution limitation, not a defect.

## Group C — vault device suite (`device-runs/`)

Rows: `U-VAULT-PASSWORD-DETAIL-COPY-001`, `U-VAULT-SAVE-ERROR-TEXT-001`.

Evidence: `device-runs/TEST-Mi-A2-10-feature-vault-connectedDebugAndroidTest-c90-20261213.xml` — `:feature:vault:connectedDebugAndroidTest` **37/37 pass** on Mi A2/API 29, including `SensitiveDetailScreenDisposalTest` (PasswordDetailScreen), `VaultListScreenTest`, and navigation/copy-path instrumentation tests. Limits: clipboard text never dumped; no dedicated EntrySaveError screenshot assertion — rendered fixed strings proven by source + host tests.

## Group D — host unit/contract runs (`host-runs/`)

Rows: `U-VAULT-COMMAND-OWNER-001`, `U-SEC-HDK-MANAGER-API-001`.

Evidence: `host-runs/TEST-com.chimali.core.domain.eventsourcing.vault.VaultCommandOwnershipTest.xml` (new test, 3/3 — direct `VaultCommand.clearSensitiveMemory()` assertions for Create/Update/Delete); `host-runs/TEST-com.chimali.core.security.hdkeys.HdkP256Test.xml` (6/6 — `deriveChild`/`deriveChildPrivateKey` vectors, ownership, error rejection), `TEST-com.chimali.core.security.api.HdkTypesOwnershipTest.xml` (2/2), `TEST-com.chimali.core.security.impl.SecurityApiOwnershipContractTest.xml` (3/3).

## Group E — bound to existing T178/T179 c90 maps (no new run needed)

Rows: `U-APP-NAV-PREFERENCES-001`, `U-APP-ROUTING-PROJECTION-001`, `U-CORE-CREDENTIAL-ID-HEX-001`, `U-PAIRED-DEVICE-SCHEMA-001`.

Evidence already sealed in the T180 packet `inputs/` (T178/T179 c90 row maps): `U-APP-NAV-PREFERENCES-001` and `U-APP-ROUTING-PROJECTION-001` → c90 `AppRoutingTest` 6/6 (host-only; device rendering gap recorded); `U-CORE-CREDENTIAL-ID-HEX-001` → 9 matched c90 host suites 0 failures; `U-PAIRED-DEVICE-SCHEMA-001` → 6 matched c90 suites 0 failures incl. connected report.

## Requested disposition

For each of the 20 rows: row-specific disposition, assertion-adequacy, runtime/heap applicability, limitations, rationale. Distinguish missing evidence from failed behavior. The 55 rows recorded as `open_run_recorded_preconditions_unmet` (Perfetto/physical-peer preconditions) and the 4 external-gate rows (iOS x2, physical BLE/HID peer, provider/OS/IME) are **not** in this request; they remain explicitly open.
