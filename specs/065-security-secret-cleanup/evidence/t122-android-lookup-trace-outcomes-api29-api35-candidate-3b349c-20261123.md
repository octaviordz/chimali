# Android lookup terminal outcomes through initialized writers — API 29 and API 35 — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt`, SHA-256 `3C60B71DE8A090FA92C2E2E79F583DBDC36400DF126332FC95EC17A8C311C0B4`.
- Built isolated `diagnosticDebug` target and instrumentation APK from the frozen checkout. Target APK SHA-256 `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256 `57B67B6962AD26E489FE95077DDF8AB303809F4357A41BCAF1F0B29C528EC3EC`.
- Ran `AndroidLookupTraceOutcomeProbeTest` once on physical Xiaomi Mi A2 / Android 10 / API 29 and once on the API 35 AOSP Android ATD emulator / Android 15. Both passed 1/1. No Logcat buffers were cleared; each synthetic session ID was unique.
- Each run drove one mapped lookup to a `cancelled` terminal outcome and a second mapped lookup to a `failed` terminal outcome. Four fixed diagnostic records per cohort (mapping plus terminal for each operation) were asserted and retained from both the Fido2Initializer-configured private writer and configured Logcat. Tests asserted absence of password, seed and `SEC065_SECRET_` markers.
- Both private outputs report `Trace.isEnabled=false`; this probe covers the configured diagnostic writer routes for terminal outcomes, not platform trace markers. Trace marker output when enabled is separately recorded in `t122-android-lookup-trace-enabled-api35-candidate-3b349c-20261123.md`.
- Temporary probe source and the isolated diagnostic packages were removed from the frozen checkout/devices after capture. No credential, authenticator, Bluetooth or real secret material was used.
- Limits: debug variant only; does not prove release/minified or production-signed routing, duplicate/rejected correlations, deferred ordering races, other OEMs, or every upstream cancellation/failure path. T122 remains open.

## Retained artifact hashes

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/android-lookup-trace-outcome-probe-source.kt` | `ED0526BA4ADBD74C08ED6D3501C877E6B325D72D5D204DFDA31C4BED5BF66F3A` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `E592894FAFBB7D1724EAC191DE82DFACD26F315E980F4FEAB7B7ECAAAE978379` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api29-mi-a2-private-writer-output.txt` | `E38BBD866667D72C3489609DE29DE25647D7E63D73EEC08771599A93291239FC` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api29-mi-a2-configured-logcat.txt` | `265B35F9B003E0F6BB0D67843E4FE185EE4EDBFFE6445CD6EEB1F417BABAEC46` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api29-mi-a2-device-and-apk-facts.txt` | `216A231826208B4CAB35EFDAD0FFB1A8D6009D7C7D3F3F254971F566834B210E` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api35-emulator-instrumentation-output.txt` | `20116913800E1AFA1D258AE3C70C9E0A3D2DDBC4EECC311AF7711FC38CCCC368` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api35-emulator-private-writer-output.txt` | `854519DD6C1D5926D2CB5E997FAF4DBAD4E201C5972ED65BB0152E8B92B36BAD` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api35-emulator-configured-logcat.txt` | `243C8CA51F195EC4A36A88BD0EF4C861442948D154D235218D6BBB66E39DC4C8` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/api35-emulator-device-and-apk-facts.txt` | `14E72032B0BFC39DE48A81613C07570B9227E6D3CEDFC839A2DEBB1B45516DAE` |
| `candidate-3b-t122-lookup-trace-outcomes-api29-api35-20261123/command.txt` | `D5FB14BDF16C47E22C7C6A8CD6D26BF4F2EA63F884FC97B1AE888ABD3D108280` |
