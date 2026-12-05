# T168 Candidate `e3ea020` Credential-List Macrobenchmark — API 29

## Candidate and device

- Candidate commit: `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- Candidate tree: `53b4aa7e157181780fe75cd285e9dd16c8838448`
- Benchmark source: `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`
- Benchmark source SHA-256 (candidate inventory): `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f`
- Physical device: Xiaomi Mi A2 / Android 10 / API 29 / ADB serial `2ac6876`
- Isolated target package: `com.chimali.benchmark`

## Run result

The exact-candidate `:macrobenchmark:connectedBenchmarkAndroidTest` run passed **1 test, 0 failures, 0 errors, 0 skips**. `CredentialListScrollBenchmark.scrollCredentialList` completed five measured iterations. The test asserts that synthetic credential rows are visible, scrolls down and back, and its `@After` teardown checks that `pm clear com.chimali.benchmark` returns `Success`. A post-run package check found `com.chimali.benchmark` absent.

The candidate-generated target APK SHA-256 was `88ac2a551a75f6277b9d64774ddde928a6b7e33e1ae9c67aa45e9249b25d634b`; the benchmark test APK SHA-256 was `737c15fc927283e30478f883179b706989caeb0763b5258f83d1a7b56dd1d3ae`. The XML report SHA-256 is `4f969bea6df6b6fa3d9c18b1cf48a872101b88c95516b7d8aa76159f02b92139`; the benchmark metrics JSON SHA-256 is `250ac531a483cf0dd693df8ed8827d0bac0859ae9d4a691b73dd5d3296be5b28`.

Observed results across the five iterations:

- `frameCount`: `[187, 190, 142, 159, 157]`; median `159`.
- `frameDurationCpuMs`: P50 `9.182969 ms`, P90 `19.9894168 ms`, P95 `24.9334589 ms`, P99 `255.1035602 ms`.
- Five corresponding Perfetto traces are retained beside this README and listed in `SHA256SUMS.txt`.

The API 29 benchmark uses `CompilationMode.Ignore()` (reported by AndroidX as `run-from-apk`). The APK is debug-key signed, the target is a release-derived benchmark variant, and the test uses only synthetic benchmark entries. This is a single-device functional/performance observation with no agreed performance acceptance threshold; it does not establish production signing/R8, renderer/IME erasure, general cross-device performance, or a security cleanup outcome.

## Setup deviation disclosed

The first invocation failed before the benchmark workload because `com.chimali.benchmark` was not installed; the transient report showed `NameNotFoundException` and failed in 0.262 seconds. The task did not produce benchmark iterations. After confirming the APK's application ID and SHA-256, the candidate-generated APK was installed explicitly with `adb -s 2ac6876 install -r app/build/outputs/apk/benchmark/app-benchmark.apk`. The same Gradle test command then passed. The first transient report was overwritten by the successful rerun and is not included here. The manual target install is part of the run provenance and is not concealed as ordinary Gradle installation behavior.

Successful command, run from a clean detached worktree at the exact candidate commit:

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew.bat -q --no-configuration-cache :macrobenchmark:connectedBenchmarkAndroidTest --console=plain
```

## Artifact inventory

This bundle contains the passing Android test XML, AndroidX benchmark metrics JSON, and five Perfetto traces. It omits the raw logcat, which includes unrelated system output. The SHA-256 manifest binds every retained file except itself.

## Effect on T168 review

This exact-e3 run replaces the previous statement that no e3 macrobenchmark execution was retained. It does not change the completed 348-row reviewer CSV or assign a disposition. The independent reviewer should reassess `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` against this run and the corrected inventory path in the separate review-follow-up packet. T168 remains open.
