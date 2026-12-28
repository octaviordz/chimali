# Recovering the 0083f39d provider source snapshots

The two source snapshots in the [provider successor packet manifest](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/SHA256SUMS.txt) match the original Git blobs byte-for-byte.

Use commit `0083f39dbed8e97ce46216a518c3b9829a1fa10d` (tree `8c2c7f96c1785a25970fbe778199ecb56476cfd0`) with the paths below. Verify the SHA-256 of the raw blob bytes before using a recovered snapshot.

| Packet member | Candidate path | SHA-256 |
| --- | --- | --- |
| `source/BouncyCastleLoader.kt` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` | `1f59cec9548d078c33dcb716bd9cb5523cec830621af3047cf8f25587b040a09` |
| `source/ProductionProviderRegistrationTest.kt` | `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt` | `fff7568130098aa4acef2c20ef42a71d129ebba03e0acc81519a545689d6f1fe` |

This verifies the two source entries only. The runtime evidence and APK provenance remain subject to their recorded limits.
