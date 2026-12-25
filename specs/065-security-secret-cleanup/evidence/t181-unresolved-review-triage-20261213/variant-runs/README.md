# T181 c90 variant runs — 2026-12-13

Candidate c90dcff6 + uncommitted T181 test-only additions (VaultCommandOwnershipTest). Device: Xiaomi Mi A2, Android 10/API 29, fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.

## Builds (all BUILD SUCCESSFUL at c90)

| Variant | Command | Result |
|---|---|---|
| diagnosticDebug | `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug` | APKs built; hashes in `apk-sha256.txt` |
| diagnosticRelease (R8) | same with `diagnosticRelease` | APKs built; `minifyDiagnosticReleaseWithR8` executed |
| clipboardAudit | `-PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest` | APKs built |
| clipboardAuditMinified (R8) | `-PchimaliTestBuildType=clipboardAuditMinified :app:assembleClipboardAuditMinified :app:assembleClipboardAuditMinifiedAndroidTest` | APKs built; `minifyClipboardAuditMinifiedWithR8` executed |

Merged manifests preserved: `merged-manifest-*.xml`.

## Device executions

1. `DirectFidoPerformanceLogcatPrivacyTest` on diagnosticDebug — `am instrument` OK (1 test).
2. `DirectFidoPerformanceLogcatPrivacyTest` on diagnosticRelease — `am instrument` OK (1 test).
3. `run-clipboard-observation.ps1` RunId `c90_mia2_sched03`, case `scheduled-attempt`, target `com.chimali.clipboardaudit` — **Passed**: `ClearRequestSubmitted` after the 30 s deadline; independent observer reported `absent` while target alive. JSON: `clipboard-observation-c90_mia2_sched03.json` SHA-256 `b86d0c193945b6528f032b69e645f4b2b9a314fd30739e05eeeef04e17ca6fb7`.
   - Note: two earlier attempts (`sched01`, `sched02`) returned Unverified at device-preflight — cause was Windows PowerShell 5.1 lacking `ConvertFrom-Json -AsHashtable`/`[Convert]::ToHexString`; the script requires `pwsh`. Failed artifacts retained as `*-powershell51-failed.json`.
4. `ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` on clipboardAuditMinified (non-debuggable, `flags=[HAS_CODE ALLOW_CLEAR_USER_DATA]`) — `am instrument` OK (1 test), first c90-bound minified audit-variant result (prior was API 35 emulator only).

## Cleanup

All four audit packages and both diagnostic package pairs uninstalled after runs; `pm list packages` shows only pre-existing `com.chimali` and `com.chimali.diagnosticrelease.t122probe` (untouched). No clipboard text was read; observation is metadata-only.

## Scope limits

- c90-bound variant build/device evidence for the listed rows; not production release signing/R8, not hosted integration, not other devices/variants.
- The clipboardAudit scheduled-attempt is one foreground API 29/OEM case; process-death retention limitation from T176 stands.
