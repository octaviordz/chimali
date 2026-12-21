# T248 | USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001

Reviewed by T. A. | Independent security reviewer (AI) | 2026-12-18

Commit 3b03ea064874a7590ebf4e3e474d19a0d5812d4a  
Tree 585385ab35d5a3371c98e9221d5c67c690112c8c

I did not author or materially implement the candidate or tests. I rely on the owner’s cross-session confirmation and available history. No known conflict. Eligible under the current rule subject to verification. I assessed this row in R5 and reviewed the reported findings. R. B. authored the prior R6 rejection. No historical disposition is replaced.

- T188 — Accepted with limitations

## T188 setup-failure assessment

FidoBlePhysicalCorpusClientDeviceTest.kt resets the fixture before acquisition, marks adoption attempted before the API call, and conditionally attempts permission release. OwnedResourceCleanup.kt is not among the four packaged snapshots. I inspected it directly at candidate Git blob 3d82838e4b5fd746ec19b0c8a08c9e1d302edb21. It stores the acquired resource before setup, skips action on a throw, catches release failure separately, still calls clear and preserves a primary failure with secondary cleanup failure suppressed.

OwnedResourceCleanupTest.kt holds all six MakeCredential, GetAssertion and GetInfo request/response references. Each contains nonzero data before setup. The expected setup exception and all-zero checks precede the final reset. That case has a no-op release. A separate six-array test explicitly checks release attempted and action skipped. The third forces release failure after successful setup and observes six cleared arrays. Simultaneous setup and release failure is supported by source only.

Sharing PhysicalCorpusVectors.kt makes the host test use the real fixture. reset restores test isolation for sequential use. It replaces references without wiping previous values and runs outside the guarded acquisition. The claim excludes reset failure, overlapping users and residual allocations from fixture creation. The file-level MagicNumber suppression is reasonable in this protocol fixture, though it applies to the entire file. Keep unrelated logic out. Preserve first-fragment tests.

reports/TEST-OwnedResourceCleanupTest.xml records 3/3 with no skips, errors or failures. The clean-checkout Gradle transcripts and workspace-state.txt support the host rerun and device-source compilation only. No physical peer, Android permission call, callback race or device cleanup was exercised. No further run needed for this specific host regression.

## Verification

Input ZIP SHA-256 5ce5a2618b8fb87efd0a48925796a69327ccf1a724ff903ad3174718801bc3ba matched the sidecar. CRC, all 19 payload hashes, source bindings, candidate tree, supplied verifier and response fields passed. Manifest SHA-256 267185bf400b37cd6d260450bdcdda162f6d007a3d470635796afcb1ec1b058f. Reviewed retained execution only. No new workload, heap, native, provider or OS assurance. Keep previous records intact and reconcile only after response verification. No transfer to T251, other rows or candidates, overall closure, release, production, hosted integration, publication or promotion.
