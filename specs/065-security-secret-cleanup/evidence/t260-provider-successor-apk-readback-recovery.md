# Recovering the 0083f39d installed APK readbacks

The readback files and corresponding built APKs have identical SHA-256 digests. The original [comparison receipt](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/installed-hash-comparison-0083f39d.txt) records the installation evidence. The built APKs provide the exact readback bytes at the following paths.

| Readback | Retained APK | SHA-256 |
| --- | --- | --- |
| `installed-app-readback-0083f39d.apk` | [release-app-0083f39d-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/release-app-0083f39d-test-signed.apk) | `eaea1d88f1c50e33ce707d085db7fda6487b69779c635bc21a9dabdfffa5f76f` |
| `installed-test-readback-0083f39d.apk` | [release-test-0083f39d-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/release-test-0083f39d-test-signed.apk) | `53e54a0c8386b3bf632187f565fc2ac1a79d957dd390be603e914556912e9463` |
