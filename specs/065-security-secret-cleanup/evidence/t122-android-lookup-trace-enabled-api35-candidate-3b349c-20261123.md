# Android lookup async trace markers with tracing enabled — API 35 — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt`, SHA-256 `3C60B71DE8A090FA92C2E2E79F583DBDC36400DF126332FC95EC17A8C311C0B4`.
- Built target APK with `:app:assembleDiagnosticDebug` and instrumentation APK with `:app:packageDiagnosticDebugAndroidTest -PchimaliTestBuildType=diagnosticDebug` in the frozen candidate checkout. APK hashes: target `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation `E5D4F6EE0C5EB47D06292F5F66A6AB23D8D694B1B22567EF7857317D05CA538F`.
- Device: API 35 AOSP Android ATD emulator, Android 15 / SDK 35. Enabled app tracing using `adb -s emulator-5554 shell atrace --async_start -a com.chimali.diagnosticdebug sched`, then ran the named instrumentation test `AndroidLookupTraceEnabledProbeTest`. The test passed 1/1.
- The private writer output reported `Trace.isEnabled=true`. The captured trace excerpt contains exactly the paired async begin/end records for `Fido2.Registration.SettingsLookup.Coroutine`, cookie 149: `S|13354|Fido2.Registration.SettingsLookup.Coroutine|149` and `F|13354|Fido2.Registration.SettingsLookup.Coroutine|149`. The full system trace was not retained; only the two synthetic test marker records are stored.
- The paired callbacks also reached Fido2Initializer-configured private logging. The test asserted four expected callbacks and no password/seed/secret marker. No real credentials, secrets, authenticator, or Bluetooth transport were used. Diagnostic app and test packages were uninstalled; package-path checks confirmed both absent afterward.
- Limits: one API 35 emulator, debuggable `diagnosticDebug`, one paired callback lifecycle, synthetic values. This does not establish release/minified or production-signed tracing, other OEM behavior, or failure/cancellation cases. T122 remains open.

## Retained artifact hashes

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/android-lookup-trace-enabled-probe-source.kt` | `A2A2E539C71A0257A8E886A3DAA1721C503C21DCCE05E98E7315972CAF4AF533` |
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/api35-instrumentation-output.txt` | `7F401DF4C1DBE922C9D9DEA28833EFC5655D37EFEC0FAAFC4795498DDF3AA7E3` |
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/api35-private-writer-output.txt` | `810A71B39DC3F9B76773EB9D06FDF743CA5AB654B9AE90FC8EED8ACE2F6C2D4F` |
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/api35-filtered-trace-markers.txt` | `EE31C51445A26B02DD81E1591F223C7835E412F8B98EC7143543D843AC96CC57` |
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/api35-device-and-apk-facts.txt` | `4503066F31D4F98D922A81BE0D715C175C60C8CDF130C02C37C59EE83BE2F361` |
| `candidate-3b-t122-lookup-trace-enabled-api35-20261123/command.txt` | `6929D6D2EF061F47A6A37814FB81BABE48130EBB2D000A6A6A3F380ABF9933AC` |