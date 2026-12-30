# Historical runtime attempt APKs

These installed APK readbacks match both build and readback digests recorded for the first three attempts in the [sealed runtime packet](../t260-runtime-review-packet-6bc58586-20261220.zip). The historical run outcomes are recorded in that packet.

| Readback | Packet receipt | SHA-256 |
| --- | --- | --- |
| [installed-target-readback.apk](installed-target-readback.apk) | `runtime/attempt-v1-installed-hashes.txt` | `5317ab455f87e5d0097dab40602dea95e59a525550444b01a3a5be775a6e29ff` |
| [installed-test-readback.apk](installed-test-readback.apk) | `runtime/attempt-v1-installed-hashes.txt` | `64938168c0ec3727939b3f4fa2600816b4f4e750a3e1b0f73d989f2696863b3d` |
| [installed-target-readback-v2.apk](installed-target-readback-v2.apk) | `runtime/attempt-v2-installed-hashes.txt` | `2aec4898b75b85a162aa22f96c54976bd52b572d8986a922c3415561d656596c` |
| [installed-test-readback-v2.apk](installed-test-readback-v2.apk) | `runtime/attempt-v2-installed-hashes.txt` | `17f245e20b83247cf0b79bec9b03d26c119d622a097240d60dde4e0d772a5d09` |
| [installed-target-readback-v3.apk](installed-target-readback-v3.apk) | `runtime/attempt-v3-installed-hashes.txt` | `f00924d5a8f8fdcd9619a59623843146f8f476f407cb166d0bd94f152763495c` |
| [installed-test-readback-v3.apk](installed-test-readback-v3.apk) | `runtime/attempt-v3-installed-hashes.txt` | `f68ec7b68c5aab5b1f633c47d193da66c1426798c92e31cd39f11fc3c7f68e74` |

## Local exported test certificates

The four local files each contain one public PEM certificate. The table
records its file hash and DER certificate fingerprint. The match column
compares certificate identity with the sealed packet certificate. These
exports alone do not establish the signing identity of any APK.

| Local certificate | PEM SHA-256 | DER SHA-256 | Matches sealed packet certificate |
| --- | --- | --- | --- |
| `local-test-certificate-v2.pem` | `7e325157869f4cd1698c63b5f8e4ce5778d3514d8d2bc23be08ecf169e53654f` | `d603791782ed3f848f65ea7b76b02ea9e4c9c9084458161cf2c7ad741f89d26a` | No |
| `local-test-certificate-v3.pem` | `dc9667e8454858600fd91311d0f72d1b7b51a1cff3b36a304b2b7335188d9851` | `efeeadf9c2b0e22b49d8abfa59b0d53782ab2c647ee81ad8419da0fe15d3cac8` | No |
| `local-test-certificate-v4.pem` | `83515d31ec6ce0504e87e9fda1bd2354fe181e1fad0deadef4ab00da9d79d188` | `4985936c14a971406f6e14a41a9e87a050bbb75b911a2cfae3e2aaf8cd231b5d` | Yes |
| `local-test-certificate.pem` | `fb0b7d86ff3e16ef7bf9befc5570d107287ecca46a850eda455f844587b3624a` | `5bd518c21ed494e7d495a25edbb9ab99032ba02bbea33a3e3f8bb366c80a9f73` | No |
