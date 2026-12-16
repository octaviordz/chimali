# T181 / T188 credential-ID representation privacy review

## Requested disposition

Please independently assess `USAGE-U-CORE-CREDENTIAL-ID-HEX-001` for the exact candidate and evidence below. Decide whether the test assertions adequately close the diagnostic/raw-hex concern, or whether the row remains unresolved.

## Candidate and evidence identity

- Candidate commit: `a39d8801a4a947277fe72111ef246bc8e339125e`
- Candidate tree: `45e3ce4f56309c2d034d994d079192893c095051`
- Test: `CredentialIdRepresentationPrivacyTest` (2 passed; no skips/failures/errors).
- JUnit report: `runs/TEST-com.chimali.fido2.domain.model.CredentialIdRepresentationPrivacyTest.xml`.
- Source copies and SHA-256 bindings: `inputs/` and `source-bindings.csv`.

## Evidence scope

The host test checks that `CredentialId.toString()` does not contain the encoded ID and marks it redacted; that `PublicKeyCredentialDescriptor.toString()` contains neither the encoded ID nor raw hex bytes; and that invalid Base64URL input is not echoed in the validation error.

The production descriptor intentionally exposes `getIdBase64Url()` for CTAP response compatibility. This is an explicit protocol accessor, not diagnostic output. The reviewer should decide whether that distinction addresses the inventory row's “hex” concern while acknowledging encoded-string lifetime.

## Limits

- JVM host test only; no Android device, heap, provider, persistent storage, OS, or production R8/signing evidence.
- The test covers `toString()` and one invalid encoded-input path, not every logger, serializer, exception, or consumer.
- Base64URL is still a representation of the credential ID and is intentionally returned by `getIdBase64Url()` for protocol use.
- This evidence applies only to the named candidate commit/tree and does not close T181/T188 or grant release, production, integration, publication, or promotion acceptance.

Verify `SHA256SUMS.txt` and run `verify_packet.py` before relying on this packet.
