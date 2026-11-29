# Candidate e4 credential-ID correction verification

Date: 2026-11-26  
Candidate: `e4c64e947bc9d06740c30068d764570d536a2a39` / tree `a8acf6c59230d2a6e69de89d35aaba65d08acabc`  
Usage: `U-CORE-CREDENTIAL-ID-COMPARE-001` (`SEC065-CORE-011`)

## Exact candidate source and test

The source inventory records the production source hash as `14e2d4efa05cf5f5a7b0ab2501a085bfc4952e0c2d982f07e718e351d8abca14` and the test source hash as `79a689f73a7ea38d8ae65e506a7b87d2bf957e703a8896b4758a7f0747221813`.

`CredentialId.matchesCredentialId` compares decoded identifier bytes with `MessageDigest.isEqual`; nested `withCredentialIdBytes` borrows each temporary array only for the comparison and fills it with zero in `finally`. The IDs are public credential identifiers; this evidence does not claim they are secret key material.

`CredentialIdComparisonTest` covers equivalent padded/unpadded canonical IDs, first-byte/last-byte/length mismatches, maximum valid ID length, and temporary-array clearing after normal and exceptional borrower completion.

## Candidate-bound execution

The exact e4 candidate coverage capture `c97f2d09-b609-43cb-bd21-634aa7063dfe` completed `:feature:fido2:testAndroidHostTest`. Its manifest binds source commit/tree to e4 and pins this JUnit artifact:

- Test XML: `TEST-com.chimali.fido2.domain.util.CredentialIdComparisonTest.xml`
- Result: 4 tests, 0 failures, 0 errors, 0 skipped
- XML SHA-256: `6548fd5407b13c4c6a914a7b1f3097dbbbf570b2c7dd18aeedbc8406a2a9d0fc`
- Capture manifest SHA-256: `97735a1007be33f7f3b79ee314c6db198ca6bee5b036e103d3b41748131e4472`
- Original capture bundle: `D:\temp\sec065-t123-capture-e4c64e9\c97f2d09-b609-43cb-bd21-634aa7063dfe`

The XML is copied beside this note for review. This verifies the focused host regression executes and passes on the exact candidate. It does not establish provider/native copies, production runtime behavior, heap absence, or constant-time side-channel properties beyond using the JCA comparison primitive.

## Requested independent disposition

The original T121 review marked this corrected code `Needs correction` as unverified. Please reconsider that row using these exact candidate hashes and the pinned 4/4 result, and record whether the correction is accepted with the stated host-only limits or remains unresolved.