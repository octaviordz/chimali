# Independent reviewer follow-up — API 35 macrobenchmark diagnostics

Candidate: `b8859f87c101eb07edc8a6412166fadab1ec0e35` / tree `21a4afea277fba8833bb51625c66d135eed7beea`.

Please review both diagnostic evidence folders and record a dated, candidate-bound addendum for `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001`:

1. Confirm the API 35 ATD trace is intact and that `com.chimali.benchmark` has zero associated expected/actual frame rows, while system timeline rows are present.
2. Assess the standard API 35 Google APIs emulator run as diagnostic only: the test passed and emitted target frame rows only after `androidx.benchmark.suppressErrors=EMULATOR` was set. State explicitly whether this changes any supported claim; no emulator performance claim should follow.
3. Re-check the prior reviewed macrobenchmark README APK identity: its `737c15fc...` “built app APK” digest equals the macrobenchmark instrumentation APK digest in this clean rebuild, while the target app APK is `379c39b6...`. The prior APK binary is not retained, so this is a possible attribution discrepancy requiring an explicit reviewer conclusion, not a silent historical edit.
4. Preserve the current row-level limited disposition unless the reviewed evidence supports a clearly bounded update. Preserve the original 347-row CSV and overall Pending disposition; do not infer integration or release readiness.

The original macrobenchmark packet/addendum remains unchanged. Supporting API 35 trace details and checksums are in this folder and its companion ATD/Google APIs evidence folders.
