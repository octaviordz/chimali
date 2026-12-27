# T260 original runtime packet input recovery

The original runtime inputs for candidate `0083f39dbed8e97ce46216a518c3b9829a1fa10d` can be recovered at the paths below. Reconstruct copies in a scratch directory and compare their SHA-256 to the original `SHA256SUMS.txt`. Use the hydrated Git LFS file bytes for each APK.

| Original packet path | Byte-identical source |
| --- | --- |
| `runtime/installed-app-readback-0083f39d.apk` | `runtime/release-app-0083f39d-test-signed.apk` |
| `runtime/installed-test-readback-0083f39d.apk` | `runtime/release-test-0083f39d-test-signed.apk` |
| `source/BouncyCastleLoader.kt` | `Git blob at candidate path feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/crypto/BouncyCastleLoader.kt` |
| `source/ProductionProviderRegistrationTest.kt` | `Git blob at candidate path app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt` |

The APK digests match the retained build and installed-artifact receipts. The later R14 APK archive contains a different build. The two source hashes resolve directly from the candidate Git tree. These checks cover four manifest entries and preserve the original runtime provenance. They do not reconstruct the complete packet or repeat installation or execution.
