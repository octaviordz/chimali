# Build/runtime provenance

- Candidate commit: `897239ae0506e24270d73831433656299e7b2a46`
- Candidate tree: `9a963dd28b52e6f5d1ca1aad656bb681686474c1`
- Parent: `195fbf758018774aa666f191879e8d61d6b97a9d`
- Checkout: clean detached worktree at the candidate commit.
- Gradle: 9.6.0 (`gradle-version.txt`).
- Java: JDK 25.0.5 (`java-version.txt`).
- Task: `:feature:fido2:assembleAndroidDeviceTest` (successful; full output in `gradle-assemble.txt`).
- APK: `com.chimali.fido2.test`, `androidDeviceTest`, `fido2-androidTest.apk`.
- APK SHA-256: `402885cc84396976ad224e23d48df85b5e6acffe09cfc27f65278b0ec889a3c5`.
- APK size: 163,336,396 bytes. APK itself is intentionally omitted from the transfer packet.
- Installed `base.apk` SHA-256 on both physical devices matched this artifact before tests; see `device-preflight.txt`.
- Candidate source snapshots and Git blob IDs: `source-bindings.csv`.
- Device identities, API levels and final radio state: `device-preflight.txt`, `device-postflight.txt`.
