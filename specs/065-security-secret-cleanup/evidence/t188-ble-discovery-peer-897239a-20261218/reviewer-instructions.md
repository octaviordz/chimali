# Independent reviewer instructions

1. Verify `SHA256SUMS.txt` and the ZIP CRC. Run `python verify_packet.py --repository <clean Chimali checkout>`.
2. Confirm the packet binds to T188 row `USAGE-U-FIDO-BLE-DISCOVERY-TEST-STATE-001`, candidate `897239ae0506e24270d73831433656299e7b2a46`, tree `9a963dd28b52e6f5d1ca1aad656bb681686474c1`, and parent `195fbf758018774aa666f191879e8d61d6b97a9d`. Check each source snapshot against its Git blob and the recorded APK digest.
3. Assess only the bounded claim that an independently running physical advertiser emitted the FIDO service UUID and the candidate-bound scanner test observed it on another physical device. Confirm the final advertiser/scanner timestamps overlap and both final instrumentation summaries report `OK (1 test)`.
4. Review `attempt-history.md`. Do not count earlier diagnostic failures as the final run: the Nokia's Bluetooth setting was off during the initial attempts, and a later scanner started after the advertiser's 20-second hold had expired. The successful run used the Motorola as advertiser, the Nokia as scanner, with Nokia Bluetooth temporarily enabled.
5. Decide whether this evidence resolves or narrows the T188 row. State any remaining requirement. The packet does not demonstrate GATT connection, authenticated FIDO transport, corpus exchange, reconnect stress, production runtime, or broader T188 acceptance.
6. Disclose independence from implementation/test authorship, prior participation, and conflicts. Return a completed one-row `review-response-template.csv`, rationale, limitations, remaining evidence, and SHA-256 manifest.

Do not transfer this disposition to T181, T207, T248, T252, another candidate, or any other row. Preserve the R15/R16 records and all historical reviews. Do not infer overall T188 closure, production/release acceptance, hosted integration, publication, or promotion.
