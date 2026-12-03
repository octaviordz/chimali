# T168 candidate-bound credential-list macrobenchmark — API 29

Date: 2026-12-01

## Result

The exact reviewed candidate was checked out detached and clean. `:macrobenchmark:connectedBenchmarkAndroidTest` completed successfully on the physical Xiaomi Mi A2/API 29: **1 test, 0 failures, 0 errors, 0 skips**. `CredentialListScrollBenchmark.scrollCredentialList` completed five measured iterations. Its `@After` teardown checks that `pm clear com.chimali.benchmark` returns `Success`; the passing test confirms that cleanup assertion succeeded. Gradle removed the benchmark and test packages after execution, and Package Manager showed neither package installed afterward.

The benchmark JSON reports `frameCount` min/median/max 137/174/195 and `frameDurationCpuMs` P50/P90/P95/P99 9.26/17.96/24.76/249.33 ms. These are device-specific observations, not a performance acceptance threshold. Perfetto traces were produced during the run but not retained in this source-control evidence packet.

## Candidate and device identity

- Candidate commit: `15473c612ff89c472805f945170854afad6d0bc3`.
- Candidate tree: `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`.
- Candidate worktree status before/after the build: clean.
- Device: Xiaomi Mi A2, API 29, serial `2ac6876`.
- Fingerprint: `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.
- App APK SHA-256: `4810c251cf5d2356b4123f1c7b22968b71d2163c6cd053d30e165a3b88865b0c`.
- Macrobenchmark APK SHA-256: `737c15fc927283e30478f883179b706989caeb0763b5258f83d1a7b56dd1d3ae`.
- Benchmark source SHA-256: `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f`.
- Benchmark Gradle configuration SHA-256: `a50fb5d3ad04fbe007f43c290262397dd13ac482d323a2548ed78741c97d7fdc`.
- Command: `gradlew.bat --no-configuration-cache :macrobenchmark:connectedBenchmarkAndroidTest --console=plain`, with `ANDROID_SERIAL=2ac6876`.

## Retained artifacts and limits

- `TEST-Mi-A2-API29.xml` records the passing test and device serial.
- `test-result-exit-code.txt` records zero.
- `benchmarkData.json` retains the device context and five-run metrics.
- `benchmark-summary.txt` retains the summary and method-tracing limitation note.
- SHA-256 values are in `SHA256SUMS.txt`.

The benchmark uses the isolated synthetic package `com.chimali.benchmark` and no real credentials. This validates candidate-bound benchmark behavior and test-data teardown only. It does not prove secret erasure or change the original candidate review disposition. Candidate `15473c6` remains **Do not approve** with 343 rows unresolved; T168 remains open.