# T122 candidate evidence validation after CTAPHID owner probes

- Date: 2026-11-24
- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0`
- Candidate tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`
- Command: `tools/security/validate-feature-065-evidence.ps1 -RepositoryRoot <repository-root> -CandidateRevision 3b349c903db7fa495133d29e71d9ebc802980ef0`
- Result: 909 records; 0 real-record errors; 3,159 linked artifact hashes; 20/20 synthetic invalid examples rejected.

This structural validation followed the indexed CTAPHID request-owner failure, cancellation, queue-saturation and stale-generation probes. It verifies candidate identity declarations, linked artifact availability and digests, status/date/workload structure, and validator negative cases. It does not assess whether diagnostic claims are semantically correct, complete destination coverage, physical Bluetooth behavior, or independent reviewer judgments. T122 remains open.
