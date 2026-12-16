# Reviewer instructions — T181 PairedDevice diagnostic formatting

1. Confirm you did not author commit `a1e48ff3e248ef841e744df1e2ea57a92aac147a` or its remediation. State your name/role and review date.
2. Verify the packet manifest and JUnit evidence with `python verify_review_packet.py`. When the repository is available, pass its path to bind the exact commit/tree and committed source blobs.
3. Inspect `source/PairedDevice.kt`, `source/PairedDeviceModelPrivacyTest.kt`, and `candidate.patch`. Decide whether replacing the generated data-class `toString()` with a fixed redacted value adequately addresses a bounded security concern, given that public fields and generated component/copy APIs remain accessible.
4. Reassess `USAGE-U-FIDO-PAIRED-HOST-MODEL-001` in T181. Do not infer that diagnostic redaction establishes owner disposal, mutable-memory zeroization, storage deletion, or platform erasure. If this row is specifically an owner-lifecycle finding, you may leave it Unresolved and recommend a distinct diagnostic finding for the change.
5. Return a candidate-bound disposition and rationale, accepted limitations, any required follow-up, and a SHA-256 manifest. Preserve this packet and prior review records unchanged.
6. Do not infer T188, T207, release, production, hosted integration, R8/signing, publication, promotion, or overall T181 closure.