# Recovering historical 6bc58586 APK bytes

The following local APK files match members of the committed [historical runtime packet](t260-runtime-review-packet-6bc58586-20261220.zip) byte-for-byte. Extract the indicated member and verify its SHA-256. This documents artifact recovery. The historical runtime disposition remains recorded in the original packet.

| Local evidence path | Archive member | SHA-256 |
| --- | --- | --- |
| `t260-runtime-review-packet-6bc58586-20261220/artifacts/app-release-androidTest.apk` | `artifacts/app-release-androidTest.apk` | `e1ed6d3f9420551fc6ad8fb201f602c2a4c0ff9cf2044ab90b81fddaad76b6b8` |
| `t260-runtime-review-packet-6bc58586-20261220/artifacts/app-release.apk` | `artifacts/app-release.apk` | `a9488fc3bca4b2b2848f000973e77c4e52bd460d7486f2fe8b9785e524aea210` |
| `t260-runtime-test-signed-6bc58586-20261219/installed-target-readback-v4.apk` | `artifacts/app-release.apk` | `a9488fc3bca4b2b2848f000973e77c4e52bd460d7486f2fe8b9785e524aea210` |
| `t260-runtime-test-signed-6bc58586-20261219/installed-test-readback-v4.apk` | `artifacts/app-release-androidTest.apk` | `e1ed6d3f9420551fc6ad8fb201f602c2a4c0ff9cf2044ab90b81fddaad76b6b8` |
