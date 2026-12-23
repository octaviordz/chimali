# T188 BLE reconnect-stress evidence — candidate `04afa4c`

## Requested review

T188 / `USAGE-U-FIDO-BLE-RECONNECT-STRESS-DEVICE-TEST-OWNER-001`

Candidate `04afa4ca0975e0b218744989d800b4b2d386498a`, tree `072af7bc4a921aa6e0df1a59bbb48a2b6781f1c2`, parent `993bed845622831f87957235aec2cec60060f92e`.

The exact candidate run exercised `FidoBleReconnectStressDeviceTest#remoteFidoGattServiceSupportsFiftyDiscoverDisconnectReconnectCycles` on a Nokia 5.4/API 31 while a separate Motorola Moto G Stylus 5G (2022)/API 33 ran a test-only connectable FIDO UUID GATT peer. The client test passed 1/1 and its per-cycle assertions plus filtered Logcat report 50 connect/discover/disconnect cycles. The peer test passed 1/1, but its final server callback counters show only `acceptedConnections=1 disconnectCallbacks=1`. This discrepancy is explicitly retained: the evidence does not claim server-side callback confirmation for all 50 cycles, and the reviewer is asked whether client-side assertions suffice for the narrow claim or require further instrumentation. Both devices used the same candidate-built `androidDeviceTest` APK, with installed bytes matching its SHA-256.

## Artifacts

- `candidate.json`: candidate, devices, tests and result summary.
- `source-bindings.csv` and `source/`: six snapshots bound to candidate Git blobs and SHA-256 hashes.
- `apk-provenance.txt`, `build-info.md`, Gradle/JDK version output and complete `gradle-assemble.txt`.
- `device-preflight.txt`, final JUnit/instrumentation output and filtered app-only Logcat markers.
- `device-postflight.txt`: Nokia Bluetooth restored to its original disabled state and both temporary test packages removed.
- `motorola-peer-logcat.txt`: filtered peer and test-runner markers, including its 1/1 server-side connection/disconnection callback counts; no raw addresses.
- `prior-attempt-993bed8/`: predecessor failure and concurrent UUID discovery diagnostic, clearly excluded from the current candidate result.
- `verify_packet.py`, `make_manifest.py`, `SHA256SUMS.txt`, reviewer response template and instructions.

Run `python verify_packet.py --repository <clean Chimali checkout>`.

## Limits

One two-phone physical cohort only. The peer is synthetic and does not implement authenticated FIDO messages. Evidence covers scan, GATT connection, UUID service discovery and disconnection only. Heap/native counters are runtime observations, not retention or zeroization proof. No physical corpus, real credentials, pairing, production R8/signing, other OEMs, release, hosted integration or overall T188 closure is established. T188 remains open pending exact-row independent disposition and all other criteria.
