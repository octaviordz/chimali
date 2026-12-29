# Feature 065 independent review dispatch — T248/T249/T250

Date: 2026-12-17

This dispatch adds three candidate-specific requests. Review each child packet as sealed and keep each decision bound to its own register, row, commit, tree and evidence. Do not amend or overwrite historical ledgers or packet contents.

## Reviewer eligibility

Disclose reviewer identity, role, date, prior participation and conflicts. Confirm non-authorship of the implementation and tests relevant to each packet. Under the project owner's current rule, prior assessment participation alone is not disqualifying; actual conflicts and implementation/test authorship remain disqualifying. If cross-session authorship cannot be confirmed, label the response supplemental and do not count it as formal independent review.

## Required handling for every packet

1. Verify the listed ZIP SHA-256, ZIP CRC, internal `SHA256SUMS.txt`, and the included packet verifier before assessing.
2. Preserve the sealed packet. Write the response to a separate location.
3. Complete every reviewer field in the packet's response template; keep packet-owned columns and row order unchanged.
4. For each requested scope, provide a separate disposition, evidence-based rationale, limits and follow-up requirements.
5. Return the completed response, findings/disposition document, and SHA-256 manifest. Do not infer release, production, hosted integration, promotion or task closure.

## T248 — R5 rejected-row remediation reassessment

Packet: `evidence/t206-r5-technical-followup-review-a221f970-20261217.zip`

ZIP SHA-256: `237b935fa17c3ace5761e72abbcdc47fa1ab724ebfe7cecf59f40d53d5c2c914`

Internal manifest SHA-256: `1e72a765f736ceaeab75506b5aaa37f45c528b9ff3430fc52b2b69265c204b4e`

Candidate: commit `a221f970f60c568bbf46b35ce3bb38351773e84f`, tree `0b3ef4530e17c46d3f169801951a92052416a578`.

Run `verify_manifest.py` and `verify_candidate.ps1 -Repository <checkout>` from the packet. Both were rerun successfully before dispatch; seven source snapshots, three host JUnit reports (15/15, 1/1 and 18/18) and the recorded local-CI pass were verified. ZIP CRC also passed.

Give separate decisions for:

- T181 `USAGE-U-FIDO-MLDSA-CROSS-ENGINE-RESOURCE-001`: test-owned buffers on success/failure; distinguish them from immutable/provider-owned data and key destruction.
- T188 `USAGE-U-FIDO-BLE-PHYSICAL-CORPUS-CLIENT-PRIVACY-001`: generated corpus/frame/response/notification buffer cleanup; distinguish host evidence from physical Bluetooth stack/provider/OS copies and the unrun physical corpus.
- T188 `USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001`: host identity removal on disconnect/replacement and Bluetooth-unavailable handling; distinguish these checks from a physical pairing/reconnect ceremony.

The packet discloses dirty-worktree test execution before commit and no physical BLE corpus/reconnect run. It does not ask for a disposition on its extra clipboard test.

## T249 — home request observer lifecycle

Packet: `evidence/t181-home-request-observer-compose-2da866a-20261217.zip`

ZIP SHA-256: `b44937e28aa91fac2d7c7f177650f765bf7c62e410cb6534245f2d38957370d5`

Internal manifest SHA-256: `87660e2cffe9e9a88f51e610630e20f8fa0e7f29136aa013c75a4c68d815f1a1`

Candidate: commit `2da866a8d65947f6431cc996828a408eca129718`, tree `2806dd6184c2769d788df527f4c4d64a43dd46c2`.

Run `verify_packet.py --repository <checkout>`. It passed and verified the exact candidate/tree and four source snapshots. ZIP CRC passed. The Compose/device-test source compiled but instrumentation was not executed because ADB could not start/connect on ports 5038 or 5037.

Review T181 `USAGE-U-SEC065-FIDO-015-HOME-REQUEST-OBSERVER`. Determine whether the test source adequately covers simultaneous registration/authentication, registration priority, lifecycle stop/resume replay, completion and replacement. State explicitly whether an API 35 run is required for disposition. If runtime is required, keep it unresolved until an authorized device/emulator run is available. Do not transfer this T181 disposition into T188 or another candidate.

## T250 — connected-host transport state redaction

Packet: `evidence/t188-connected-host-transport-b1cded2-20261217.zip`

ZIP SHA-256: `bb07a8fc70455e81f3bed6f96d1f8027c6c8ecb73ee6d4c722a3b5091b9eab81`

Internal manifest SHA-256: `b5edec9520af6eb78b308e4851cdd3a50be6dbfc65319c7e93d41953ec8857c0`

Candidate: commit `b1cded2d8976bfdf0e3d50299f869352059122f6`, tree `1184fbb1a4a0899936b17f6b998759713de4803f`.

Run `verify_packet.py --repository <checkout>`. It passed and verified the exact candidate/tree, two source snapshots and the host JUnit report (19/19); ZIP CRC passed.

Review T188 `USAGE-U-FIDO-CONNECTED-HOST-TRANSPORT-001`. Decide whether fixed `toString()` output and synthetic host replacement/error/disconnect assertions support a bounded formatting/current-state disposition. State separately whether real Bluetooth callbacks, runtime diagnostic sinks, physical devices or release evidence are required for the broader row. The state continues to expose the active device and error through typed properties. Do not infer full T188 closure.

## Return and reconciliation

Return three separate candidate-bound decisions (or a clearly itemized response with one separate section per packet), all requested rationales/limitations, and a manifest. The implementation agent will verify reviewer eligibility, exact IDs/order, unchanged packet-owned fields, populated reviewer fields, candidate identities, report/artifact hashes and the response manifest before updating any tracking record. The current task entries remain open pending that verification and any required runtime evidence.
