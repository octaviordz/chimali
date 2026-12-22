# Chimali Feature 065 | T242 independent security review

R. B. | Independent security reviewer | 2026-12-17

In this separate session, as confirmed by the owner, I neither authored nor participated in the remediation, original T188 response, prior f5 T188 assessment or previous T242 supplemental assessments. I evaluated the evidence independently without relying on earlier conclusions. Eligible for formal independent-review credit subject to implementation-agent verification.

## T188 | USAGE-U-FIDO-PAIRED-HOST-MODEL-001

- Commit `a1e48ff3e248ef841e744df1e2ea57a92aac147a`
- Tree `c69607259ee8c5bad5a5cd8d989f09daf3ea61a9`
- Sole parent `3bd71ccc3762bb93deb7cd1f6723ad8152c3a30e`

**Accepted with limitations** for generic PairedDevice.toString() formatting on this candidate only. The override returns one literal without reading any field. Exact equality checks the entire diagnostic for the populated fixture. The retained host test corroborates the source assessment.

## Integrity and evidence

I used an isolated temporary extraction and checked both sets of reviewer instructions. The external and archived transfer instructions matched. Both ZIP CRC checks passed and both SHA-256 digests matched the supplied values.

- t242-independent-review-transfer-20261217.zip
  be0f7297d8bcd8964237ba0bec674297821e97e12edbfdedac64c9c9f1cf4d98
- t242-sealed-child-packet.zip
  6028e30281505c6fc6551236a61542dbafd6273366e24892d4b543cb9e00e96a

TRANSFER-SHA256SUMS.txt passed 3/3 and verify_transfer.py passed. Child SHA256SUMS.txt passed 7/7. verify_packet.py --repository against sec065-t176-c90dcff6 passed, including HEAD blob continuity. I separately confirmed the identity above with git show, checked the two-file delta with git diff-tree and matched both extracted files using git hash-object --no-filters.

- source/PairedDevice.kt, androidMain blob 76eb42fb9cad73c22808a6342ce8dcab3905d443
- source/PairedDeviceModelPrivacyTest.kt, androidHostTest blob f38caa6a6c28d085ae197e8df4f1ba7d534d5a54

## Security assessment

The parent data class relied on generated formatting. The only production change adds an unconditional override returning exactly `PairedDevice([sensitive host fields redacted])`. It performs no interpolation, property access, branching or side effects. Ordinary formatting that calls this override cannot include macAddress, name, alias, deviceClass, lastUsedAt or createdAt. This holds for null labels and arbitrary user text as well as the tested values.

The test supplies a MAC-shaped address ending in 7A and distinct nonempty synthetic host and alias strings. Three absence checks catch direct inclusion. Alone they could miss partial or transformed identifiers. Whole-string equality also fails on any changed output for this fixture, including extra metadata or an identifier fragment. The fixture uses class 0x0100 and identical timestamps of 1. A future leak conditional on a null alias, different address or unequal timestamps could pass, as could separate logging that leaves the return value unchanged. No such branch or side effect exists in the reviewed method.

## Runtime and heap applicability

Child evidence/TEST-com.chimali.fido2.domain.model.PairedDeviceModelPrivacyTest.xml
SHA-256 45c3a978da211245c3f33766f6feafee10644ded881146e0b84b2b33e52757db

The XML records “toString redacts paired host identity and user supplied labels()” at 2026-12-16T15:07:27.106Z, one case with zero failures, errors or skips. Class and method match. The sealed README and manifest associate this retained host result with the verified snapshots. The XML lacks a commit, build ID or binary digest, so exact execution provenance is not independently proven. I did not rerun it. This association suffices as corroboration because the candidate source alone establishes the constant result. No Android device, release/R8 or actual sink behavior was demonstrated.

No heap evidence was supplied or needed for a return-value claim. Strings remain accessible through properties, destructuring and copies. Explicit field logging, serialization and sink processing can bypass this override. No model clearing, database/WAL cleanup, heap, native, provider or OS copy removal, or physical erasure is established.

## Follow-up and boundaries

No further implementation change or evidence is required for this formatting finding. The implementation agent should verify the response and eligibility and reconcile only this row and candidate. Preserve historical f5 and all previous assessments. No transfer to another candidate, T181, T207, T241 or another finding. No task or overall T188 closure, production, release, hosted integration, publication or promotion authorization.
