# T189 corrected target publication preflight

Date: 2026-12-19
Type: Read-only live preflight; not owner acceptance and not publication.

## Exact target proposed for publication

- Corrected transformed-target run: `9aa76764-f77f-4b47-bd12-40336055c271`.
- Original protected target: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`.
- Tested transformed tree: commit `7b9636c3d3f95443af0a5bdab6a2aa20089a9ab6`, tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`.
- Transformation: one-file AGP 9.4.1 to 9.5.1 version-catalog update.
- Target bundle digest: `9ddd48fe319ad0c839fc9bd21958417f1d68abd18d9c9c408a68cd1aa3adc174`.
- Target manifest SHA-256: `e1741b5c20f2888fe3b632c071fa70674f684f59a713be2308114c4ab78b57a5`.
- Trusted target decision SHA-256: `ae6f6ac4a09a9ff71066a09cd3d97f4cc7d5a03604a1732d7af1bf915d4fce63`.
- Measured harness: `e94d3f4449c14500fb1fe4ee1a37f5cec636e336`, tree `3601516990326037551e37af6105618c6c6d53dd`.
- Target workload: 1,347 passed tests in 219 suites, zero skips/failures; 56.654% repository instruction coverage (75,384 / 133,061).
- Review: T.A. accepted the corrected target refresh with limitations as eligible for a separate guarded publication decision. This is not publication authorization.

## Live read-only GitHub preflight

Checked 2026-12-19 through the connected GitHub account:

- Repository: `octaviordz/chimali`.
- Protected `main`: commit `f1fd56baf8641cea99edc7fafa8725fdda21044c`, tree `3a41f6da4b81d7d16e3d90afad6f1b0c9d881487`; branch API reports `protected: true`. This matches the original target identity above.
- Connected account permissions: GitHub returned `admin: true`, `maintain: true`, `push: true`. The guarded publication script must still authenticate and verify its owner/admin identity immediately before writing.
- `swe/coverage-evidence` branch head: `f882791344e10b2d378ce2cc0abcb615b4ad94d2`.
- Live `baselines/current.json` Git blob: `ff6d3f97e58b5c70ac2644257fa4ebf44d8ec297`. Its contents still point to accepted historical run `5826020c-430c-4dc2-82cd-3bee8014a5ae`, bundle digest `23a671910c4587f303ee542f4e8cfae3458521feaf89d715ba5f0b26f19e253f`, and the same original/tested target commits and trees. It does not point to corrected run `9aa76764`.

These checks show the remote identities have not changed since the prior proposal. They are only a point-in-time preflight; the publisher must fetch and compare them again immediately before publication.

## Authorization and stop conditions

The exact-run proposal is `t189-target-refresh-publication-proposal-9aa76764-20261215.md` in the `t189-report-input-provenance` worktree (SHA-256 `88098cbef236ca16a69535d524133cfae1d94e2ccde53db56b348559ac4702ed`). It records no acceptance. Prior authorization to recapture and reviewer eligibility do not authorize publication of this exact run. No exact-run owner/admin acceptance record was found, so no publication or baseline write was performed.

Required next steps:

1. Record the repository owner/admin's explicit acceptance of corrected target run `9aa76764-f77f-4b47-bd12-40336055c271` with its stated limitations.
2. Re-run the established guarded publisher; stop if protected `main`, evidence-branch head/index, target bundle, trusted harness, reviewer record, or authenticated identity differs from its required binding.
3. Verify archive and index read-back from GitHub.
4. Only after successful read-back, run the canonical comparison for candidate run `a0b10a86-890e-4e9f-9025-43f21214f3c4`. The previous candidate decision correctly failed closed because no accepted index existed for target `9aa76764`; it is not a passing comparison or a measured regression.
5. Prepare the resulting comparison for its own independent review. Keep T212/T213/T189 open until their criteria are satisfied.

Publication would update only the accepted comparison target. It does not grant candidate promotion, integration, production, hosted-integration, release, or overall security acceptance.
