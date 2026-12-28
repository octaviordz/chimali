# Historical provider runtime evidence recovery

Eight original manifest members are available byte-for-byte in the [revision 2 evidence directory](../t260-provider-state-runtime-cdddfe92-20261219-r2/). Resolve the paths below relative to that directory and check the original manifest digests.

| Path | SHA-256 |
| --- | --- |
| `reports/host-gradle-run.log` | `1f80442ce5cc679ad3f4ba96dc03188fcca71c454f20f63e3092d02566176c42` |
| `source/d882-to-cdddfe92.patch` | `2c8ccccf238240ddad1cc278ed79c49eca75304e0f4dbf6e0e6a85d1f35d8695` |
| `apk-provenance.txt` | `396627c96c0d22f9ab7adb3ab0ed15af3b90c7fe51f1741aa1892cd36ed0136d` |
| `reports/api31-gradle-run.log` | `3f10be0c8a4a68b3b4414b4776738243a2666f00b4416f78fdf1b6d36a19339a` |
| `reports/host-regression-tests.xml` | `57054d42a31139af71bff7cd3a8761e09a084f596c8a14230ae00163bbf17c47` |
| `reports/api31-focused-logcat.txt` | `5f4d61c7e992a3cea7d9dd84eed4dc585473916d908615c00f2f53752b5a9659` |
| `reports/ktlint-run.log` | `9d1347d2e59fcb1585270cb4136fd5c2bd3291c6ee3ac682c09db4e25078bbe0` |
| `signer-public-certificate.cer` | `aacf23dab14cfcb36511e086a154a58945374a126837d8a997e969ba0436457f` |

The [original report](reports/api31-release-instrumentation.redacted.xml) and [original README](README.redacted.md) are retained with the device serial redacted. The original [reviewer instructions](reviewer-instructions.md) are retained separately from revision 2.
