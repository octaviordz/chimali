# Registration prompt request and cancellation diagnostics through configured Logcat — 2026-11-23

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. Production source `RegistrationPromptViewModel.kt` SHA-256: `BBD9FB5C7B7918D7BB51386101826CC0803EA9036A05900753CFD44BC8404D4D`.
- Built the isolated `diagnosticDebug` target with `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug`. Target APK SHA-256: `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256: `E9DDAD3B2C9228E406CBA5C36E1BFD0F27F21DD6FC3EBA8120D95BEC212F93E8`.
- The probe created a synthetic `RegistrationRequested` event with marker RP/account values, a required-verification option, a stub verification service and a no-op seed provider. It waited until the prompt reached consent, cancelled the synthetic deferred, and verified the ViewModel reached `Cancelled`. The actual candidate use case was resolved from the app's Koin graph but not invoked. The configured process Logcat received a new fixed `Registration request received` line and contained none of the RP/account marker.
- The test passed 1/1 on physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`) and 1/1 on the API 35 AOSP Android ATD emulator (`emulator-5554`, Android 15). This is DEBUG-only output; the emitter uses `Logger.d`, so no private-file output is claimed. No biometric prompt, credential registration, Bluetooth transport or real credential material was used.
- Scope is limited to request receipt and cancellation. Other registration log branches, release routing, private-file/rotation/fallback destinations and additional OEMs remain UnVerified. The temporary source and isolated packages were removed; no production source changed.

## Retained artifacts

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/registration-prompt-configured-logcat-probe-source.kt` | `28A384DE6DCF4B219BDF721C295EE5D97CB6E2DB2A042F5248627B54BB0FA42D` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `730C4EB5548AF501DC3930DC40CFD7E49F7BFB369FC6EB4BE74E325CBA0D4DB2` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/api29-logcat-excerpts.txt` | `FA7AB5A7C9AD52E05AB569B14368D2210A1E206F289A59AEA7B86DD30EB522E4` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/api35-aosp-emulator-instrumentation-output.txt` | `00366670A78C573250F9D7EA175BEAECF448BFE659FFAA9DA8D66D97B803F426` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/api35-logcat-excerpts.txt` | `6E4336C648D58388E8DEB01E7CC1F089C0592841CBDCF294B9276D5660A0C0D2` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/device-facts.txt` | `85E85A9DECECDE81659932B1651F0ED4A112651F68799FDF00FBB4CC5365B383` |
| `candidate-3b-t122-registration-prompt-api29-api35-20261123/command.txt` | `545334448BB016C4963FC538912F5D7BFE8A16A88560B1895802F7016A7A0006` |
