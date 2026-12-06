# T168 candidate 01b1d8a — credential-list macrobenchmark

## Result

The candidate-source benchmark `CredentialListScrollBenchmark.scrollCredentialList` passed on the physical Xiaomi Mi A2 (Android 10 / API 29). The JUnit report records 1 test, 0 failures, 0 errors, and 0 skips. It performed five cold-start scrolling iterations against the isolated `com.chimali.benchmark` app, with 12 synthetic password entries.

Observed metrics:

- Frame counts: `187, 181, 156, 152, 157` (median `157`; range `152–187`).
- `frameDurationCpuMs`: P50 `8.917`, P90 `17.700`, P95 `25.846`, P99 `252.784`.
- Five Perfetto traces and the complete benchmark metrics JSON are retained with this packet.

There is no agreed performance threshold, so these measurements are descriptive and do not establish a performance pass. The benchmark only confirms that the synthetic credential list was displayed, scrolled, and returned to its starting region. The API 35 AOSP ATD attempt is retained below as a failure: `FrameTimingMetric` reported `Observed no expect/actual slices in trace`; Gradle also failed to retrieve the iteration trace. No API 35 metrics or trace were produced. This does not establish an application performance or security failure. The benchmark does not establish production credential rendering safety, Compose/IME/heap retention, OEM-wide behavior, or production signing. The benchmark target is release-derived and R8-processed, but debug-signed under the separate `.benchmark` package.

## Identity, isolation, and cleanup

- Assessed candidate commit/tree: `01b1d8ac76f4be3e93498b2fcd1b8f995861d1ca` / `5e9342d1a4030efc643a985853cf1d85e5bce902`.
- Execution checkout: `578688edc82e5b4427ee1fe6ffbf889bd6743a02`. The diff from the candidate contains only `specs/` paths; the benchmark, application, and build sources match the candidate.
- Device: Xiaomi Mi A2, serial `2ac6876`, Android 10 / API 29.
- The `@After` teardown calls `pm clear` only for `com.chimali.benchmark` and checks that exact package name before doing so. After the run, both `com.chimali.benchmark` and `com.chimali.macrobenchmark` were absent from the device package list.
- App APK SHA-256: `d15b068d6ba6349068c8fabcf803202f985b09618f5ec1408b02a505ad6d03fd` (62,875,980 bytes). Macrobenchmark APK SHA-256: `54c214483e21ea04e61a6fb548c321c0af87d5defd83b13f0da4d6b7d364cbf5` (55,331,899 bytes). APKs are not copied into this packet; the source and output identities are recorded for traceability.
- Command: `.\gradlew.bat :macrobenchmark:connectedBenchmarkAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.macrobenchmark.CredentialListScrollBenchmark' --no-configuration-cache --console=plain`, with `ANDROID_SERIAL=2ac6876`. Gradle exited 0 and reported `BUILD SUCCESSFUL`.

## API 35 attempt

The same test was run on AOSP ATD / Android 15 / API 35 (`emulator-5554`) with `CompilationMode.DEFAULT`. Its JUnit report records 1 failure, 0 errors, and 0 skips. `FrameTimingMetric` threw `IllegalStateException: Observed no expect/actual slices in trace`. The report, exit code, metric error note, and run summary are retained as `api35-atd-*`. Gradle then could not pull the iteration-000 trace (`adb: cannot create ...: Not a directory`); no API 35 trace or metrics were retained. The isolated target and instrumentation packages were absent after the run. Treat API 35 benchmark execution as failed/unavailable, not as a performance result.

The Perfetto traces contain only the synthetic benchmark interaction and system trace metadata. They are ordinary Git artifacts, matching the repository's existing retained macrobenchmark traces; no Git LFS rule applies to `.perfetto-trace` files.

## Reviewer disposition

This supplement supports candidate-bound execution of the relocated benchmark source. It does not change the independent review response. `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` remains `Unresolved` pending reviewer reassessment, especially for renderer retention and the row's source relocation. T168 remains open.

## Verification

Run `py -3 verify-macrobenchmark-evidence.py` from this directory. It checks the candidate tree, execution-source identity, source hashes, JUnit result, metric values, all retained trace and report digests, post-run cleanup record, and unchanged reviewer disposition. `SHA256SUMS.txt` hashes all packet files except itself.
