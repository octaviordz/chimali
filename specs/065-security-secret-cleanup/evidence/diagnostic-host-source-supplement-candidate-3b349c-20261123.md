# Candidate 3b diagnostic emitter host-only supplement — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: six per-source dispositions from `diagnostic-emitter-dispositions-candidate-3b349c-20261123.md`: transport lifecycle failures, CameraX bind/release failures, discoverability launch failures, Bouncy Castle warm-up failure, Bluetooth HID report-send failure, and Bluetooth HID configuration resolution.
- The retained exact-candidate host XML contains seven passing test cases across four suites. Tests use synthetic failure/details and captured Kermit diagnostics. The warm-up suite also exercises a temporary `LocalCrashReportingLogWriter` file with a synthetic provider failure. No tests were run during this review.
- These are host-only source-linked findings. Captured diagnostics and a temporary file do not establish the installed Android production destination, Logcat/file routing for each callsite, device/OEM behavior, or iOS/native output. The Bluetooth config assertion checks absence of manufacturer/model labels, not a physical device identity value.

## Candidate production source hashes

| Source | SHA-256 |
|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt` | `49B53662BD1EB2AF38236E1C6CE3EA68970E93172819BF4EBE4C6009A4481006` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt` | `48DFD10D40CC0F23493E6229D3F3C5A0E3618D01060F29B8C02CD52067E07B3A` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt` | `A04885C00E2158B839FEDD7D0C477088BBAE08040D5CEA4FE6593CA95089F915` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/WarmUpHelper.kt` | `85C179208B56B2B8986359970247AF24836A76C506145A4FFDAD956EC351221C` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt` | `C649136713B365CA23A536F1E365143EDF662B9CF691548551E01D98C680BFAE` |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt` | `074C73CB958A5BE7C3BFDDF2F4B2A73C8912AA9D9706246B6057BA38C9FA4201` |

## Candidate host test-source hashes

| Test source | SHA-256 |
|---|---|
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/presentation/ui/DiagnosticEmissionPrivacyTest.kt` | `DAD9A56F38C92221B924CBAD38DD5235EE9724FEE2734BAE9279924F3804A37F` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/WarmUpHelperPrivacyTest.kt` | `E6D3D943788AFB82C3A1428D4D816C52BFFEBB43C167D4EA35980476C03EAC00` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSenderPrivacyTest.kt` | `AA71F50CB6295C11AC330B022131FCFE6625CBE20BCBAE7D4D8F69174F50E94E` |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProviderPrivacyTest.kt` | `74929FA58E3236F5DC3BC4A9E5386C58161A5656EDE3DB5F5315AC36BDB9A010` |

## Retained exact-candidate host XML

| XML path | Tests | Failures | Errors | SHA-256 |
|---|---:|---:|---:|---|
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.presentation.ui.DiagnosticEmissionPrivacyTest.xml` | 3 | 0 | 0 | `3BEB03715DD2A92ECD6B36FC02A4D06BA609DDF63DADDF743C7F5C3C2E8FF84D` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.util.performance.WarmUpHelperPrivacyTest.xml` | 2 | 0 | 0 | `D6CA58CBA46FF1079257D1B8978CB11D86BA3BE88A452B966B31F95562F4DE6C` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidReportSenderPrivacyTest.xml` | 1 | 0 | 0 | `DED7911CC7EEDC78169821C5DD0E0F2C59E090D6F4F6D06FE287526D5DB6CD13` |
| `candidate-3b-fido-full-host-results-20261122/TEST-com.chimali.fido2.bluetooth.BluetoothHidConfigProviderPrivacyTest.xml` | 1 | 0 | 0 | `8190A08BB67457DB0FAF548BD07F26F4145572B04E1AC3FEB2F43DE45C17DDE9` |

## Per-source results and limits

| Source path | Retained assertion | Disposition |
|---|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/service/Fido2TransportService.kt` | Three diagnostic-helper tests inject transport failure details and assert captured emissions omit them; source callsites pass failed Results and fixed operation enums to the helper. | Host-only, limited; production Android destinations remain unverified. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/MnemonicQrScanner.kt` | The same test class injects camera bind/release exception details, verifies the fixed `Camera error` UI text and checks captured logs omit both markers. | Host-only, limited; camera device lifecycle and production Android destinations remain unverified. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/Fido2HomeScreen.kt` | The same test class injects a synthetic discoverability `SecurityException` and checks captured diagnostics omit its detail. | Host-only, limited; activity/device execution and production Android destinations remain unverified. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/WarmUpHelper.kt` | Two tests inject a synthetic provider exception; one asserts the temporary crash-log file contains a fixed failure line without provider detail, and the other checks captured raw diagnostics omit the marker. | Host-only, limited; the test constructs a temporary writer and does not establish the installed production file/Logcat destination. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt` | A mocked HID provider throws a synthetic detail; the captured diagnostic omits it, the caller input remains intact and the staged report copy is zeroed. | Host-only, limited; Bluetooth profile/device execution and production Android destinations remain unverified. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidConfigProvider.kt` | A host resolution asserts captured diagnostics contain no `manufacturer=` or `model=` labels; source emits a fixed configuration-resolved message. | Host-only, limited; this does not substitute for a physical-device value or destination probe. |

Six paths now have candidate source-linked host dispositions. T122 remains open for configured production destinations, the remaining emitters and iOS/native output.
