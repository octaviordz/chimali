# Independent reviewer instructions — T181 legacy FIDO APIs

Please assess the two T181 records in `review-response-template.csv` separately, using the exact candidate and evidence references in `README.md`.

1. Verify the supplied T181/T188 batch ZIP SHA-256 and run its `verify_batch.py --repository <checkout> --archive <batch.zip>` verifier. Inspect the T238 and T243 child packets and their own manifests/source bindings.
2. Confirm reviewer identity, role, date, and independence from the relevant implementation, tests, and prior assessments, including work in other sessions. Disclose any participation; label a non-independent assessment supplemental.
3. Return one T181-specific disposition for each row. Do not copy the existing T188 T238/T243 decisions into the T181 result. Keep candidate commits and test reports distinct.
4. Base each disposition on the direct assertions and limitations stated in the sealed packets. Keep untested consumer paths, provider/OS/heap copies, Android/device behavior, physical erasure, production R8/signing, release, and integration claims unresolved where applicable.
5. Preserve every packet-owned value and the row order in the response CSV. Return the completed CSV, a written rationale/limitations report, and a SHA-256 manifest covering all response artifacts.

These are candidate-specific T181 reassessments only. They do not close T181 or T188 and do not grant release, production, hosted-integration, publication, or promotion acceptance.
