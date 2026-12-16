# Reviewer instructions

1. Verify `SHA256SUMS.txt`, then run `verify_packet.py`.
2. Confirm candidate commit/tree from `candidate-and-run.txt`; compare `inputs/` with the candidate paths in `source-bindings.csv` if repository access is available.
3. Inspect the JUnit XML and confirm exactly one pass with no failures, errors, or skips.
4. Review `SimulatedAssessmentFixtureDisposeOwnershipTest.kt` against `SimulatedAssessmentFixture.kt`. Decide whether the test directly proves cleanup of the three named arrays and whether reflection and same-array observations are adequate.
5. Provide a separate disposition and rationale for `USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001`. Explicitly assess the unverified `PrivateKey.destroy()` result and whether another test or fixture design change is required.
6. State reviewer identity and whether you authored the original T188 response or T189 remediation. Preserve all host-only/synthetic-data limitations. Do not infer physical-device, production, release, hosted-integration, or T181/T188 closure.
7. Return the completed response and a SHA-256 manifest, keeping them separate from this sealed packet.
