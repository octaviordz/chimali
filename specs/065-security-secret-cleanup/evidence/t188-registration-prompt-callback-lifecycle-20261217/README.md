# T241 — Registration prompt callback lifecycle review packet

This packet requests an independent, candidate-specific review of the registration prompt callback ownership change.

- Candidate commit: `28333ff9f72fa0e5cb839a1de6109ad767693555`
- Candidate tree: `95b9fc11ba797cc69f66d5317f2ec7223230533f`
- Parent: `437352f6b99408f3aed3d9c5258127a096e7502a`
- Security row: `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`
- Scope: source lifecycle behavior and the compiled fake-launcher Android device-test source.

The prior f5 review left this row Unresolved because it had no exact-candidate delayed-callback test. This packet adds an internal Android prompt launcher/session seam and a device test that delivers a late success for a cancelled prompt after a replacement prompt has started. The test verifies the old prompt ID is forwarded, the replacement remains uncancelled, and screen disposal cancels the replacement session.

## Validation

- `:feature:fido2:compileAndroidDeviceTest` passed against this exact commit after the commit was created. Gradle 9.6.0, 47 tasks (16 executed, 31 up-to-date), JDK 25 Gradle daemon, installed JBR 21 project toolchain. See `compile-device-test.log`.
- Repository local CI and pre-commit checks passed, including KtLint, Detekt, release Lint, manifest policy checks, compile-all checks, and Android host tests.
- The focused Android device test was **not run**. The approved API 35 AVD cannot create its C: snapshot lock (Windows error 5), and ADB had no available physical or virtual devices on the checked ports. See `device-execution-status.md`.

No runtime pass, platform biometric ceremony, production R8/signing, hosted integration, release, or broader T181/T188 closure is claimed. The row and T241 remain open until exact-candidate device execution and independent review are complete.

## Contents

- `reviewer-instructions.md` — requested decisions and steps.
- `review-response-template.csv` — one-row response template.
- `candidate-sources/` — exact source snapshots from the candidate.
- `candidate-source-manifest.json` — repository paths and Git blob IDs.
- `compile-device-test.log` — focused compile transcript.
- `device-execution-status.md` — exact emulator/ADB blocker and test status.
- `prior-row-context.md` — relevant f5 review finding and scope.
- `verify_packet.py` — candidate, source, manifest, log and archive checks.
- `SHA256SUMS.txt` — packet file digest manifest.
