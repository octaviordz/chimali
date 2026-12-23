# T188 BLE discovery peer run — candidate `897239a`

## Scope

- Register / row: T188 / `USAGE-U-FIDO-BLE-DISCOVERY-TEST-STATE-001`.
- Candidate: `897239ae0506e24270d73831433656299e7b2a46` / tree `9a963dd28b52e6f5d1ca1aad656bb681686474c1`.
- Parent: `195fbf758018774aa666f191879e8d61d6b97a9d`.
- Requested disposition: candidate-specific review of whether the bounded physical FIDO service UUID advertisement and discovery assertion resolve or narrow this row.

This evidence is limited to a test-only Nordic BLE advertiser running on a separate physical phone and the existing FIDO service UUID scanner test. It does not establish a GATT connection, authenticated peer behavior, physical corpus transport, reconnect stress, key/credential privacy, or the broader T188 disposition.

## Build and provenance

The candidate was checked out detached in a clean worktree at the exact commit/tree above. `:feature:fido2:assembleAndroidDeviceTest` passed with Gradle 9.6.0 and JDK 25.0.5. The test APK is `com.chimali.fido2.test`, variant `androidDeviceTest`, SHA-256 `402885cc84396976ad224e23d48df85b5e6acffe09cfc27f65278b0ec889a3c5`, size 163,336,396 bytes. The installed `base.apk` hash queried on each phone matched this build. The APK binary is omitted from this packet due to its size; `apk-provenance.txt`, build output metadata, Gradle transcript, and device-side digest observations are included.

Five source snapshots are included. `source-bindings.csv` records their candidate Git blobs and SHA-256 digests; the verifier compares them to the exact candidate commit.

## Physical run

The Motorola Moto G Stylus 5G (2022), Android 13/API 33, ran `FidoBleDiscoveryPeerDeviceTest` with `runFidoBleDiscoveryPeer=true`. It advertised the FIDO service UUID for 20 seconds and passed 1/1. The Nokia 5.4, Android 12/API 31, ran `FidoBleAdvertiserDiscoveryDeviceTest#activeAuthenticatorAdvertisesTheFidoServiceUuid` during that interval and passed 1/1 in 0.947 seconds.

Final-run timestamps in device logcat establish overlap: Motorola advertiser `READY` at 05:34:01.136 and `STOPPING` at 05:34:21.138; Nokia scanner test started at 05:34:06.628, registered scanner status 0 at 05:34:06.702, and finished at 05:34:07.563. Full instrumentation summaries and the filtered logcat records are included.

## Radio setting and cleanup

At the start of this investigation, the Nokia's global Bluetooth setting was off (`bluetooth_on=0`) and its adapter reported `BLE_ON`; that configuration produced no scan results. Bluetooth was temporarily enabled on the Nokia for the successful paired run and restored afterward to `bluetooth_on=0` / `BLE_ON`. The Motorola remained enabled throughout. The test package was absent before the testing session, installed for these tests, then uninstalled from both devices. Postflight confirms no test package path remains.

`attempt-history.md` separates earlier diagnostic failures from the final successful run. One failure occurred because the scanner began after the peer's 20-second hold had ended. Those attempts are excluded from the final 1/1 result.

## Verification

Run:

```powershell
python verify_packet.py --repository <clean Chimali checkout>
```

This verifies the packet manifest, exact candidate/tree, five Git source bindings, build/APK identity, the two final instrumented outcomes, and post-test device cleanup records. The outer ZIP CRC and its sidecar digest should also be checked after transfer.

## Limitations

- Two physical devices were required for the advertiser/scanner roles; this is not an API-level comparison.
- The test observes the service UUID in scan results only; it does not connect to a GATT server or test a FIDO ceremony.
- One Motorola/Nokia pair and one successful run are represented.
- The peer advertises the production FIDO service UUID from a test-only test APK; this does not validate production signing, release R8, OEM-wide behavior, or BLE security/privacy beyond this narrow discovery assertion.
- T188 remains open pending this exact-row independent disposition and all other unresolved rows and gates.
