# T188 f5c86b1d review context — T237 follow-up

Use this note only alongside `t188-independent-review-handoff-f5c86b1-20261214/`. It does not replace or modify that handoff, its blank response template, or any historical review. It supplies a later exact-candidate context check to make the 96-row review less ambiguous.

## Keep the candidate identities separate

The T188 handoff requests all 96 decisions for candidate `f5c86b1db57df8926b6a335992ea84c9892f01bf` / tree `303f346161f123c3e049d6f963188371db17a76b`. T237 later received separate T181 and T188 **Accepted with limitations** decisions for candidate `5e507937a283201fee633315f16d2c404b560532` / tree `0fc587b4a1ce6de7786d2c006e65fd9486d57307`. The reviewer explicitly prohibited carry-forward. Do not use the T237 decision as a disposition for the f5 candidate or as a T207 decision; independently assess the relevant f5 rows as part of the 96-row scope.

The canonical T237 response is preserved at `t181-t188-search-staging-admission-review-response-r9-20261216/T237-TA.txt`, SHA-256 `1887674bc145c0963bfe4660d80786af52fe61d881c2e4aab11c0b6ab94441b8`. The T237 candidate archive and its retained reports remain separate evidence.

## Candidate-bound search cancellation evidence to inspect

The T188 handoff's README records the expected sibling R4 manifest SHA-256 as `114a38e7b251393cc1a5d15fd1f4503be6ffe571019a6fb48fb0f5491e2a24e3`. In the current checkout, the R4 directory's own `SHA256SUMS.txt` has SHA-256 `bd4a1615343b7d48fd4a3a68570e790e9ec64ba796669c14e2725130ccf3946c` and contains 202 entries; all 202 entries verify against the current directory. A byte-preserving transfer copy is included here as `t189-r4-current-copy.zip` (SHA-256 `5f13fbe075e89aa8ab54301c97c1c6851797e5667b636f4dc997de0755cbf80d`); its 229 ZIP entries include that 202-entry manifest, and all manifest hashes match the ZIP members. All nine source snapshots in the current R4 copy match the corresponding Git blobs at candidate f5 exactly. No artifact with the recorded `114a...` digest was located in the scanned repository/worktree or `D:\temp` locations. The original expected digest remains preserved; the reason it differs from the current manifest is unresolved. Do not treat `114a...` as verifying this current copy or claim continuity to an unavailable earlier packet. Reviewers may assess the current copied R4 evidence against its own manifest and exact f5 source bindings while recording this provenance limitation.

The current copied R4 packet's `validation/test-results/TEST-com.chimali.fido2.presentation.management.CredentialManagementViewModelTest.xml` contains the following exact-f5 tests. Each emits a credential normally, suspends, then cancels before the search batch completes and transfers into retained ViewModel state. Git comparison confirms `CredentialManagementViewModelTest.kt` is unchanged between f5 and later candidate 5e:

- `query replacement cancels search and erases its staged credentials`
- `refresh cancels active search and erases its staged credentials`
- `view model teardown cancels search and erases staged credentials`
- `search query owners are erased after completion and replacement`

The exact-f5 repository report includes `search propagates database-shaped downstream failure after erasing owners`, which asserts the same `SQLException` instance is propagated. The separate `search cancellation after emission erases credential and source row` test and its report appear in the later T237 `5e507937` packet only; they are not evidence for f5 and must not be carried backward.

These f5 assertions are host/JVM evidence in the exact candidate run. They do not prove Android/device lifecycle, heap/provider/native/OS erasure, production R8/signing, release readiness, hosted integration, publication or promotion. The array-identity/precondition strengthening mentioned in the T237 non-blocking advisory remains optional; do not convert it into a new mandatory gate. The original T188 reviewer still decides all 96 f5 rows independently and records any limitations in the prescribed response fields.
