# T168 security API ownership contract supplement — candidate 9972d843

## Purpose

This author-run supplemental suite addresses three rows that the 9972 independent review left Unresolved because the sealed candidate tests named concrete classes rather than the public API contracts:

- `U-CRYPTO-AES-GCM-API-001` — `EncryptedMetadataService`
- `U-CRYPTO-HMAC-API-001` — `MetadataLookupTokenService`
- `U-SEC-MASTER-SEED-GENERATOR-API-001` — `MasterSeedGenerator`

The suite source is retained here as a separate test harness. It runs through interface-typed references against the production implementations. Candidate production API and implementation source blobs are unchanged from `9972d843a02d1f924519e8c8f5875feb67ea22d6` / tree `e09ee40b58d2c915ae00444aeb3ba4b0a79c0b1b`.

## Procedure and observed result

`SecurityApiOwnershipContractTest` passed 3/3 Android Host tests on 2026-12-08. The JUnit XML names each case and records zero skips, failures, or errors. The suite checks:

1. AES-GCM interface calls leave borrowed plaintext/AAD unchanged and return independent caller-owned ciphertext/plaintext arrays.
2. HMAC interface calls leave a mutable borrowed `StringBuilder` unchanged and return independent token arrays.
3. The seed-generator interface returns a 24-word mutable mnemonic, borrows it unchanged for derivation, returns independent 64-byte seeds, and rejects an unsupported 12-word profile.

A later forced rerun failed before test execution because a Gradle process held `core/common/.../classes.jar`; the separate failure transcript is retained. It is not counted as a test failure and does not replace the earlier passing JUnit report.

## Limits

This establishes interface use for the currently implemented Android/JVM adapters only. It does not establish behavior of future implementations, iOS runtime, JCA/ICU/provider copies, native/ART heap erasure, real secrets, production R8/signing, storage/WAL/media behavior, or release readiness. The three reviewer dispositions remain unchanged until an independent reviewer records a focused reassessment.

Run `python -B verify.py` from this directory to verify the exact candidate source bindings, harness, JUnit report, failed-rerun classification, and checksums.
