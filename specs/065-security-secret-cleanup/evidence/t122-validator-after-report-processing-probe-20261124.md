# T122 evidence validation after Bluetooth HID report-processing probe

- Date: 2026-11-24.
- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Command: `tools/security/validate-feature-065-evidence.ps1 -RepositoryRoot <repository-root> -CandidateRevision 3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Result after indexing the synthetic CTAPHID_CANCEL report-processing probe and refreshing the transport semantic review and disposition digests: 922 records; 0 real-record errors; 3,207 linked artifact hashes; 20/20 synthetic invalid examples rejected.

This verifies structure, candidate declarations, linked artifact digests and validator negative cases only. It does not establish independent semantic acceptance, complete report-branch coverage, real Bluetooth behavior, or T122 completion.
