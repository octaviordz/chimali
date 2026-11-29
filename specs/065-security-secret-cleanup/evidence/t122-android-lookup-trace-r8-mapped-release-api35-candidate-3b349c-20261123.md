# R8-mapped lookup trace through release-derived writers — API 35 — 2026-11-23

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Built the isolated non-debuggable `diagnosticRelease` target and instrumentation APK from this candidate. Target APK SHA-256 `1E0F00E51089C2FE01B8684115ABFC4505E8EBC7E33436B7757E960B43D9300F`; instrumentation APK SHA-256 `352E0C3EE45A55CFCC959476692262BB2A5D262D1F805BAE1388BB1E83300A9D`.
- No test keep rule or production source change was used. The generated `mapping.txt` SHA-256 is `C0DE6C2F56621A47868DAA248592D056BEFC95AF33E1F07551D306AAE804F9FB`; the retained excerpt maps `PerformanceTrace` to `ma2`, its `section` method to `a`, `Fido2OperationTraceContext` to `a11`, `AndroidLookupTraceEventSink` to `u8`, and `CoroutineTraceLifecycle` to `dc0`. The instrumentation invoked the mapped production suspend `PerformanceTrace.section` through reflection with a synthetic block.
- On the API 35 AOSP Android ATD emulator / Android 15, the non-debuggable target test passed 1/1. With `atrace --async_start -a com.chimali.diagnosticrelease sched`, it reported `Trace.isEnabled=true`; the Fido2Initializer-configured private file contained mapping, coroutine resume, coroutine suspend, and returned terminal records in order, with fixed synthetic fields and no secret markers.
- The filtered system trace contains the outer `Fido2.Registration.SettingsLookup` begin/end pair and the nested `.Coroutine` begin/end pair. Only these four fixed-name S/F marker lines were retained; the full system trace was discarded.
- The same APK was attempted on physical Mi A2 / Android 10 / API 29. The test stopped at its explicit `Trace.isEnabled` precondition: the shell `atrace -a com.chimali.diagnosticrelease` run did not enable app tracing for this non-debuggable target. This cohort is UnVerified for release trace output and is not counted as a pass. The failure output and exact target/mapping identity are retained.
- Both isolated `diagnosticRelease` and instrumentation packages were uninstalled after their runs and verified absent. No real credentials, secrets, Bluetooth peer or authenticator interaction was used.
- Limits: API 35 release-derived evidence uses development signing, not production signing. API 29 non-debuggable app tracing, physical/OEM release behavior, release rotation/fallback for this emitter, and the full T122 reconciliation remain UnVerified.

## Retained artifact hashes

| Artifact | SHA-256 |
|---|---|
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/android-lookup-trace-r8-release-probe-source.kt` | `E699AA4F522DCBCF0DDB24E7BE36200B813FB4298B2EB275D1C84511915C4703` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api35-instrumentation-output.txt` | `9DE483B9581C0263D2ED70ABC09DE6D8A8B5BE8599E8073CC018004446CB47B6` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api35-release-private-writer-output.txt` | `8BDF0D4D7A5C3AAE37A44F6D6F79805E7436E98D0D49B8493F22F08FC514D15C` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api35-filtered-trace-markers.txt` | `C8314027E2C5B35A6FD14B9E45618BA3B4B8F941BCACFA1E79569613781AF36C` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api35-device-and-apk-facts.txt` | `A7250D295099C970B09E7952E93B1D769CC781888D98769C98A514AA939C76D9` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/r8-mapping-excerpt.txt` | `3C9F2D0C54520518DD3923F05CF5E7E0F930D643F93BD7C73979E44B0339758A` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api35-command.txt` | `1AB0C22DCBF696BA00BCE37A271BB761AD4B7E6FF9175C9713D062FEA60AEEDB` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api29-mi-a2-instrumentation-output.txt` | `A11AF3204E4214BDCFC8CE0D08E935B6AADBDAC72234CAD0E8B21546DFCC7409` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api29-attempt-device-and-apk-facts.txt` | `52AEA4BF410132913C97F59C985593EB803592826CBBD1A0896EBB30C825EF58` |
| `candidate-3b-t122-lookup-trace-r8-release-api35-20261123/api29-attempt-command.txt` | `EFE74EC2D989581CED5A36CEA05E2E4AC5854A6AEAB25BFCEFC24370444DD36C` |
