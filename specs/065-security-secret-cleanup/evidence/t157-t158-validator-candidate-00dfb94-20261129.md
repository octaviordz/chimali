# T157/T158 Validator Verification — Candidate 00dfb94

- Date: 2026-11-29
- Candidate commit: `00dfb94b8cbf41214b93302b99f5924e2cc34a38` / tree `1ff8840a2709104eae2eb42a68e91d25304881c3`.
- Validator source from the candidate Git object SHA-256: `c2f67d27b423512683d1b6c9f119126109238ddedfd55175b2e89fec13e9033a`.
- The candidate Git-object hash exactly matches the executed working-tree validator source hash; `git diff HEAD -- tools/security/validate-feature-065-evidence.ps1` is empty.
- Exact-candidate invocation: `pwsh -NoProfile -File tools/security/validate-feature-065-evidence.ps1 -CandidateRevision 00dfb94b8cbf41214b93302b99f5924e2cc34a38 -ReportRelativePath specs/065-security-secret-cleanup/evidence/t161-candidate-validation-00dfb94-20261129.md`.
- Captured validator output: `t157-t158-candidate-validation-00dfb94-20261129.md` (the point-in-time report before this T157/T158 row was appended to the index).
- Result: 1,070 records parsed; two candidate evidence rows; one narrow Passed/Satisfied claim; zero real-record errors; 4,124 linked artifact hashes; 20/20 embedded synthetic invalid-record examples rejected.
- Relevant T157/T158 cases: exact-path purpose declarations and retained matching digests; reject missing, duplicate, conflicting or ambiguous purpose; reject malformed/oversized/unlabeled purported controller evidence, absent schema fields and late schema markers; reject controller-shaped content declared as supporting evidence; accept eligible declared physical-controller evidence and unrelated large supporting evidence. Validator self-checks require candidate/tree agreement, reject fabricated or historical candidate mentions, verify artifact digest changes, and exercise the validator source itself as exact-path supporting evidence.
- The script aborts if its embedded positive probes are rejected, so successful completion also confirms the positive cases.
- Limits: these are validator/evidence-record checks, not product behavior, physical clipboard observations or release acceptance. Historical e703 review dispositions remain separate; T121/T122 carry-forward still requires reviewer disposition. T123 remains Unverified for 00dfb94 because AGP 9.5.1 changes the coverage fingerprint from the published e703 baseline's AGP 9.4.1.
