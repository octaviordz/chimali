# T122 evidence validation after Bluetooth HID observer diagnostics probe

- Date: 2026-11-24.
- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Command: `tools/security/validate-feature-065-evidence.ps1 -RepositoryRoot <repository-root> -CandidateRevision 3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Result after indexing the observer-state/pre-warm probe, refreshing the semantic-review/disposition hashes, and retaining the direct-sink reconciliation: 920 records; 0 real-record errors; 3,200 linked artifact hashes; 20/20 synthetic invalid examples rejected.

This checks index structure, candidate identity, linked artifact digests, and validator negative cases only. It does not establish independent semantic acceptance, complete runtime/destination coverage, or T122 completion.
