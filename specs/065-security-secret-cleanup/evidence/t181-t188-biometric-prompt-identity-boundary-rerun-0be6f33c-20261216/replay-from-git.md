# Replay from committed evidence

Copy the files listed in [the manifest](SHA256SUMS.txt) into a separate directory with the manifest. Use the committed [predecessor archive](../t181-t188-biometric-prompt-identity-boundary-review-3e25fec8-20261216.zip) under the manifest filename `original-zero-test-review-packet-3e25fec8.zip`. Verify the raw bytes, then run `python verify.py --repository <checkout>` from the reconstructed packet.

A replay assembled from Git passed the packet verifier. It verified the predecessor packet, candidate identity and retained API 35 report.

```text
PASS: exact candidate 0be6f33caa257dce4947f9464c13d3e8f3302b5b / tree 17bce5c8deded8e50fbaebe7bd5aa743b3a1053d; API 35 focused test 1/1
```
