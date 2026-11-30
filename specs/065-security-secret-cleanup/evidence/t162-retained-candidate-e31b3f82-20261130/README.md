# T162 candidate comparison retention

**Retention status:** Verified local evidence snapshot, 2026-11-30. This directory contains the exact sealed candidate capture, canonical comparison decision, removed-module proof, published comparison target and the trusted harness inputs needed to inspect or reproduce the comparison. It preserves the comparison-only, non-promotable result.

## Retained evidence

- `candidate-run/`: run `e31b3f82-e689-4a4e-b46b-60a48922bf1d`, candidate commit `00dfb94b8cbf41214b93302b99f5924e2cc34a38`, tree `1ff8840a2709104eae2eb42a68e91d25304881c3`; 3,656 files, 45,311,744 bytes. Bundle SHA-256 `8fc879721cf4f7c04ad4c5b1b868235b9013b0ae352e27d48fc5e6a34bcea8e3`; manifest SHA-256 `eedd13006c8d421e72f087f8ccc8ef2d66723b57cc4b948a8730d06a2917e6bb`.
- `candidate-run/removed-module-proof.json`: proof binds the candidate and target identities, published target inventory/counters, and the exact `:core:bluetooth` removal; SHA-256 `cbf858bef0802286fe6860adbe837e120a2a4d5486eb3bb962e5913b0644c328`.
- `comparison-decision.json`: canonical verifier decision; SHA-256 `03edc32110441177810ec92a36d6802063743e73ccba659b5329143b811bc5e2`.
- `published-baseline/runs/584b3eff-c473-4b5b-b138-03c31fe8ccfe/`: published target run `584b3eff-c473-4b5b-b138-03c31fe8ccfe`, tested transformed tree `8830363360905650fdf8206b1e5f30a6b8a4d62c`; 3,350 files, 41,009,079 bytes. Target bundle SHA-256 `48ad0f4276eb14ee1774c6a0e823995438b53e58bb0fd7ae7b5e33c1ca64a6ff`; manifest SHA-256 `0061a732ce42a77a8d1d03699c38c1d0e44fa22bcd6bbb19ea06f14a3106900f`.
- `published-baseline/baselines/current.json`: exact accepted index used for comparison; run `584b3eff`, provenance `TransformedTargetComparison`, SHA-256 `4599bd5777b2115935b37192392fa3fb31f4eccda8bab85e19f15c29f8d90698`.
- `target-owner-acceptance.json`: authenticated owner/admin acceptance for the exact target run; SHA-256 `f11011007d0ae8a42a3a8af891013ecf207a6edc51ce733e1cb0f83f5480c191`.
- `target-publication-receipt.json`: guarded publication receipt; SHA-256 `6e61af08775bca1978b9f0a4fa210b39a35e531b4541e9f877258b9bd9b2168e`.
- `trusted-harness/`: tools and init script exported from trusted harness commit `bc3f4abb8bb61dad2aada4494e4918c8da26dd8a`, tree `279269cf8519f155d2351dca85df8fc5fcbf5a3a`. The commit and candidate source commit/tree are also available in the local repository object database.
- `SHA256SUMS.txt`: per-file SHA-256 list for all retained content except the checksum list itself. Its own digest is recorded in the regression addendum.

## Integrity checks

The 7,147 entries in `SHA256SUMS.txt` were recomputed successfully with zero mismatches. Every retained candidate file was also compared with its source under the original temporary run (3,656 files, zero mismatches); every retained target file was compared with the source target bundle (3,350 files, zero mismatches). The trusted harness includes all 20 policy-required files exported from its pinned commit. Re-running that harness verifier against the retained candidate run, retained target run and accepted index reproduced Complete collection, Passed tests/floors/compatibility/regression, and `comparison_result=Passed`; the result remained comparison-only and non-promotable, with integration Unverified. The original temporary files were left untouched during retention.

## Result and limits

The candidate comparison passed collection, tests, coverage floors, compatibility and regression checks. It intentionally reports `comparison_only=true`, `promotion_eligible=false`, and integration `Unverified`; it is not a hosted integration result or release approval. The AGP-transformed target does not isolate the AGP upgrade's effect. The evidence uses one API 35 emulator and does not establish production signing/R8 or other OEM/runtime coverage. See [`t162-canonical-comparison-584b3eff-e31b3f82-20261130.md`](../t162-canonical-comparison-584b3eff-e31b3f82-20261130.md) for identities, exact commands and decision detail.



