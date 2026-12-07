# Independent Review Handoff — T168 Macrobenchmark Supplement

## Candidate under review

- Commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Git tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Supplement: this folder's `README.md`, API 29/API 35 test reports, API 29 benchmark data, and five Perfetto traces. Verify the files against `SHA256SUMS.txt` before review.

## Review request

Please independently assess whether this evidence accurately supports the narrow claim that the candidate's synthetic credential-list macrobenchmark produces valid scrolling frame metrics on the physical Mi A2/API 29. Specifically:

1. Confirm the API 29 XML records one test with zero failures and the metrics correspond to the five trace artifacts.
2. Assess the API 29 limitations: Android 10/API 29 only, one physical device/run, `CompilationMode.Ignore()` (`run-from-apk`), benchmark app release-derived and R8-minified but debug-signed, synthetic data only, no agreed performance pass/fail threshold, and measured P99 frame duration of 250.216 ms.
3. Confirm the Android 15/API 35 ATD run is failed/unavailable for measurement because the trace has no expected/actual frame slices; do not treat it as a pass or extrapolate API 29 results to API 35.
4. State whether this supplemental evidence resolves, narrows, or leaves open any specific item in the 347-row candidate response. Identify each affected row by ID if applicable. The original reviewer CSV and disposition are intentionally unchanged.
5. Provide a disposition for this supplement (`Accept`, `Accept with limitations`, `Reject`, or `Unverified`) with rationale and remaining limits. This supplement alone must not be taken as T168 closure or release approval.

## Scope and provenance limits

The run used only synthetic benchmark credentials in the isolated `com.chimali.benchmark` package; the benchmark's cleanup clears only that package's app data. The API 29 app APK SHA-256 is `737C15FC927283E30478F883179B706989CAEB0763B5258F83D1A7B56DD1D3AE`. Benchmark source and both Gradle configuration hashes are recorded in `README.md`. The evidence is implementation-authored and was produced after the earlier independent review. It is not independent evidence of production signing, release readiness, real credential deletion, storage/Keystore erasure, clipboard behavior, HID behavior, or API 35 performance.

Please record your response in a dated, candidate-bound addendum without modifying the original 347-row response CSV, original reviewer disposition, or historical packet files. Include reviewer identity/role, review date, candidate commit/tree, files and hashes reviewed, row-level effects if any, accepted limitations, and overall supplement disposition.
