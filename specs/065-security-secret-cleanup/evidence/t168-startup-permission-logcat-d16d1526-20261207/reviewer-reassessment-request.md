# Reviewer reassessment request — startup permission diagnostic

Please assess this exact-candidate supplement against the existing d16d1526 review response. Do not modify the original candidate packet, blank template, or completed response CSV. If your disposition changes, record it in a separate reviewer addendum bound to the same candidate and capture run.

## Identity

- Candidate commit/tree: `d16d1526bbbabce5454528f84f1b8f0891486e53` / `da06f9a54bc4324f91f1e1b666e79377bb2d4c39`
- Capture run: `3d40a43e-33b4-43fd-9bf4-a2c959488763`
- New evidence: `README.md`, `evidence-manifest.json`, `r8-retention-excerpt.txt`, and `reports/api29.xml` / `reports/api35.xml`; see `SHA256SUMS.txt` and run `verify-evidence.py`.

## Requested row-level reassessment

1. `U-APP-STARTUP-PERMISSION-LOG-001`: decide whether the existing source evidence plus this diagnosticRelease direct-sink run changes the prior `Unresolved` disposition. The test invokes the helper with a synthetic denied permission and checks the fixed Logcat message; it does **not** launch `MainActivity` or drive the permission-result callback. Retain any limitation needed for the untested Activity runtime path.
2. `U-APP-STARTUP-PERMISSION-LOG-INSTRUMENTED-TEST-001`: the previous `Accepted with limitations` row was supported by shrunkDebug/API 35. Decide whether API 29 and diagnosticRelease/API 29+35 materially change its scope or accepted limitations.
3. `U-APP-PROGUARD-STARTUP-LOG-047-001`: decide whether the R8 diagnosticRelease mapping excerpt and two passing tests support any narrow disposition for the startup-warning method. The R8 output is from a `devRelease`-signed diagnostic variant with a diagnostic-only keep seam; it is not production R8/signing evidence.

The target APK and instrumentation APK are identified by SHA-256 in `evidence-manifest.json`, but are not included. The raw Logcat transcript and synthetic permission marker were not retained. No production signing, production R8, startup ordering, OS process-death, OEM-wide, hosted integration, or secret-erasure claim is made here. T168 remains open unless separate evidence closes every remaining gate.
