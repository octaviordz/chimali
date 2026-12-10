# Candidate 703dc5e1 clipboard process-termination supplement

This supplement is bound to candidate `703dc5e15aa780c0badae3d9ca947f819b348b07` / tree `d0b8bf74853fafe0738914872dfbd56e637161af` and its full API 35 capture `72820c5a-475c-4810-9cb7-56cc9161613a`. The audit APKs were rebuilt from a docs-only descendant checkout; every listed build/harness source file matches the candidate Git blob and SHA-256. APK binaries are not included; their byte counts and SHA-256 digests are recorded in `candidate-binding.json`.

## Observations

- Physical Xiaomi Mi A2, API 29, run `t168-703-api29-process-term-repeat-20261210`: the synthetic sensitive clip remained observable as `marker-match` after ordinary `am kill` and after the scheduled 30-second deadline. The independent observer then requested ownership-checked clearing and observed `absent`; cleanup succeeded.
- Android Test ATD, API 35, run `t168-703-api35-process-term-20261210`: same bounded result; the clip remained as `marker-match` with `sensitiveFlag=true` after ordinary `am kill` and the deadline, then the ownership-checked observer clear was verified absent. `device-identity.txt` confirms this was an emulator.
- An initial API 29 invocation `t168-703-api29-process-term-20261210` is retained under `attempts/`. It failed preflight because the audit packages were not yet installed; it did not publish a clip or terminate the target and is excluded from the successful cohort.

These results document the process-dependent limit of a scheduled cleanup attempt. They do not claim the app clears clipboard contents after process termination. This is synthetic audit-harness behavior, not an end-to-end test of the production `PasswordDetailScreen` / clipboard manager path. No real password or credential was copied. Both audit packages were removed after the test runs; a separate repeat install/uninstall receipt confirms they are absent now.

## Verification

Run `python -B verify-clipboard-process-termination.py --repository <candidate-checkout>`. `SHA256SUMS.txt` covers each file in this supplement except itself. The enclosing candidate packet manifest also covers these files.
