# FIDO2 home discoverability failure diagnostic through configured writers — 2026-11-23

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. Production source `Fido2HomeScreen.kt` SHA-256: `A04885C00E2158B839FEDD7D0C477088BBAE08040D5CEA4FE6593CA95089F915`.
- Built isolated `diagnosticDebug` target and test APK with `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug`. Target APK SHA-256: `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256: `26533305F3FC082247CB3040F04085D7AA928DD82AE321C451E863CB8C55447E`.
- The synthetic test invoked the exact candidate `logDiscoverabilityLaunchFailure` helper through reflection with a marker-bearing `SecurityException`. It verified the fixed diagnostic was added to process Logcat and reached the configured private file, with the exception marker absent from both.
- The test passed 1/1 on physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`) and 1/1 on the API 35 AOSP Android ATD emulator (`emulator-5554`, Android 15). No Bluetooth adapter or discoverability prompt was invoked.
- Scope is limited to the helper's synthetic exception path and debug/test configured destinations. The real activity-result flow, other Fido2HomeScreen diagnostics, non-debuggable/release routing, rotation/fallback and additional OEMs remain UnVerified. The temporary test source and isolated packages were removed; no production source changed.

## Retained artifacts

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/fido2-home-discoverability-configured-writers-probe-source.kt` | `3DFE735FAF1225DEB81D8EBC7D8F34B7733A97F73AAA996173F3C9F44B087258` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `ABFA857EE7B64BDDCCD60CE3BB598302E6BD421637D97788456D1C4EFD136604` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api29-private-writer-excerpts.txt` | `D3B6CF27C6A40450CBE1276E08DE517F37A7E414BF6FC0F6064171FA90C9CF47` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api29-logcat-excerpts.txt` | `FF86F144A485E852EC853E47C6B24C8355B978330E53F653F53BBE21BA5A1BA2` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api35-aosp-emulator-instrumentation-output.txt` | `D7105DC1FF6A1D2CE36773F7069E35B3400FE6C2E45CA5587024A2CFE7101CDB` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api35-private-writer-excerpts.txt` | `8B9357B30C06F5CA64FF5DDA068A8D1FEAFE7579EA361993AD42E7AE89B9AF89` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/api35-logcat-excerpts.txt` | `1C8CEDDF483DCD33C75B5BCEBE0E13EA36EA602F259123A3CF1EFF53F3CDDD1F` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/device-facts.txt` | `85E85A9DECECDE81659932B1651F0ED4A112651F68799FDF00FBB4CC5365B383` |
| `candidate-3b-t122-fido2-home-discoverability-api29-api35-20261123/command.txt` | `9BE0CC007701AABB34B12929082B8F198D6D976781F627751A77156F56441F16` |
