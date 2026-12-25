# Independent reviewer instructions

Please review the sealed package `t181-lookup-trace-sink-api35-20261216.zip` and begin with its README and `SHA256SUMS.txt`. Verify the archive hash supplied beside the archive, the complete internal manifest, the candidate commit/tree and all Git-object bindings before assessing the observations.

## Requested independent decisions

1. **T181 — `U-FIDO-LOOKUP-TRACE-SINK-001`**: Does the exact-source API 35 synthetic run support a bounded `Accepted with limitations` disposition for the exercised `AndroidLookupTraceEventSink` settings-lookup path, or should the row remain `Unresolved`? Assess whether the observed tagged event names and fields are sufficient and whether the raw Perfetto trace demonstrates paired async slices. State any missing evidence precisely.
2. **T207 — same ID, separate reconciliation decision**: Does this new packet provide an auditable candidate-bound evidence mapping that should update the T207 crosswalk, while preserving the T181 decision separately? Do not collapse or double-count task ledgers.

The production source inputs are committed at `b557e3fb77d94e067648b0b6f5aa756ca71a7229` / tree `78e59f6867df76c68f38dca2b4c0459b5277ba8e`. The device test itself was an untracked source input at capture time and is bound by its SHA-256 in `source-bindings.csv`; do not represent it as part of that commit or as clean-checkout execution.

Please independently inspect at minimum:

- Whether every captured event has exactly the permitted correlation fields for its event type and contains no credential, RP, key, request, mnemonic or exception payload.
- Whether the four resume/four suspend events and `paired=true` values are supported by the raw trace and are consistent with the test’s coroutine suspension/resumption behavior.
- Whether the installed APK digest matches the local APK digest recorded in the capture provenance.
- Whether the raw trace adds meaningful evidence beyond the filtered logcat and source review.
- Whether the stated worktree, untracked test, single-emulator and non-production limitations are adequate.

Do not infer a T188 disposition; no matching row is present in the current T188 register. Do not infer T181, T207, T168 or T188 closure, production/release acceptance, R8/signing, hosted integration, publication or promotion.

Return one response row per requested ledger decision, with reviewer identity/role, independence statement, candidate binding, disposition, rationale, limitations and a SHA-256 manifest. Preserve the packet unchanged.
