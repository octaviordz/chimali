# T203 — R4 provenance addendum (outside the sealed R4 directory)

Candidate: commit `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`, tree
`fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`. All items below are **uncommitted
worktree changes** on that candidate (or evidence artifacts produced from it).
The sealed R4 directory `../t190-t201-followup-evidence-20261013/` is unchanged;
this addendum supplements it.

## 1. New / changed source files (SHA-256 in `new-source-hashes.txt`)

| Path | SHA-256 (prefix) | Variant / run association |
|---|---|---|
| `core/domain/.../vault/VaultCommandOwnershipTest.kt` | `9d52492b…` | `:core:domain:testAndroidHostTest` 3/3 (earlier T181 evidence; source bound in triage `host-runs/`) |
| `feature/fido2/.../BluetoothHidTransportPairedEventDeviceTest.kt` | `d183bb4f…` | `:feature:fido2:connectedAndroidDeviceTest`, API 29/33/35 — T198 |
| `feature/fido2/.../LookupTraceSinkPrivacyDeviceTest.kt` | `b57911fb…` | `am instrument` on emulator-5554 API 35, Perfetto atrace — T199 |
| `feature/fido2/.../PairedDeviceSchemaCleanupTest.kt` | `e6c7590a…` | `:feature:fido2:testAndroidHostTest` 1/1 — T196 |
| `feature/fido2/.../CredentialIdRepresentationPrivacyTest.kt` | `4df7a50c…` | `:feature:fido2:testAndroidHostTest` 2/2 — T194 |
| `feature/fido2/.../UserVerificationTypesOwnershipTest.kt` | `0ef914a4…` | `:feature:fido2:testAndroidHostTest` 7/7 — T201 |
| `feature/fido2/.../SimulatedAssessmentFixtureDisposeOwnershipTest.kt` | `2e96cef7…` | `:feature:fido2:testAndroidHostTest` — T200 |
| `feature/fido2/.../CredentialListRenderBoundaryDeviceTest.kt` (androidTest) | `e6675b44…` | `:feature:fido2:connectedAndroidDeviceTest`, API 35 — T195 |
| `feature/vault/.../EntrySaveErrorRenderTest.kt` | `757a9b53…` | `:feature:vault:connectedDebugAndroidTest`, API 35 + Mi A2 API 29 — T197 |
| `app/src/androidTestClipboardAuditMinified/AndroidManifest.xml` | `639c02d5…` | post-fix overlay for clipboardAuditMinified androidTest — T193 remediation |

Also modified (pre-existing session work, not part of R4 test evidence):
`tools/security/clipboard-observation-classification.ps1`,
`tools/security/run-clipboard-observation.ps1`,
`tools/security/test-clipboard-controller-synthetic.ps1` — clipboard harness
scripts (PowerShell-7 compatibility fixes used by the sched03 run).

## 2. `androidTestClipboardAuditMinified` overlay

New file `app/src/androidTestClipboardAuditMinified/AndroidManifest.xml`
(SHA-256 `639c02d58d8ed9377509d1e9c0977720b5de273580b44af349bb2c3889c6ff8f`),
full contents (11 lines): mirrors `app/src/androidTestClipboardAudit/AndroidManifest.xml`
— removes `leakcanary.internal.LeakCanaryFileProvider` via `tools:node="remove"`
from the clipboardAuditMinified androidTest manifest merger. No other overlay
content; no production-source changes.

## 3. Pre- vs post-change merged manifest evidence

In `../t190-t201-followup-evidence-20261013/clipboard-runs/`:

- `merged-manifest-clipboardAuditMinifiedAndroidTest.xml`
  SHA-256 `9b5d3ba1d1908983032ec98c7bd7caffe70086f69f7c2b7000850830ed18416f`
  — PRE-fix: `LeakCanaryFileProvider` present (lines ~61–69).
- `merged-manifest-clipboardAuditMinifiedAndroidTest-postfix.xml`
  SHA-256 `c0515c8e84f3907fd0ac0eea9049038fc080cc53ef3a4b95ec10e8a4890eb134`
  — POST-fix: provider absent; LeakCanary activities retained.
- `merged-manifest-clipboardAuditAndroidTest.xml`
  SHA-256 `c013392bfbbcb87960f2f73d07ed31fa115e5f87cc637d6c8f6c6635b43b68d2`
  — clipboardAudit variant (control: provider already absent).
- Runtime corroboration: `dumpsys-clipboardaudit-minified-test-package.txt`
  (provider registered) vs `dumpsys-clipboardaudit-minified-test-package-postfix.txt`
  (0 providers).
- Earlier minified instrumentation reference:
  `../t181-unresolved-review-triage-20261213/variant-runs/instrument-clipboardAuditMinified.txt`
  SHA-256 `b37e4fffa397211fa541ade2f2efef6f7f15886074e536cebdc99c0bf668a670`
  — the c90 rotation/fallback OK(1) run on the PRE-fix minified test APK.
  The post-fix test APK (`e9f84d55…e17f`) has NOT re-run that test; only the
  observer-isolation test was re-run (identical run-as failure).

## 4. Built APK hashes vs installed APK digests

Built APK SHA-256 (`built-apk-hashes.txt`):

- `app-clipboardAuditMinified-androidTest.apk` (post-fix):
  `e9f84d55469224355e3f0b9ac84da4df2aa9e9630f0173c86230f8b3c635e17f`
- `app-clipboardAuditMinified.apk`: `c3bcc744c62886dc3ca9e098ca0aa80c94c35098d7578d8d0051edfb19031234`
- `app-diagnosticRelease.apk`: `691c300e0d705d15a4f9a15790818946ee2fd4cfc9e277cf9f8c8365e97d5402`
- `vault-debug-androidTest.apk`:
  `1ade6a276d69153c3bc9a75fa8144427d771463cb432af6897bcdf16eff26025`
- `fido2-androidTest.apk`:
  `ac139f7797ae88d05ee683a26f781925ec28c3bdff4b75dcfd479d764bbf1faf`

**Installed-digest status: UNKNOWN.** No run pulled `/data/app` APK copies or
verified on-device digests (`pm path` + `sha256sum` of installed base.apk was not
performed). Install receipts (`Performing Streamed Install / Success`) and
`dumpsys package` flags are recorded, but installed-APK identity is asserted only
by install order, not digest. This gap is preserved explicitly — it applies to
all device runs in this packet.

## 5. Original failures preserved

- `instrument-observer-isolation-clipboardAuditMinified.txt` — PRE-fix minified
  isolation failure (run-as boundary).
- `instrument-observer-isolation-clipboardAuditMinified-postfix.txt` — identical
  POST-fix failure; proves provider was not the blocker.
- `clipboard-observation-c90_emu_min_sched01.json` — Unverified
  (ControlledPackageAccessUnavailable), retained verbatim.
- `instrument-entry-save-error-moto.txt` / `-moto-retry.txt` — moto API 33
  lockscreen-blocked render attempts retained.
- `TEST-moto g stylus 5G (2022) - 13-entry-save-error.xml` — first-attempt
  "No compose hierarchies found" failure retained alongside the two passes.
