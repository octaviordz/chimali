# Erratum: T181 device-test source hash metadata

This versioned erratum corrects only the `sha256` value for the source binding in the sealed packet `t181-device-test-harness-assumption-217156c-20261216`. The original packet is intentionally unchanged and remains the authoritative runtime evidence.

The original CSV repeated the Git blob SHA-1 (`5c60dc35a62edc4db22c30ad94e1051ddce0f40a`) in its SHA-256 column. The corrected values are Git blob `5c60dc35a62edc4db22c30ad94e1051ddce0f40a` and file SHA-256 `d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca`.

Run `python verify_erratum.py --repository <checkout> --original-packet <sealed-packet-directory>`. This verifies the sealed packet using its original verifier, verifies the corrected binding against the exact candidate source, and checks a negative fixture that substitutes the blob ID into the SHA-256 column. No APK or runtime evidence is duplicated here.
