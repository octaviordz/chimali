# T188 reconnect callback assertion follow-up

## Candidate binding

- Candidate commit: `0b139441ec979d312f070d50bc5c48bc1b2038aa`
- Candidate tree: `99852c63a4aacb6b9f6d125a8f028a2142a23471`
- Parent: `04afa4ca0975e0b218744989d800b4b2d386498a`
- Row: `USAGE-U-FIDO-BLE-RECONNECT-STRESS-DEVICE-TEST-OWNER-001`
- Scope: test-only improvements to reconnect callback assertions and exact-candidate paired-device observation.

This packet supplements the prior `04afa4c` packet. It does not replace it or change its historical results.

## Test-source change

The test-only commit adds a failed-status callback counter to the peer log and asserts that the client disconnect callback completed without error. The device test was built from a clean worktree at the exact candidate. The built and installed APK SHA-256 is `6f2333c69e5c015a8bae829746d82adc1e2abc972ef1ab6b0b00634d2a48e064` (163,352,780 bytes).

## Paired physical run

| Role | Device | API | Result |
| --- | --- | ---: | --- |
| Client | Nokia 5.4 | 31 | 1/1 passed; 50 connect/discover/disconnect cycles, 40.765 seconds |
| GATT peer | Motorola Moto G Stylus 5G (2022) | 33 | 1/1 passed; 240.277-second advertised window |

The peer's filtered terminal log reported `successfulConnections=1`, `successfulDisconnectCallbacks=1`, and `failedStatusCallbacks=0`. Thus, the client-side 50-cycle assertion passes, but the peer-side counters still do not corroborate 50 distinct connection callbacks. The source/test modification detects failed client disconnect callbacks; it does not explain or remove the client/peer counter discrepancy. The discrepancy remains for reviewer disposition.

Nokia Bluetooth was off before the run and was restored off afterward. Motorola Bluetooth remained on. The temporary test package was removed from both devices. Postflight confirms no test package remains.

## Verification summary

- Candidate commit/tree/parent and six source bindings are recorded in `candidate.json` and `source-bindings.csv`.
- `gradle-assemble.txt` records the successful exact-candidate Android device-test APK build. The preceding Windows file-lock failure and its idle Gradle daemon resolution are preserved in `failed-assemble-classesjar-lock.txt`.
- `scanner-nokia-api31.txt` and `nokia-filtered-logcat.txt` record the client run.
- `peer-motorola-api33.txt` and `filtered-device-logcat.txt` record the peer run and callback counters.
- `device-preflight.txt`, `nokia-bluetooth-enabled.txt`, and `device-postflight.txt` record device identity and temporary setup/cleanup state.
- `verify_packet.py` checks candidate identity, source Git blobs and hashes, APK digest/size, test results, callback counts, device state and file manifest.

## Limits

These tests establish only the observed synthetic FIDO GATT reconnect test behavior on one Nokia/API 31 client and one Motorola/API 33 peer. They do not establish a complete authenticated FIDO ceremony, corpus exchange, general Bluetooth transport reliability, production signing/R8 behavior, heap/native/provider/OS erasure, OEM-wide behavior, hosted integration, release readiness, or T188 closure. The peer's 1/1 counters leave the question of whether all 50 client cycles were separately accepted by the peer unresolved.
