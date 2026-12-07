# Candidate-bound HMAC / CTAP boundary evidence

This map binds host-test evidence to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a`, tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`, and capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. Run `py -3 verify-hmac-secret-boundary.py` from this directory.

The candidate contains a local `CredentialBoundHmacDeriver` used by PRF derivation. It is not the removed `HmacSecretProcessor` CTAP protocol implementation. CTAP `hmac-secret` remains unsupported: the assertion extension provider returns no output and GetInfo does not advertise it. Host tests also exercise a signed assertion with no extension output and response framing that does not append unsupported extension data.

The crosswalk records candidate source-tree hashes, candidate source-inventory hashes where applicable, JUnit hashes, counters, and the exact relevant test cases. Four suite reports are supplemental context beyond the direct `CredentialBoundHmacDeriverZeroingTest` mapping in row `U-FIDO-HMAC-PROCESSOR-OWNER-001`; they do not change `matching_suite_count`, reviewer-owned CSV cells, or row dispositions. The tests are host-only. They do not establish CTAP interoperability, live HID behavior, production signing/R8, JCA/provider copy erasure, or heap-wide zeroization.
