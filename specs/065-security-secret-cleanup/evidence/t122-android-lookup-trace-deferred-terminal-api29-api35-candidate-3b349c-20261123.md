# Android lookup trace deferred terminal ordering — API 29 and API 35 — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/AndroidLookupTraceEventSink.kt`, SHA-256 `3C60B71DE8A090FA92C2E2E79F583DBDC36400DF126332FC95EC17A8C311C0B4`.
- Isolated `diagnosticDebug` target APK SHA-256 `6F66442BCC02759AA6C73FDE74513C44B7C53747D269D2B8FA2BACF089FDB752`; instrumentation APK SHA-256 `00C843ADB3B5B9143C9373AB8A245862DCF36A8142EE7A26B804B3412151C70F`.
- The temporary instrumentation drove one synthetic operation through mapping, paired resume, deferred `recordTerminal` (`DEFERRED`), paired suspend, then terminal callback. Both API 29 physical Mi A2 and API 35 AOSP emulator passed 1/1. Tests asserted mapping → resume → suspend → terminal order in both the initialized private writer and Logcat, and no password/seed/`SEC065_SECRET_` marker.
- App tracing was active on both API cohorts. Each filtered trace contained the paired `S` and `F` records for the fixed coroutine segment and cookie 149. Only the two synthetic marker records per device were retained; full system traces were discarded.
- Diagnostic packages were uninstalled after each run and verified absent. No Logcat buffer clearing or real credential, secret, authenticator or Bluetooth interaction occurred.
- Limits: debug variant and one API 29/35 cohort each; does not establish release/minified or production-signed behavior, other OEMs, duplicate/rejected correlations, or all upstream cancellation/failure paths. T122 remains open.

## Retained artifact hashes

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/android-lookup-trace-deferred-terminal-probe-source.kt` | `C4EDF22536B588E9B56D222D5EEE283447DE317B598344738F478489EF9FA7B5` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `A77A974541A68AB1E32059620B243C3C0C0DDA9A58ABE9F0AFCE7979DF526E77` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api29-mi-a2-private-writer-output.txt` | `BB38D474887B9AABD8FFB3E8E76C51A3884648EFFAD1D8C4130C2BF5576ACABE` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api29-mi-a2-configured-logcat.txt` | `BA8F5352D4FAF55830AF14204E0E3FE5E2337DC0A6E31B010EF9323C7A3F7DF0` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api29-mi-a2-filtered-trace-markers.txt` | `1701E3F73C5EE2C4DF378C7023F206461AC8A9DAB95D3EE2E35B943B2F7BB0C1` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api29-mi-a2-device-and-apk-facts.txt` | `7AF810FEBA5473C0C5B760501E1D5D8CBB5739CF20EF2BCA0E0398B29BE2A9BD` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api35-emulator-instrumentation-output.txt` | `795E3C982F7B54D31D1D15967EAF7D4CA2D00CE90C5B9ECE12B5B57252321C69` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api35-emulator-private-writer-output.txt` | `311B3B032E6880B5F0046932164617223F9A39176B2D7228CA4AA5DE147D403A` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api35-emulator-configured-logcat.txt` | `91735F2581C144D3AFFB6BB7D0E269359110F7B854E829E9E30FE589B02FECE5` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api35-emulator-filtered-trace-markers.txt` | `869EC84A0CB3D3212C50C9A81768E5A95E640CBE40B3E3E0EB6147D499631D5E` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/api35-emulator-device-and-apk-facts.txt` | `2B4779DE4EBC80FDA9E1BAA0042A725EB1C850DF5C1CCC2FC9EE1AAE3C69C125` |
| `candidate-3b-t122-lookup-trace-deferred-api29-api35-20261123/command.txt` | `FEEA2304FBAC567730F0FFB0D0BF18604F006ADABB411FE7AD271AFAC71CDB02` |
