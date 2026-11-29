# API 29 trace-enabled lookup probe — profileable diagnostic variant — candidate 3b

## Candidate and method

- Frozen product candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Product sources `PerformanceTrace.kt` and `AndroidLookupTraceEventSink.kt` were unchanged from that candidate. The probe used the ordinary diagnosticRelease R8 mapping, without keep rules or product-source edits.
- The non-debuggable diagnosticRelease target was built with a temporary variant-only manifest overlay adding `<profileable android:shell="true" />`. This allowed API 29 shell tracing for this probe; it is not the frozen product manifest. Android documents that `android.os.Trace` profiling works for apps that are debuggable or profileable on API 29/30 ([profileable manifest element](https://developer.android.com/guide/topics/manifest/profileable-element); [Trace API](https://developer.android.com/reference/androidx/tracing/Trace)).
- Test target APK SHA-256: `5D9ADDB7C7843E4C8B1FE2070F0E30852BEC13FB4937E685C53922C3F2C83402`. AndroidTest APK SHA-256: `EB67D5B78AC4A9A24BF856C880A9BB3933E523FAB7277116E888BBECE615F3A4`. R8 mapping SHA-256: `C0DE6C2F56621A47868DAA248592D056BEFC95AF33E1F07551D306AAE804F9FB`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, build fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.

## Result

With `atrace --async_start -b 4096 -a com.chimali.diagnosticrelease sched` active, instrumentation asserted the target was non-debuggable, API 29, and `Trace.isEnabled()` true before and after the mapped section. The R8-mapped production `PerformanceTrace.section("Fido2.Registration.SettingsLookup", ...)` returned its synthetic value and emitted four configured private-file events in order: mapping accepted, coroutine resume paired, coroutine suspend paired, and terminal returned/valid/complete. The test found zero matching session records in target process Logcat and asserted that `password=`, `seed=`, and `SEC065_SECRET_` markers were absent. One instrumentation case passed.

The exact instrumentation output is `api29-instrumentation-output.txt`; `probe-source.kt`, the temporary manifest overlay, target/test/mapping hashes and commands are retained alongside it. System tracing was stopped after the test; `debug.atrace.tags.enableflags` returned to `0`. The temporary diagnostic packages and APKs were removed after capture; no log buffers were cleared.

## Limits

This exercises the trace-enabled branch on API 29 only when the diagnostic target is shell-profileable. The earlier exact non-profileable diagnosticRelease target still takes the disabled branch on API 29. This evidence does not transfer the temporary profileable manifest setting to the frozen product, establish production signing or ordinary package reachability, or close release rotation/fallback and other OEM behavior. It resolves the API 29 enabled-branch evidence gap for this mapped diagnostic configuration; T122 remains open.
