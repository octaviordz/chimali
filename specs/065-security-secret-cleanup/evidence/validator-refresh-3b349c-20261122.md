# Candidate and historical validator refresh — 2026-11-22

**Validated candidate identity:** `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.

The refreshed evidence index contains 637 records. The current validator worktree SHA-256 is `6c61f4c042764e9f5eb2c6e97452b2860c3b0ba2e3d69556e31ad1cde4b8552a`. This validator includes the T157/T158 ambiguous-purpose fix made after the frozen candidate; the working tree is therefore not asserted to equal candidate 3b. These runs are diagnostic refreshes, not release acceptance.

## Candidate mode

- Invocation: `pwsh -NoProfile -File tools/security/validate-feature-065-evidence.ps1 -CandidateRevision 3b349c903db7fa495133d29e71d9ebc802980ef0 -ReportRelativePath specs/065-security-secret-cleanup/evidence/candidate-validation-3b349c-20261122.md`.
- Output: 637 records; zero real-record errors; 1,557 linked artifact hashes; 19/19 synthetic invalid examples rejected. The candidate-bound records continue to distinguish scoped Passed claims from Unverified reconciliation, preflight and output work; this structural result does not mean T121, T122 or T123 is complete.
- Report: `candidate-validation-3b349c-20261122.md`.

## Historical mode

- Invocation: `pwsh -NoProfile -File tools/security/validate-feature-065-evidence.ps1 -ReportRelativePath specs/065-security-secret-cleanup/evidence/historical-validation-3b349c-20261122.md`.
- Output: 637 records; 214 real-record errors; 1,557 linked artifact hashes; 19/19 synthetic invalid examples rejected.
- The historical findings include 169 row findings for unavailable FIDO host-test XMLs and 45 other retained findings, including legacy controller records with unknown physical/simulated provenance, stale digests, and historical rows pinned to an older source-inventory digest. Compared with the previous 46-error refresh, the current main-worktree test-result directory now contains only one XML; a mis-targeted Gradle rerun in that worktree appears to have replaced previously untracked result files. I did not substitute similarly named reports from other worktrees because their expected digests and run identity were not verified. The separately unavailable historical FIDO XML retains its original expected SHA-256 `a4bbad580da6f86e04590e02e501796a931f32f1834a438eda09b4f3bbbab161`; its index status remains Unverified.
- Report: `historical-validation-3b349c-20261122.md`.

## Disposition

Both modes were refreshed after recording the candidate-bound host rerun, bounded T121 clipboard/Vault owner outcome matrix, isolated Moto T122 probes, and incomplete T123 coverage preflight. Candidate mode passes structural checks for its scoped claims; it does not certify the overall candidate or release. Historical mode remains non-passing and now includes the unavailable main-worktree XML artifacts described above. The reviewer accepted the candidate-specific handoff with limitations; the later T122 APK/device output probes are outside that reviewed packet. T121/T122/T123 and overall release acceptance remain open.
