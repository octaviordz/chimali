# Reviewer instructions — T244

Review only `USAGE-U-VAULT-LABEL-UI-MODEL-001` for the exact candidate in `README.md`.

1. Verify the packet and ZIP manifests and run `verify_packet.py` against a checkout containing the candidate commit.
2. Confirm the commit, tree, source hashes and the exact `LabelUiModelPrivacyTest` report. The test is a JVM host test; do not describe it as Android runtime or heap evidence.
3. Inspect the candidate diff and `source-search.md`. Independently check the model’s diagnostic representation and search for any other direct diagnostic/logging sinks. Distinguish redaction of `toString()` from access to public properties and ordinary UI rendering.
4. Return a separate T188 disposition for this row, with assertion adequacy, runtime/heap applicability, rationale and limitations. If evidence supports only diagnostic formatting, keep the disposition narrowly bounded.
5. Keep `USAGE-U-VAULT-LIST-RENDERING-001` unresolved. Do not transfer the decision to the historical f5 candidate or infer T188/T181/T207 closure, release readiness, production acceptance or hosted integration acceptance.

Return reviewer identity, role, review date, independence statement, disposition, rationale and SHA-256 manifest. Preserve the packet unchanged.
