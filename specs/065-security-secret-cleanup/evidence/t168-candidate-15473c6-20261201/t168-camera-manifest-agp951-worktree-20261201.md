# T168 Camera Permission Manifest Merge — AGP 9.5.1 Worktree Verification

## Result

Ran `:app:processDebugMainManifest :app:processReleaseMainManifest --no-configuration-cache` successfully with AGP **9.5.1**.

- The merged **debug** manifest contains `android.permission.CAMERA` and declares `android.hardware.camera` with `required=false`.
- The merged **release** manifest contains neither the camera permission nor the camera hardware feature.

This directly verifies the packaging claim for `U-APP-DEBUG-CAMERA-MANIFEST-001` against the current candidate-equivalent app manifest and build inputs, replacing reliance on older candidate 3b merge evidence.

## Identity and limits

The command ran in checkout `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / committed tree `f3c59769b4a0892d8715ebdda6964f403516b935`, not in a clean candidate checkout. The app main/debug manifests, `app/build.gradle.kts`, settings, version catalog, Gradle wrapper properties, and `gradle.properties` were verified byte-identical to candidate `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`. Thus the evaluated manifest/build inputs are candidate-identical, but this is recorded as a worktree verification rather than a full clean-checkout run.

This verifies manifest packaging only. It does not verify runtime camera permission grant/denial, QR scanner lifecycle, camera/provider retention, or Android OEM behavior. The review row still requires independent disposition; T168 remains open.

## Artifact hashes

| Artifact | SHA-256 |
|---|---|
| `app/src/main/AndroidManifest.xml` | `FD8EAA55E0BF2EBCC99A53029FB8B57212C8CD7D7398440DB4A3C47C91CE6EAC` |
| `app/src/debug/AndroidManifest.xml` | `62F1852626000D6FD41393FDF39EA368332A6A44200FAF1F22B6945D66362FC9` |
| `app/build.gradle.kts` | `1642F981E9401B6E89DA9DCF73230FADF72541B8454B6AA5F474717C3B20E31E` |
| `settings.gradle.kts` | `4A7A9EE96E927179258AAD3E1DD9603FC96D37F7DCBD26F14763FD315F290AD7` |
| `gradle/libs.versions.toml` | `2E3A654F37E04FCB54D5B3640CA924436005306B3A504303B9DF7EDDB5F33D34` |
| `gradle/wrapper/gradle-wrapper.properties` | `06DCA6F3FC6F4D76F658C23A06F3149E9B68675510E272694AD5D32FD30CABDD` |
| `gradle.properties` | `D7CB8DE1C51369B7050FC3E4AA80A74F5AD8E921D541EB028550BB4688F1362C` |
| Merged debug manifest | `9D3F0BB9FBC2228C5008983613D05315AE32C06434116AEA2834611838CF087C` |
| Merged release manifest | `EB30C3F34283AD6099BC24910024B5A33D9A965F7F472A5B4A08CBFB729C1F8A` |
