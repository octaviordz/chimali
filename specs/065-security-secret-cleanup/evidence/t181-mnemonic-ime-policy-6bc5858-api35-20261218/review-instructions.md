# Independent review instructions

Review the packet files and verify `SHA256SUMS.txt` before relying on them. Then run:

```powershell
python verify_packet.py --repository <clean-Chimali-checkout>
```

The repository must contain candidate commit `6bc58586fa92ef65ca798495268f2421deab24a5` and tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.

The implementation and test edits in this session were authored by Codex; Git author metadata reflects the repository-configured identity and is not an authorship attestation. Confirm that you did not author this candidate’s implementation or tests. Under the project owner’s revised rule, prior review participation alone is not disqualifying; disclose it and any actual conflict. Record reviewer name/role, review date, and the independence statement.

Provide two separate decisions in `review-response-template.csv`:

1. **T181 technical disposition** for `USAGE-U-FIDO-MNEMONIC-IME-POLICY-001` at this exact candidate. Assess whether the production wrapper’s IME restrictions and the clean candidate-bound host/API 35 checks support the row’s bounded claim. Address the manual-form/lifecycle assertions, the failed Gradle connected-task attempt and manual runner execution, and each stated limitation. Use `Accepted`, `Accepted with limitations`, `Unresolved`, or `Rejected` with concrete rationale.
2. **T207 evidence-crosswalk disposition** for the same row and candidate. Separately assess whether the included evidence is correctly bound and adequate for the crosswalk claim. Do not infer coverage of other source owners or paths from the single test.

For each decision, record disposition, rationale, limitations, and exact evidence references. Preserve the original row context and source packet. Return a completed CSV and a SHA-256 manifest. Do not transfer either decision to T188, another candidate, another row, or overall task status.

The packet does not ask for production/release, hosted-integration, physical-device, third-party IME, autofill-provider, heap, publication, or promotion acceptance. T181 and T207 remain open overall pending their respective criteria.
