# Focused runtime evidence reassessment — candidate `fa7073bc`

## Purpose and current disposition

This packet requests row-specific independent reassessment of two outcomes that the exact-candidate review left `Unresolved`. It supplements, and does not replace or revise, the completed 348-row response in `../t168-independent-review-response-fa7073-20261209/`.

- Candidate commit/tree: `fa7073bcfef3d70b720731574c7ea66fe7136f89` / `1d9117eb965771fea0ee58748531e1aa35fb3f4f`.
- Canonical API 35 capture: `808f6e8c-bdcd-4805-afc1-49bc325d6a03`.
- The overall independent disposition remains `Pending`; T168 remains open. These supplements do not establish release readiness, production signing/R8, hosted integration, or transformed-target promotion.

## Rows for reassessment

| Owner row | Supplemental evidence | Run | Requested scope |
|---|---|---|---|
| `U-APP-SESSION-TRIM-001` | [`t168-memory-trim-callback-fa7073bc-20261209`](../t168-memory-trim-callback-fa7073bc-20261209/README.md), manifest SHA-256 `6c48f89d735a85992f0901a91e73fda7fb165e9067e3c016cce3af6f7975c12d` | `b05d5638-09b7-45c4-8217-eeb6d96e8ad6` | Direct invocation of `ChimaliApplication.onTrimMemory` at severe levels and advancement of the production wallet session generation, on Mi A2/API 29 and Android Test ATD/API 35. It does not show OS-delivered trim behavior or prove heap/ART/native/provider erasure or all borrower cancellation completion. |
| `U-VAULT-PASSWORD-DETAIL-COPY-001` | [`t168-password-copy-fa7073bc-20261209`](../t168-password-copy-fa7073bc-20261209/README.md), manifest SHA-256 `eec4ee78ad03cb60561313f6350019ee1309712b60cb7ee5d5e6b24013d71add` | `d3b712f8-7978-43c7-92eb-cf8ef3a5b60c` | Synthetic password copy through the password detail UI, sensitive clipboard metadata, and submission of foreground cleanup after 30 seconds, on Mi A2/API 29 and Android Test ATD/API 35. It does not independently observe clipboard absence after the cleanup request. |

Both supplemental verifiers validate each bundle's checksums, candidate/tree/capture/run bindings, source Git blobs, JUnit reports, and successful Gradle transcript. From each supplement directory, run `python -B verify.py`. The listed manifest digests bind the referenced evidence directories' contents.

## Reviewer instructions

1. Verify this packet's `SHA256SUMS.txt`, then run both supplement verifiers.
2. Confirm the candidate/tree/canonical-capture identities above and each supplemental run ID.
3. For each row, state whether its exact-candidate evidence is adequate for the narrow claim in the table. Record `Accept with limitations` or `Unresolved`, with a row-specific rationale and explicit limitations.
4. Do not infer clipboard removal from `ClearRequestSubmitted`; the test did not observe post-request absence. Do not infer OS-delivered memory trim, heap erasure, or production R8/signing from the callback test.
5. Record only these two row dispositions in a separate reviewer response/addendum. Keep the original 348-row response and overall Pending disposition unchanged; they can be updated only through a new candidate-bound review record.

## Author-prepared status

The author has not supplied reviewer dispositions for these two rows. Reviewer name/role, review date, row dispositions, rationales, and response artifact hashes remain to be recorded by the independent reviewer.
