# T157/T158 Evidence Validator Verification

- Date: 2026-11-29
- Scope: Validate the current working-tree evidence validator against the retained Feature 065 index and exercise its embedded candidate-record provenance checks.
- Validator source SHA-256: `7b66d124729f5dbc76b98bdfd83349149fe0b28122873e103b497c6e0765193f`
- Candidate evidence identity supplied to the validator: `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Procedure: `pwsh -NoProfile -File tools/security/validate-feature-065-evidence.ps1 -CandidateRevision e70363d947cf8245d59dd750fe6294daf93f0a21 -ReportRelativePath build/feature065-validator-candidate-e703.md`.
- Result: 1,063 records parsed; two records identify the supplied candidate; one Passed/Satisfied candidate claim; zero candidate-mode errors; 4,101 artifact hashes observed; all 20 synthetic invalid-record examples rejected. Positive probes for eligible physical controller evidence, unrelated large supporting evidence and recognized documentary closure status were accepted.
- Covered provenance failures: missing or ambiguous exact-path purpose; duplicated and conflicting declarations; malformed or oversized purported controller artifacts; missing schema fields; controller-shaped content marked as supporting evidence; and late schema markers. Historical records are retained and excluded from candidate proof unless they name the supplied candidate and tree.
- Validator self-checks include a capitalized `Candidate` declaration, matching candidate/tree declarations, and rejection of a fabricated full-length commit.
- Limits: this validates the current working-tree validator against evidence for the supplied frozen product candidate. It does not assert that the dirty checkout equals that candidate, does not rerun product tests or device procedures, and is not overall release acceptance.
- Historical mode was also run against the current index and reported 99 existing evidence findings (including stale digests, inaccessible historical artifacts and legacy provenance classifications). Those records were not rewritten; the exact-candidate run above excludes historical rows from candidate proof.
