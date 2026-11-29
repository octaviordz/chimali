# T122 evidence validation after Bluetooth HID connectDevice exception probes

- Date: 2026-11-24.
- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Command: `tools/security/validate-feature-065-evidence.ps1 -RepositoryRoot <repository-root> -CandidateRevision 3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Result after indexing synthetic `connectDevice()` permission, `IllegalStateException`, `IllegalArgumentException`, and `CancellationException` probes and refreshing disposition digests: 917 records; 0 real-record errors; 3,192 linked artifact hashes; 20/20 synthetic invalid examples rejected.

This structural validation confirms index structure, candidate declarations, linked artifact availability/digests, and validator negative cases. It does not assess semantic correctness, downstream exposure of returned exception causes or the observed cancellation-to-failure conversion, complete runtime/destination coverage, actual Bluetooth behavior, or independent review. T122 remains open.
