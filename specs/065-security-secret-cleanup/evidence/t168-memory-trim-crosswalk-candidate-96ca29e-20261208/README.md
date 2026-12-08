# Memory-trim callback crosswalk — candidate `96ca29e`

This supplement maps `U-APP-SESSION-TRIM-001` to the exact candidate's existing host and Android instrumentation reports. It addresses the report-attribution gap in the 9972 review without changing that sealed response or asserting a new reviewer disposition.

## Candidate and capture

- Candidate commit/tree: `96ca29ef41305266b89f5d30eca7ce49aba21216` / `a28534d2786e05182d130a8e4c65bd189265c52a`.
- Capture: `273476c8-9b41-4fe1-bbd2-4c7230c772af`, from the trusted API 35 ATD capture at `D:\temp\t168-candidate-96ca29e-capture-20261208\273476c8-9b41-4fe1-bbd2-4c7230c772af`.
- Exact capture device: Android ATD, API 35, `emulator-5554`; variant `shrunkDebug`.
- The full capture manifest and the two JUnit reports are retained here. Four exact source files are included and bound to the candidate Git blobs.

## Evidence mapping

| Source / behavior | Exact-candidate result |
| --- | --- |
| `WalletSessionMemoryPressureTest` / `WalletSessionMemoryPressure.kt` | 3/3 host tests: the three severe levels clear before the GC hint; non-required levels are no-ops; and the GC hint runs even if session clearing throws. |
| `WalletSessionMemoryPressureCallbackTest` / `ChimaliApplication.onTrimMemory` | 1/1 instrumentation test: calls the production `Application` callback with each of the three severe levels and checks that the production `MasterSeedProvider` session generation advances. The test clears the session in `finally`. |
| `ChimaliApplication.onTrimMemory` / `WalletSessionMemoryPressure.handle` | Source path delegates the callback level, provider `clearSession`, and `System.gc` hint to the policy. |

The candidate 9972 completed response still marks the row `Unresolved` based on a zero matching-suite count in an earlier capture. This supplement supplies the candidate-specific report mapping for reviewer reassessment. The 9972 response remains unchanged.

## Limits

The instrumentation test invokes the callback directly; it does not demonstrate that Android delivered real memory pressure. The API 35 ATD result does not establish behavior on a physical device or other OEMs. These reports do not prove heap, ART/native/provider erasure, completion of canceled borrowers, production signing/R8 behavior, or release readiness. No reviewer disposition is asserted here.

## Verification

Run `python -B verify.py`. The verifier checks candidate commit/tree, source blob identity, manifest and JUnit hashes, the exact suite/case counts, device/variant binding, the still-unresolved prior row, and the six-interface candidate packet's comparison/baseline/removal checks. `SHA256SUMS.txt` covers every file in this supplement except itself.
