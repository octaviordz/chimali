# T121 boundary applicability review subset — candidate 3b

- Candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: the full 640-row `t121-independent-review-worklist-candidate-3b349c-20261125.csv`.
- Scope: all 501 usage rows whose `boundary_ids` field is blank, copied without changing source inventory or reviewer judgments.

## Reviewer use

A blank boundary field is a question for review, not an assertion that the usage is invalid or inapplicable. For every row, inspect the frozen candidate source, classification, owner, terminal events, cited tests and relevant canonical boundary definitions. Record either the applicable boundary ID(s), or a source-specific reason no registered boundary applies. Identify missing or mismatched inventory references for later correction. Keep platform UI, clipboard, diagnostics, native/provider and test-fixture scopes distinct. Do not infer that a test path alone makes the usage inapplicable.

Use the full worklist as the authoritative record and copy reviewer conclusions back only after completing the source-level review. Reviewer judgment columns in this subset are intentionally blank. The verifier confirms row selection, source/hash and metadata copying, unique IDs and blank reviewer fields only; it does not validate semantic boundary applicability. T121 remains open.

## Integrity

- Filtered rows: 501 of 640.
- CSV SHA-256: `AC3C188371B171156BFBFB885400D08EF315AB5F092F9792EA5A153824FED9E1`.
- Verifier: `candidate-3b-t121-boundary-applicability-20261125/verify-boundary-applicability-subset.ps1` (SHA-256 `923932EAB14064FD8E0B511ECDDE0CE344899DF6DAA52F9EA08F0D4774D77126`).
- Captured output: `candidate-3b-t121-boundary-applicability-20261125/verification-output.txt` (SHA-256 `868D92F0E2956EA22CB32741837539C6749670DCBD0873E09CAC05A4E8B1B702`).
- Result: 501/501 unique IDs match the full worklist and copied inventory metadata; zero mismatches; zero nonblank reviewer fields.
- Reproduce from repository root: `powershell -File evidence/candidate-3b-t121-boundary-applicability-20261125/verify-boundary-applicability-subset.ps1 -RepositoryRoot <repository-root>`.