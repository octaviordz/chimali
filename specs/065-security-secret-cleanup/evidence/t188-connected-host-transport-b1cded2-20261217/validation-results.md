# Validation results

- Commit: `b1cded2d8976bfdf0e3d50299f869352059122f6`
- Tree: `1184fbb1a4a0899936b17f6b998759713de4803f`
- Parent: `fe49a6fcc7b17a751a75f5caf5f6170a8d30d217`
- Post-commit host test: full `ProcessTransportSelectionTest`; 19 tests, 0 failures/errors/skips.
- Focused FIDO Ktlint checks and Detekt passed.
- Commit-hook Local CI passed Ktlint, Detekt, release lint, manifest checks, compile-all, unit tests and Android host tests. No hosted integration was run.
- The worktree has unrelated pre-existing changes. Only `Fido2Transport.kt` and `ProcessTransportSelectionTest.kt` were staged for this change. No clean-checkout run is claimed.
- No device or real Bluetooth callback test was run.
