# API 35 standard-emulator macrobenchmark diagnostic — frozen candidate `b8859f87`

Date: 2026-12-02

## Candidate and artifact identities

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Benchmark test source SHA-256: `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f` (`macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`).
- App variant configuration SHA-256: `fe3060c492969a96ea0f162336a83d0e22a0a3739c755f80c61db62c8c33a31a` (`app/build.gradle.kts`).
- Macrobenchmark module configuration SHA-256: `a50fb5d3ad04fbe007f43c290262397dd13ac482d323a2548ed78741c97d7fdc` (`macrobenchmark/build.gradle.kts`).
- Clean detached checkout; no candidate source edits. The API 35 target APK built as `app/build/outputs/apk/benchmark/app-benchmark.apk`, SHA-256 `379c39b6d46525f8f6611515bea9ea534c2e2abaa527c6501207bd9140696e98`.
- Macrobenchmark instrumentation APK `macrobenchmark/build/outputs/apk/benchmark/macrobenchmark-benchmark.apk`, SHA-256 `737c15fc927283e30478f883179b706989caeb0763b5258f83d1a7b56dd1d3ae`.

## Run and diagnostic result

- Device: Android 15/API 35 standard Google APIs emulator, `sdk_gphone64_x86_64`, fingerprint `google/sdk_gphone64_x86_64/emu64xa:15/AE3A.240806.043/12960925:userdebug/dev-keys`.
- The unmodified benchmark command is rejected by AndroidX Benchmark's `EMULATOR` validity guard. For this diagnostic only, the test runner used `androidx.benchmark.suppressErrors=EMULATOR`. The warning is retained in `api35-googleapis-emulator-warning.txt`; AndroidX explicitly says emulator benchmark improvements may not carry over to real devices and that suppressing the guard compromises accuracy.
- With that guard suppressed, the synthetic scroll test passed 1/1 (0 failures/errors/skips) and produced five traces and a metrics JSON. The exact invocation and full Gradle transcript are retained. `@After` cleared only `com.chimali.benchmark`; neither benchmark package remained installed afterward.
- Diagnostic JSON: frame counts `[154, 111, 119, 124, 109]`, median `119`; `frameDurationCpuMs` P50 `5.633382 ms`, P90 `32.0686324 ms`, P95 `33.7684584 ms`, P99 `72.0262816 ms`. These are deliberately **not valid performance results** because the emulator guard was suppressed.
- Trace Processor found 157 actual and 154 expected frame-timeline rows associated with `com.chimali.benchmark` in iter000. This supports only that the standard emulator generated target-app frame slices for the diagnostic run.

## Scope and limits

This result demonstrates that the benchmark fixture and FrameTimingMetric pipeline can execute on a standard API 35 emulator when the tool's emulator rejection is suppressed. It is diagnostic only and cannot be used to claim API 35 performance, a valid device benchmark, production signing, or cross-device behavior. It does not change the prior API 35 ATD failure or the reviewer's API 29-only limited performance disposition. See `../t168-macrobenchmark-api35-atd-b8859f87-20261202/` for the repeated ATD failure and trace analysis.

## Potential prior APK binding discrepancy

The earlier reviewed macrobenchmark README records `737c15fc...` as the built app APK hash. In this clean rebuild, that hash belongs to the **macrobenchmark instrumentation APK**, while the target app APK hash is `379c39b6...`. The earlier target APK binary is not retained, so this run cannot prove whether the older hash was a transposition or a distinct APK build. Have the reviewer re-check the old target-versus-harness hash binding before relying on it; do not silently rewrite the reviewed historical packet.

T168 remains open. The original 347-row response CSV and overall Pending disposition are unchanged.
