# Reconnect-stress follow-up run

## Candidate and build

- Candidate: `04afa4ca0975e0b218744989d800b4b2d386498a` / tree `072af7bc4a921aa6e0df1a59bbb48a2b6781f1c2` / parent `993bed845622831f87957235aec2cec60060f92e`.
- Predecessor diagnostic candidate: `993bed845622831f87957235aec2cec60060f92e` / tree `b2461cc45a662ac767e3ea98d977095cbcab81fc`.
- Build checkout: clean detached worktree at the exact candidate; Gradle `:feature:fido2:assembleAndroidDeviceTest --no-daemon --console=plain --rerun-tasks` passed. Full transcript is `gradle-assemble.txt`.
- Gradle 9.6.0, Kotlin 2.3.21, JDK 25.0.5.1, Windows 11 x64. Full version output: `gradle-version.txt` and `java-version.txt`.
- APK `com.chimali.fido2.test`, variant `androidDeviceTest`, `fido2-androidTest.apk`; SHA-256 `bc895b6997c82cafa656dd7ccebeb6ddda310353c5ecb04dda934e9ff04f7549`, size 163,352,780 bytes. The installed `base.apk` digest on both devices matched; see `apk-provenance.txt`.

## Paired physical run

The Motorola Moto G Stylus 5G (2022), API 33, ran the test-only connectable GATT peer. The Nokia 5.4, API 31, ran the existing reconnect stress test. Nokia Bluetooth was enabled for this run; its original state was off and it will be restored after test-package cleanup. The run used synthetic service/characteristic metadata only. No pairing, passkey, corpus vectors or product credentials were created.

The Nokia stress test passed `1/1`, with its client-side assertions completing 50 connect/discover/disconnect cycles. Its filtered Logcat records `cycles=50`, plus Java heap and native allocation counters; those counters are observations, not heap-retention or zeroization evidence. The Motorola peer test passed `1/1` after its 240-second advertising hold. Its final filtered Logcat records `acceptedConnections=1 disconnectCallbacks=1`, not 50/50. This is a material instrumentation discrepancy: the client test reports 50 completed cycles, while the peer callback counter records only one connection/disconnection pair. The packet does not treat the peer counters as corroboration of all 50 cycles; the reviewer is asked to assess whether the client's per-cycle connection, service-discovery and disconnect assertions are sufficient, or whether a new instrumented run is required.

Nokia Bluetooth was restored to its original disabled state after the run. The temporary `com.chimali.fido2.test` package was uninstalled from both phones; postflight records `bluetooth_on=0` and an empty package path for the Nokia, and an empty package path for the Motorola (whose Bluetooth remained enabled as before the test).

## Predecessor test-harness correction

Candidate `993bed8` supplied the first GATT peer. Its stress run failed at discovery because `FidoBleReconnectStressDeviceTest` required a remote Bluetooth name, while the privacy-preserving advertiser intentionally omits that name. While that peer was still active, the separate UUID-only discovery test passed `1/1`, and source inspection confirmed the failing callback discarded results whose name was absent. Candidate `04afa4c` changes the scanner to compare the local adapter address when available and accept name-private UUID advertisements. The failed predecessor output and diagnostic discovery pass are preserved under `prior-attempt-993bed8/`; they are not included in the current candidate's pass tally.

## Scope and limits

This is one physical Motorola/Nokia pair (API 33/API 31), one test-only unauthenticated GATT peer, and a single 50-cycle run. It validates scanner discovery, GATT connection, service discovery and disconnect—not FIDO protocol authentication, credential exchange, corpus privacy, reconnect behavior across OEMs, heap erasure, native/provider/OS retention, production signing/R8, release readiness or hosted integration. The peer test currently uses a fixed four-minute hold; if future device scheduling delays the scanner beyond that interval, rerun with synchronized starts.
