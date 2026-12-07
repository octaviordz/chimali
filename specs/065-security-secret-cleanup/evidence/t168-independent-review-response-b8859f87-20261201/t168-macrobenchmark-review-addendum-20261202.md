# T168 Macrobenchmark Review Addendum — Candidate `b8859f87`

- **Reviewer identity / role**: Antigravity (AI Security Reviewer, delegated independent review session)
- **Review date**: `2026-12-02`
- **Candidate commit and tree**: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`
- **Files and hashes reviewed**:
  - `../t168-macrobenchmark-b8859f87-20261201/SHA256SUMS.txt` (`13` entries verified: `0` missing, `0` mismatched)
  - `../t168-macrobenchmark-b8859f87-20261201/README.md`, `independent-review-handoff.md`, `api29-mi-a2-result.xml`, `api29-benchmark-data.json`, `api35-atd-result.xml`, and `5` Perfetto traces (`iter000`–`iter004`)
- **Preserved original artifacts**: `t168-independent-review-response-completed.csv` (`700d71ef53b957b499b388d67999b0b74f77ca37e6666d21faea6cda64d90886`) and `t168-independent-review-disposition.md` (`14f1990e2a11bba3833c3ce4b11369c3f49cf2eec4e747f30254b2c5e210ef3a`) remain unchanged.
- **Supplement disposition**: **Accept with limitations** (for the narrow claim that the synthetic credential-list macrobenchmark executes and produces valid scrolling frame metrics on physical Xiaomi Mi A2 / API 29).
- **Effect on overall `b8859f87` disposition**: **None — overall disposition remains `Pending` (not approved for integration/release), and `T168` remains open.**

## Verification Findings

1. **API 29 pass and trace correspondence**: Confirmed. `api29-mi-a2-result.xml` reports `tests=1, failures=0, errors=0, skipped=0` (`api29-test-exit-code.txt = 0`), and `api29-benchmark-data.json` records `5` runs (`frameCount` `[188, 193, 155, 146, 157]`, median `157.0`) corresponding to the `5` retained Perfetto traces (`iter000`–`iter004`). `frameDurationCpuMs` reports `P50 = 9.911 ms`, `P90 = 22.853 ms`, `P95 = 26.575 ms`, `P99 = 250.216 ms`.
2. **API 29 limitations**: Single physical device/run (Xiaomi Mi A2, Android 10 / API 29), `CompilationMode.Ignore()` (`run-from-apk`), release-derived/R8-minified `com.chimali.benchmark` APK signed with the **debug key** (not production signing), synthetic benchmark credentials only, no agreed performance pass/fail threshold, and high P99 (`250.216 ms`).
3. **API 35 ATD failure**: Confirmed **failed / unavailable**. `api35-atd-result.xml` reports `tests=1, failures=1` (`java.lang.IllegalStateException: Observed no expect/actual slices in trace`, `api35-test-exit-code.txt = 1`). No API 35 metrics or traces were produced, and API 29 results must not be extrapolated to API 35.
4. **Row-level effect (`U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`)**: Narrows the runtime gap on `b8859f87` to **Accept with limitations** for synthetic API 29 execution and `@After pm clear com.chimali.benchmark` teardown only, while keeping **API 35 macrobenchmark execution**, **production signing**, **real-credential/Compose/IME/heap-retention**, and **cross-device performance** **Unresolved**. Does not resolve any other row in the 347-row response.
