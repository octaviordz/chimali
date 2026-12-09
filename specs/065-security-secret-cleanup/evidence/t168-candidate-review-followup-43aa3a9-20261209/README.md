# T168 candidate review follow-up — `43aa3a9`

This follow-up binds the current review to candidate `43aa3a965b52057f4b89d10d092785c314a3c180` / tree `285b69ea6f8b88d1d412057e5ca4cb12207ce085`, exact candidate capture `0d762fd6-2722-493a-9675-4f605fbf42a5`, and the comparison-only decision against accepted transformed target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`.

It preserves the independent `9972d843` review. That review recorded 228 `Accepted with limitations` and 120 `Unresolved` rows, plus six removed-passkey rows accepted with limitations. This packet proposes explicit reviewer decisions for 331 unchanged main rows and six removal rows, and requests focused reassessment of 17 rows using the current candidate and its 17-file non-document source delta.

The candidate comparison passed coverage floors and regression checks. It remains `TransformedTargetComparisonOnly`, promotion-ineligible, publication `Pending`, and integration `Unverified`. The `:core:bluetooth` removal proof is bound to the exact target, transformed target, candidate and target inventory.

The canonical coverage capture contains no `SensitiveDetailScreenDisposalTest` XML. Separate exact-`43aa3a9` supplements report six passing synthetic disposal/replacement cases on API 35 ATD and, in a later joint run, six passing cases each on the physical Mi A2/API 29 and API 35 ATD. Gradle selected both attached devices despite the injected Mi A2 serial; both reports and the transcript are preserved. These are separate debug instrumentation runs, not canonical coverage, and do not establish heap absence, production R8, process-death, native/provider, or storage erasure.

## Contents

- `candidate-binding.json`: candidate, run, transformed-baseline and source-delta identities.
- `candidate-source-delta.patch`: whitespace-trimmed display of the non-document diff from reviewed candidate `9972d843`; candidate Git blobs and their hashes are authoritative.
- `capture-manifest.json`, `capture-summary.md`, selected `reports/`: exact capture evidence for the changed paths.
- `comparison-only-decision.*`, `removed-module-proof.json`: coverage comparison and module-removal evidence.
- `supplemental-vault-detail-api35/`: separate exact-candidate API 35 invocation, report, source binding, and verifier.
- `supplemental-vault-detail-api29-api35/`: later joint exact-candidate run with per-device API 29 physical and API 35 reports; not part of the canonical coverage capture.
- `supplemental-vault-detail-api29/`: duplicate invocation descriptor and console transcript retained from evidence staging; the authoritative manifest and device-specific reports for that same run are in `supplemental-vault-detail-api29-api35/`.
- `supplemental-clipboard-process-term-api29/`: exact-candidate synthetic clipboard audit on the physical Mi A2/API 29 and API 35 ATD emulator. After ordinary `am kill` and past the scheduled deadline, the observer found the sensitive-flagged marker still present and no target terminal outcome on both cohorts; it then submitted an ownership-checked clear and verified absence. This is not automatic app cleanup after process death. Its verifier binds candidate source, APKs, device identities, observations and cleanup receipts.
- `supplemental-heap-api29-api35/`: exact-candidate synthetic heap audits across five cohorts on API 29/API 35, with 40 restricted HPROFs and sanitized aggregate results. Verifier checks candidate/source/APK bindings, every external artifact digest, instrumentation results, positive controls, checkpoint findings, marker non-disclosure, and restricted ACLs. Rooted target-marker matches are zero at disposal/deletion/terminal checkpoints; unrooted matches remain and have unknown origin. This is not a zeroization or erasure claim.
- `reassessment-template.csv`: 17 candidate-specific reassessments; reviewer fields are blank.
- `carry-forward-main-template.csv`: 331 explicit carry-forward decisions; reviewer fields are blank.
- `carry-forward-removals-template.csv`: six separate removed-passkey carry-forward decisions; reviewer fields are blank.
- `prior-review/`: the verified `9972d843` reviewer response files and their original checksum manifest.
- `reviewer-disposition-template.md`: overall candidate disposition record.
- `verify.py`, `SHA256SUMS.txt`: packet integrity checks.

Run `python -B verify.py` from this directory to verify packet bindings and checksums. The original `9972d843` packet verifier currently reports a mismatch for a mutable local ignored app APK; the prior reviewer response artifact hashes themselves match their checksum manifest. This follow-up preserves that verification limitation rather than altering prior evidence.
