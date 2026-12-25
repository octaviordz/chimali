# Reviewer instructions — T181 consent repository API ownership

Candidate: `8c8dddd564f032ef61031989234a6e0c58d6c09c` / tree `391f12006850df34403c5d6e980af4f2251a96dc`.

1. Verify the outer ZIP CRC and `SHA256SUMS.txt`.
2. Run `verify_packet.py --repository <repository>` from this packet directory. Confirm exact source blob and digest bindings.
3. Confirm whether you authored or materially contributed to the implementation or tests. Disclose prior participation and actual conflicts.
4. Assess T181 technical adequacy for `USAGE-U-FIDO-USER-CONSENT-REPOSITORY-API-001`: explicit borrow/transfer/erase contract, production callsites, success/failure input assertions, and independence of owners across flow emissions.
5. Assess T207 evidence mapping separately: exact candidate, committed source/test blobs, selected Gradle task, JUnit XML and manifest. Note that the checkout was dirty and the test was host-only.
6. Return distinct T181 and T207 dispositions, rationale, limitations, evidence references, reviewer identity/role, independence statement and SHA-256 manifest. Do not transfer prior decisions, alter the historical no-caller record, or infer T188 closure or release/production/integration acceptance.
