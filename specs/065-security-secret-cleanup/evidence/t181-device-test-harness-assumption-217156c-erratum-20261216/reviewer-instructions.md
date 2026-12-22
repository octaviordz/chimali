# Bounded review instructions — R5-01 source SHA-256 erratum

Review this erratum against the sealed original device-test evidence directory `t181-device-test-harness-assumption-217156c-20261216`.

1. Verify `SHA256SUMS.txt` and run `python verify_erratum.py --repository <checkout> --original-packet <original-packet-directory>`.
2. Confirm the original packet directory and its manifest were not modified. The erratum intentionally does not copy the large APK or runtime evidence.
3. Confirm `source-bindings.csv` keeps Git blob `5c60dc35a62edc4db22c30ad94e1051ddce0f40a` separate from SHA-256 `d96fa3d2ada100c060c364fbba86eb3de6a210bec269dbb070927b67c596fdca`.
4. Confirm the verifier checks both values and that `test_verify_erratum.py` rejects substituting the Git blob ID into the SHA-256 field.
5. Return a bounded disposition for R5-01, reviewer identity/role, independence statement, rationale and limitations with a SHA-256 manifest. Do not re-review or broaden the prior T181 disposition, count the trace-disabled skip as a successful workload, or infer T181/T188 closure, release or production acceptance.
