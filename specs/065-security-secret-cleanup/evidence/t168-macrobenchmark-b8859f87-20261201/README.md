# T168 Macrobenchmark Evidence — Candidate b8859f87

Run date: 2026-12-01 America/Mexico_City (the device report timestamps are 2026-12-02 UTC).

## Candidate and harness binding

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate Git tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Benchmark source: `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`, SHA-256 `B7BE8CB1FC9F1750A17EA08E5CE1A53EAB26428EAD0957062E9EC7C83C25F36F`
- App variant configuration: `app/build.gradle.kts`, SHA-256 `FE3060C492969A96EA0F162336A83D0E22A0A3739C755F80C61DB62C8C33A31A`
- Macrobenchmark module configuration: `macrobenchmark/build.gradle.kts`, SHA-256 `A50FB5D3AD04FBE007F43C290262397DD13AC482D323A2548ED78741C97D7FDC`
- Built app APK SHA-256: `737C15FC927283E30478F883179B706989CAEB0763B5258F83D1A7B56DD1D3AE`
- The app target is derived from `release`, non-debuggable, R8-minified, and isolated as `com.chimali.benchmark`; it is signed with the debug key. This is not production-signing evidence. The benchmark harness uses its separate debug-signed `com.chimali.macrobenchmark` package.
- Gradle 9.6.0, JetBrains JDK 21; task `:macrobenchmark:connectedBenchmarkAndroidTest`.

## Physical Mi A2 / API 29 result

The instrumentation test **passed** on the physical Xiaomi Mi A2 (`jasmine_sprout`), Android 10 / API 29, build `QKQ1.190910.002`, with `CompilationMode.Ignore()` (`run-from-apk`). It ran one benchmark test with five measured iterations. The harness seeded only synthetic vault credentials (`Benchmark Credential 00` through `11` and synthetic-only passwords), confirmed list visibility and scrolling, and its `@After` cleanup cleared only the isolated benchmark app data.

Measured summary from `api29-benchmark-data.json`:

- Frame count: min 146, median 157, max 193.
- `frameDurationCpuMs`: P50 9.911 ms, P90 22.853 ms, P95 26.575 ms, P99 250.216 ms.
- The XML reports 1 test, 0 failures, 0 errors, 0 skipped, 180.491 seconds. `api29-test-exit-code.txt` is `0`.

These are observations from one API 29 device/run, not a cross-device performance guarantee or a release threshold. The high P99 is retained as measured; this task establishes that the benchmark produces valid metrics on this device, not that performance meets an unstated target.

## Android 15 ATD result

A corresponding run on the Android 15 API 35 AOSP ATD emulator **failed**. The result XML and exit code (`1`) are retained. The test fails while parsing frame timing because the Perfetto trace contains no expected/actual frame slices (`Observed no expect/actual slices in trace`). Gradle also reported it could not pull the generated trace to its output folder (`Not a directory`); no valid API 35 metrics or trace were retained. This result is not a benchmark pass. It leaves API 35 measurement unavailable and requires investigation or a supported physical device before claiming API 35 coverage.

## Cleanup and limits

Both benchmark packages were absent from their respective devices after the runs. The benchmark's synthetic data was confined to the isolated app package and cleared by the test cleanup. No production signing, real credential data, storage/Keystore erasure, clipboard, HID, or release-readiness claim follows from these measurements.

The API 29 pass and API 35 failure are implementation-authored supplemental evidence produced after the independent review. They do not alter the reviewer-owned 347-row response or overall `Pending` disposition. The reviewer should reassess this evidence before any T168 closure.
