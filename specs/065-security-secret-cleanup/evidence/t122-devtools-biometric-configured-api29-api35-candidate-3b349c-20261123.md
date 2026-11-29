# DevTools biometric diagnostic through configured Android writers — 2026-11-23

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. The production `DevToolsViewModel.kt` source hash is `5ed3e95f58b399a9e0106037e38319c438c3c9446d46fba0b851fb5d7981dc9a`, matching the candidate disposition census.
- Built the isolated debuggable `diagnosticDebug` application and instrumentation APK with `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug`. Target APK SHA-256: `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`. Instrumentation APK SHA-256: `3EB7E4C569B26D09B658479A0614F32FC0DE7951FEF1A19FA161D83D740D5D62`.
- A temporary instrumentation probe directly constructed the exact candidate `DevToolsViewModel`, supplied a no-op `MasterSeedProvider`, and delivered `BiometricError(errorCode=2718, message="SEC065_SYNTHETIC_BIOMETRIC_MESSAGE_T122")`. The UI state retained the supplied message for presentation. The test checked that this event appended the fixed `Biometric error received` warning to the app-configured private writer and added a process-scoped Logcat line, while neither output contained the synthetic code or message.
- The probe passed 1/1 on physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`) and 1/1 on the API 35 AOSP Android ATD emulator (`emulator-5554`, Android 15). Sanitized private-writer excerpts contain only the fixed warning. The instrumented Logcat assertions passed on both cohorts; the instrumentation source and test output are retained.
- This establishes only the biometric-error branch through debug/test configured destinations on these two cohorts. Other DevTools log paths, non-debuggable/release routing, rotation/fallback, additional OEM behavior, and broader T122 reconciliation remain UnVerified. No real biometric operation or credential material was used. The temporary test source and isolated packages were removed after evidence collection; no product source changed.

## Retained artifacts

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/devtools-biometric-configured-writers-probe-source.kt` | `F794BF33E32B165FE8FCAB8B9AAE82B62D05C819339FE3155B1266012F9B4C57` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `031237D5AEA264A30E91AC765FA307498186B0D792B014C7038CE93FF4F2F6EA` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/api29-private-writer-excerpt.txt` | `55E1DBDD8154879F0252B12E5E867B5F5D9A6BB0AF4058B517FF3F69C00F7DD2` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/api35-aosp-emulator-instrumentation-output.txt` | `D7CA5A6C3608B3D0BE411BFA92567A138B30B8D69312EE1475713F14F19935EB` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/api35-private-writer-excerpt.txt` | `99DFDD4E08F5E4F473C6DD54C59D089A678682C92065BD5FAC3986044F864F70` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/device-and-install-facts.txt` | `9A986A6F397800EA3EA03B616F8E4502E30EC890D4349F97F710BD59FB7DBAEC` |
| `candidate-3b-t122-devtools-biometric-api29-api35-20261123/command.txt` | `39C740347FD2B9C4FF6D6E705EE89A958ADBD755CF059E34DCDED8FFF66924CE` |
