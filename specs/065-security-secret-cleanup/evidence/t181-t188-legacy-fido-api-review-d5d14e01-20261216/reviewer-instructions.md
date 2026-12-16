# Independent reviewer instructions

Please review this focused supplement against the exact candidate commit/tree recorded in `candidate-and-run.txt`.

1. Verify `SHA256SUMS.txt` before relying on any packet file. Run `python verify_packet.py --repository <candidate-checkout>` to confirm candidate identity and every copied source against its committed Git blob.
2. Confirm your reviewer identity and whether you authored either the original T188 response or the T181/T188 implementation changes. If you did, disclose that and do not present the response as independent.
3. Complete all four rows in `review-response-template.csv`. Preserve the row IDs and order; provide separate T181 and T188 dispositions, a rationale, and precise limitations.
4. Assess the repository API, service API and service implementation individually. The ownership test is host-only, uses synthetic data, and confirms that a collector can erase the transferred mutable credential and that cancellation propagates through both adapters. It does not establish cleanup by every production consumer, producer cleanup after successful transfer, device/UI behavior, or zeroization beyond the asserted character buffers.
5. Assess `USAGE-U-FIDO-LOG-WRITER-002` separately. The logging reports are host-only and test a capturing delegate and test filesystem; they do not establish Android logcat/system destinations, production configuration, R8 behavior or device-specific filesystem behavior.
6. Treat the legacy registration test as evidence only for its explicit fail-closed behavior. It is not evidence for flow ownership.
7. Return the completed CSV, reviewer identity/independence statement, written rationale, and a SHA-256 manifest for every returned file. Do not infer T181/T188 closure, production/release acceptance, hosted integration, promotion, or publication from this packet.
