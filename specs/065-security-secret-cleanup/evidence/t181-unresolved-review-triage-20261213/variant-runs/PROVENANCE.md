# variant-runs provenance — 2026-12-13

Candidate c90dcff6 + uncommitted T181 test-only additions. Device: Xiaomi Mi A2, Android 10/API 29, `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`, serial `2ac6876`.

## Build receipts (Gradle console output retained in session; APK hashes authoritative)

| Variant | Gradle command | APK hashes |
|---|---|---|
| diagnosticDebug | `:app:assembleDiagnosticDebug :app:assembleDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug` | `apk-sha256.txt` |
| diagnosticRelease | same with `diagnosticRelease` (includes `minifyDiagnosticReleaseWithR8`) | `apk-sha256.txt` |
| clipboardAudit | `-PchimaliClipboardAudit=true :app:assembleClipboardAudit :app:assembleClipboardAuditAndroidTest` | `apk-sha256.txt` |
| clipboardAuditMinified | `-PchimaliTestBuildType=clipboardAuditMinified :app:assembleClipboardAuditMinified :app:assembleClipboardAuditMinifiedAndroidTest` (includes `minifyClipboardAuditMinifiedWithR8`) | `apk-sha256.txt` |

Merged manifests: `merged-manifest-*.xml`.

## Raw instrumentation transcripts

- `instrument-diagnosticDebug.txt` — install + `am instrument` OK (1 test) `DirectFidoPerformanceLogcatPrivacyTest` + uninstall receipts, UTC timestamps.
- `instrument-diagnosticRelease.txt` — same for diagnosticRelease.
- `instrument-clipboardAuditMinified.txt` — install + `dumpsys package` flags (`HAS_CODE ALLOW_CLEAR_USER_DATA`, non-debuggable) + `am instrument` OK (1 test) `ConfiguredFidoDiagnosticPrivacyTest#configuredFileWriterRotationAndFallbackOmitSyntheticValuesAndFailures` + uninstall receipts.
- `clipboard-observation-c90_mia2_sched03.json` — raw controller artifact for the clipboardAudit `scheduled-attempt` case (**Passed**); `*-powershell51-failed.json` are retained harness preflight failures (Windows PowerShell 5.1 lacks required .NET APIs; `pwsh` used for the passing run).

All audit/diagnostic packages were uninstalled after each run; `pm list packages` confirmed only pre-existing `com.chimali` and `com.chimali.diagnosticrelease.t122probe` remain.
