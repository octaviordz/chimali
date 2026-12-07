# API 35 ATD macrobenchmark trace diagnosis — frozen candidate `b8859f87`

Date: 2026-12-02

- Candidate commit/tree: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / `21a4afea277fba8833bb51625c66d135eed7beea`.
- Test source/configuration hashes match the standard-emulator diagnostic in `../t168-macrobenchmark-api35-googleapis-b8859f87-20261202/README.md`.
- Device: Android 15/API 35 AOSP ATD x86_64 (`emulator-5554`). Clean short-path checkout `C:\t168` prevented the earlier 277-character Windows output path issue; the trace was successfully pulled.
- Filtered benchmark test result: 1 test, 1 failure, 0 errors/skips; `FrameTimingQuery` reports `Observed no expect/actual slices in trace`.
- Retained trace SHA-256: see `SHA256SUMS.txt`. It is a real, parseable 2.31 MB Perfetto capture, not a missing artifact.
- Trace Processor counts: 215 total actual frame-timeline rows and 140 expected rows. The `com.chimali.benchmark` process is present in the trace but has 0 associated actual rows and 0 expected rows. The captured timeline rows belong to SurfaceFlinger/system_server surfaces, including the Android permission controller; no target-app frame slices appear.
- The isolated benchmark target data was cleared by the test's `@After`. The test packages were absent after completion.

## Interpretation

The output-folder path issue was eliminated by using the short checkout and is not the remaining failure. On this ATD image, the target process runs but the trace contains no target-associated expected/actual frame slices, so FrameTimingMetric cannot compute a valid result. This trace does not prove whether the limitation lies in the ATD image, its graphics stack, or another configuration detail. A standard API 35 Google APIs emulator captures target-app frame slices under the diagnostic-only suppression described in the companion README; that comparison still cannot be used as performance evidence because AndroidX rejects emulator benchmarking by default.

The API 35 ATD run remains **failed/unavailable** for valid performance measurement. No result is extrapolated from API 29 or from the suppressed standard-emulator diagnostic. The reviewer’s prior API 29-only limited disposition and the overall Pending status remain unchanged until reassessed.
