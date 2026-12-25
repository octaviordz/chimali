# Independent reviewer instructions — T237 search-flow owner cleanup

Review candidate `b4833602b5d07acc32c54354382514eb3eba4432` (tree `50ee9bd5d4eac65c1068a5bf4d824eb3044bb3ed`), immediate parent `62d647952426cc55d1d36e779df730d18f60b301`, implementation base `266def6be7a1f282a2e6343c93b9c1fbfc8b1982`. First run `python verify.py --repository <candidate-checkout>` and check all entries in `FILE-SHA256SUMS.txt`. The verifier binds the candidate, exact four-file delta, Git blob IDs, patch bytes and three JUnit reports.

Return **two separate decisions**:
1. T181 row `U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001`.
2. T188 row `USAGE-U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001`.

For each row, state whether the evidence changes that task's effective disposition, with candidate/tree, reviewer identity and eligibility, date, rationale, accepted limitations and evidence references. Do not combine decisions or infer T181/T188/T207 closure.

Assess these exact boundaries: the domain-model `admitCredential` helper erases owners when collector staging fails, and `CredentialRepositoryReadOperations.emitOwnedCredential` erases a search result when downstream collection throws. Tests check zeroed RP-ID, user ID, username, display name, credential-ID byte array and source-row arrays as applicable; the admission test also checks exception identity and preservation of an independent fixture. Consider whether buffering, cancellation at other suspension points, or collector-held copies require additional evidence.

The post-commit forced run reports 93 host tests passing. Local CI and required pre-commit checks passed. Execution used a dirty worktree; source blobs and patch are bound to the commit, but clean-checkout and process-to-commit attestation are not claimed. These are synthetic host/JVM observations only. No device/heap/native/provider/OS erasure, production R8/signing, release, hosted integration, publication, promotion, or task closure is claimed.

Return reviewer name/role, independence statement, review date, the two separate row decisions, rationale and limitations, and a SHA-256 manifest. Preserve all earlier candidate decisions and the predecessor T237 packet.
