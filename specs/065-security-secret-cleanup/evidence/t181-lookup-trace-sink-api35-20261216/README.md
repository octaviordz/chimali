# T181 lookup trace sink — API 35 synthetic run

## Scope

This supplement provides a candidate-bound, synthetic API 35 runtime observation for `U-FIDO-LOOKUP-TRACE-SINK-001`. It asks whether `AndroidLookupTraceEventSink` emits only the documented correlation/event fields for the exercised settings-lookup path and whether coroutine resume/suspend events are paired through a real traced run.

## Candidate and inputs

- Repository: `Chimali` worktree `D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6`.
- Production code commit/tree: `b557e3fb77d94e067648b0b6f5aa756ca71a7229` / `78e59f6867df76c68f38dca2b4c0459b5277ba8e`.
- The sink, coroutine context/lifecycle, `PerformanceTrace`, and module build configuration are tracked at that commit and copied under `inputs/`; their Git blobs and SHA-256 values are listed in `source-bindings.csv`.
- `LookupTraceSinkPrivacyDeviceTest.kt` was an **untracked test input** when the APK was assembled. Its complete bytes are included under `inputs/`, SHA-256 `b57911fbba2f2ff782db815681321f11f459faa5a661bc7230466dbb76b05370`. It has no Git blob at the candidate commit. The packet does not describe this as a clean-checkout or committed-test run.
- Test APK SHA-256: `ed79817d9bd504850eaf15ce3d40677aff3b764a0e69fcc63b667c49e6375146` (163,254,496 bytes). The installed APK hash was queried from the device and matched the local APK. The APK is not bundled to limit transfer size; its digest, build command and complete test source are retained.

## Device and run

- Device: Android Test ATD emulator `emulator-5554`, Android 15 / API 35, x86_64, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`.
- Perfetto v46.0 used a 120-second `linux.ftrace` config with the isolated test package in `atrace_apps`. Trace was started with `--background-wait`; the test did not reach its tracing gate until tracing was active.
- The instrumented case `LookupTraceSinkPrivacyDeviceTest#lookupSectionEmitsSinkEventsWithCorrelationFieldsOnly` completed `OK (1 test)`, status code 0. The run is preserved in `instrumentation-run.txt`.
- The filtered `ChimaliT062` logcat has one `lookup_mapping`, four `coroutine_resume`, four `coroutine_suspend`, and one `lookup_terminal` record, all for synthetic session `synthetic-sink-privacy-probe`, operation cookie `840199`, lookup cookie `1`; paired segments are marked `paired=true`. The exact output is `lookup-tag-logcat.txt`.
- Raw Perfetto trace is retained at `lookup-trace.pftrace` (3,887 bytes). The implementation agent did not decode the trace protobuf; the reviewer should inspect it if deciding whether it independently demonstrates the expected async trace slices.
- APK build used Gradle 9.6.0 direct distribution, JBR/Java runtime from the active environment, and `-Pf062OverheadExplore07TestApplicationId=com.chimali.fido2.traceprivacy.test`. `gradle-assemble-rerun-output.txt` records a forced successful rebuild with 122/122 tasks executed. The APK digest was unchanged from the earlier installed-and-tested build.

## Setup attempts and cleanup

An initial instrumentation attempt was assumption-skipped because Perfetto had not started. Two Perfetto launch forms then exposed emulator access restrictions for config/output files. These attempts are excluded from the successful-run count. The final successful run used streamed config input and the emulator's protected Perfetto trace directory. The test-only package, device-side config/log/trace files were removed after pulling evidence; ADB root was disabled. The emulator remains connected in normal ADB mode.

## Requested disposition and limits

Request a separate T181 row disposition and a separate T207 crosswalk/evidence disposition for `U-FIDO-LOOKUP-TRACE-SINK-001`. Do not infer a T188 disposition; the current T188 register has no matching row. The evidence is one synthetic test path on one API 35 emulator, with a test source not committed at the bound production candidate. It does not prove exhaustive logging safety, physical-device/OEM behavior, real credential ceremonies, heap/native/provider/OS memory handling, release R8/signing, production integration, or task/release closure. The raw trace has not yet been independently decoded.

## Verification

Run `python verify_packet.py --repository <Chimali checkout>` from this directory. The verifier checks the packet manifest, exact candidate source objects, test/source hashes, runtime transcript and event-field schema. `python -m unittest test_verify_packet.py` runs negative checks for malformed/extra log fields and missing event categories.
