# Android GATT host startup failure through configured writers — 2026-11-23

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`. Production source `AndroidFidoBleGattServerHost.kt` SHA-256: `82A1315DE4807646B48EBC0483F43414214A2FC02D835A0D910E0BB8A07050B3`.
- Built isolated `diagnosticDebug` target and instrumentation APK with `:app:assembleDiagnosticDebug :app:packageDiagnosticDebugAndroidTest --no-daemon -PchimaliTestBuildType=diagnosticDebug`. Target APK SHA-256: `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256: `9DEE5B0158F83ECB12411738DFD626FFD46504556E35EAB3587BC6DE0177F4D3`.
- The synthetic test supplied a `ContextWrapper` that throws a marker-bearing `SecurityException` when the host requests `BLUETOOTH_SERVICE`. It verified `start()` returns the expected failed result, the fixed startup warning reaches Fido2Initializer-configured private storage and process Logcat, and neither output contains the exception marker. The injected failure occurs before a Bluetooth manager or GATT server is opened.
- The test passed 1/1 on physical Xiaomi Mi A2 / Android 10 / API 29 (`2ac6876`) and 1/1 on the API 35 AOSP Android ATD emulator (`emulator-5554`, Android 15). No Bluetooth adapter, GATT server, peer, or authenticator was used.
- Scope is limited to startup permission failure. Service-registration timeout/rejection, callback status failures, notification paths, cleanup permission failures, non-debuggable/release routing, rotation/fallback and additional OEMs remain UnVerified. Temporary probe source and isolated packages were removed; no production source changed.

## Retained artifacts

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/android-gatt-host-startup-configured-writers-probe-source.kt` | `12E13C06FCC66AA0D56D60B4C72297662DE34D598463C0A01D51CC9A349668A6` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `A9C4E52E51C1AADDF879FEFA2D3BBBACC3A9631124D68FBBD3C61AF3085F77AE` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api29-private-writer-excerpts.txt` | `CB674E368DBEEC32B6075634AC1ACFF2BFC22E69DD170FAA17DE865CDE70F033` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api29-logcat-excerpts.txt` | `D57BF587B7637A21A04CE7699E41A9DFBEB9D43938A007FA97B748A05C5ACBDE` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api35-aosp-emulator-instrumentation-output.txt` | `CADAC943922CDCFF25D08A166BC2D04882D19AAA596B7BF60BEA0606E7DF3075` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api35-private-writer-excerpts.txt` | `F289EA57E0D7C50A67A37CE7694E585C6A7F9B973BDAB81942A2D2B3CC8CF72E` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/api35-logcat-excerpts.txt` | `734A815FBEA36AD016C8752BD8B15ACCC682F15528F22B93C915C2816385728C` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/device-facts.txt` | `85E85A9DECECDE81659932B1651F0ED4A112651F68799FDF00FBB4CC5365B383` |
| `candidate-3b-t122-android-gatt-host-startup-api29-api35-20261123/command.txt` | `078BB6B348763F7A0B4F163886B411B8EE623D354AFB6B0DDAE8CFD4D0B68BD9` |
