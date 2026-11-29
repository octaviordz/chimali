# Mnemonic QR camera failure diagnostics through configured Android writers — 2026-11-23

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. Production source `MnemonicQrScanner.kt` SHA-256: `48DFD10D40CC0F23493E6229D3F3C5A0E3618D01060F29B8C02CD52067E07B3A`.
- Built isolated `diagnosticDebug` target and test APK with `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug`. Target APK SHA-256: `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256: `B59CC9FCCFA0F05B7A88874D314E5EC6CE8BFAA630D6616949CFA6E1FE94F6CC`.
- The synthetic test invoked the exact candidate `reportMnemonicCameraBindFailure` and `logMnemonicCameraReleaseFailure` helpers through reflection, passing a marker exception. It verified the bind callback receives the fixed `Camera error`, both fixed warning/error diagnostics reach Fido2Initializer-configured private storage and process Logcat, and the exception marker is absent from both outputs.
- The test passed 1/1 on physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`) and 1/1 on the API 35 AOSP Android ATD emulator (`emulator-5554`, Android 15). Retained Logcat excerpts show only fixed messages. No physical camera was opened or modified.
- Scope is limited to these two failure helpers and debug/test configured destinations. The QR word-count warning, actual CameraX lifecycle/bind/unbind behavior, non-debuggable/release routing, rotation/fallback and additional OEMs remain UnVerified. The probe source and isolated packages were removed; no production source changed.

## Retained artifacts

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/mnemonic-qr-scanner-configured-writers-probe-source.kt` | `A5BEAF16D3B9F091615AE54D7A84B96460E47926F63BAF821879C2345F0A8617` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `C8E0FE49808616BABF86312686A52205718393ED385268B34E3BB60E492F8A1D` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api29-private-writer-excerpts.txt` | `7FC2819B3D2DDA03659484EAAD9C6F2FD64C9F0865A76FA12D1E90601ABD8B32` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api29-logcat-excerpts.txt` | `D72C0C3CA4B1849F51C29EEF1310FF2112A44F6AF482E1198C0050B3E50127D0` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api35-aosp-emulator-instrumentation-output.txt` | `D8D99790247069061A173EDA10030E6E9F62314F769322DEAD8057E9E07D1345` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api35-private-writer-excerpts.txt` | `86F009407AB791DA88ADF672C1DBFFD9CC2365C6385581AC4F7089DB237C81E3` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/api35-logcat-excerpts.txt` | `5BEEDBAD03801FEAA9D50D86DBE4C3C7B223D14E0710C639022E1BD46EF01E78` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/device-facts.txt` | `85E85A9DECECDE81659932B1651F0ED4A112651F68799FDF00FBB4CC5365B383` |
| `candidate-3b-t122-mnemonic-qr-scanner-api29-api35-20261123/command.txt` | `D3946E613035EAF342686E0C3280B96717A40812F364A902C0A49D2B2E71B68A` |
