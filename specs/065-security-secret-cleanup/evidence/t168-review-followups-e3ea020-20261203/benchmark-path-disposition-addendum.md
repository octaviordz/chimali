# T168 Reviewer Addendum — e3 Credential-List Benchmark Evidence

- **Date:** 2026-12-05
- **Candidate:** `e3ea020ad9e2610af0a0d21e9754615f0ec18751`
- **Candidate tree:** `53b4aa7e157181780fe75cd285e9dd16c8838448`
- **Candidate inventory:** `evidence/t168-candidate-e3ea020-20261203/t168-candidate-source-inventory-e3ea020.json`, SHA-256 `2b2579a14f4ab943b0f891a93dca884739966d95e48809676fb3c4a686ef6ba7`
- **Earlier path crosswalk:** `inventory-path-reconciliation.md`, SHA-256 to be recorded in this folder's manifest.
- **Exact-e3 benchmark evidence:** `evidence/t168-macrobenchmark-e3ea020-20261205/README.md`, SHA-256 `7f6c8e9e45d6455e6ff5b39d5e5cc7639092322c048b00366276e60fc5fec7fd`; bundle manifest SHA-256 `3ec9070bc1332c6b2d7f6c6a4c9ba5e27e0c259b8ca9c8dfa85240176ac00cd2`.

## Candidate path and result

The earlier e3 candidate review response described `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` as `RemovedFromCandidate` because the historical path no longer existed and no exact-e3 benchmark run was retained. The candidate-bound e3 inventory maps the usage to `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` and records the relation as **moved to the isolated macrobenchmark module**, with source SHA-256 `b7be8cb1fc9f1750a17ea08e5ce1a53eab26428ead0957062e9ec7c83c25f36f`.

The missing exact-e3 execution has now been performed on the physical Mi A2/API 29. The Android test report records 1 test, 0 failures, 0 errors, 0 skips, and five measured iterations. Frame-count observations were `[187, 190, 142, 159, 157]`, median 159. The five Perfetto traces, metrics JSON and XML are retained and hash-listed in the benchmark bundle. An initial attempt failed before workload execution because the isolated target APK was not installed; the exact candidate-built APK was then installed explicitly, and the subsequent run passed. This setup deviation and the debug-key/one-device/no-threshold limits are documented in the bundle README.

## Reviewer request

Please reassess only `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` using the candidate inventory and exact-e3 run. Correct the path disposition to reflect the candidate inventory's move, and independently state what, if anything, the API 29 run supports. Consider the single physical device, `CompilationMode.Ignore()` / `run-from-apk`, debug-key signing, absent performance threshold, and lack of renderer/IME/heap retention evidence. Do not change the completed 348-row CSV or original reviewer artifacts; record any revised disposition in a separate dated response bound to this addendum and its evidence hashes. No reviewer outcome is prescribed here.

## T168 state

The new run supplies an exact-candidate benchmark execution artifact, not an independent security acceptance. The original review remains 16 `Accepted with limitations`, 332 `Unresolved`, and overall `Pending`. Other inventory corrections for the HMAC replacement rows, as well as production R8/signing, hosted integration, clipboard process-death behavior, CTAP2/HID and memory/provider/storage gaps remain open. **T168 remains open.**
