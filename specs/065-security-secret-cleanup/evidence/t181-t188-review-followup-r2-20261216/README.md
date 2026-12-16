# T181/T188 v7 reviewer follow-up (revision 2)

This supplement addresses the two unresolved reviewer findings from T.A.'s v7-r2 response. It does not close T181/T188 or grant release, production, integration, promotion, or publication acceptance. Preserve the original review archive and the original candidate packets.

## Credential ID privacy manifest

The original v7 nested archive is retained at `credential-id-privacy/prior-review-archive-with-malformed-manifest.zip` for comparison. Its embedded `SHA256SUMS.txt` contains literal `\n` characters between entries, which makes the supplied verifier fail. The resubmission directory is copied from the canonical packet folder in the repository; its manifest uses one entry per actual line. The regenerated archive `credential-id-privacy/t181-t188-credential-id-privacy-review-a39d8801-20261216-resubmission.zip` contains the same packet files with the corrected manifest. The verifier checks that every non-manifest member is byte-identical to the prior archive and that the corrected manifest and packet verifier pass.

The credential evidence remains bound to its original commit/tree (`a39d8801` / `45e3ce4f`). No candidate source or historical evidence was changed.

## Simulated-assessment disposal assertion

The host test correction is bound to the exact candidate in `simulated-assessment/candidate-and-run.txt`. It retains the original summary, credential, and generated-key byte-array references before disposal, asserts the owner objects and byte-array references remain identical after disposal, and checks those original arrays themselves are zeroed. The captured JUnit report is included.

This only establishes cleanup of the three Java byte arrays in the synthetic host fixture. It does not prove provider-backed key destruction: `SimulatedAssessmentFixture.dispose()` still wraps `PrivateKey.destroy()` in `runCatching`, and this packet makes no provider-key erasure claim.

## Verification

Run `python verify_followup.py` from this directory. The script checks this packet's manifest, the credential resubmission archive and its inner manifest, byte equality against the prior archive except for the corrected manifest, the original credential packet verifier, and the exact simulated-assessment JUnit result.
