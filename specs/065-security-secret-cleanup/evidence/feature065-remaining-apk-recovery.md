# Remaining APK recovery

These six inventory paths match retained APKs byte-for-byte. Verify the recovered file against its recorded SHA-256. LFS recovery requires the corresponding LFS objects.

| Original path | Retained artifact | SHA-256 |
| --- | --- | --- |
| `t260-provider-sync-successors-6201817c-0083f39d-20261220/installed-app-readback-first-run.apk` | [release-app-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/release-app-test-signed.apk) | `7f621224dbe2013f65d0f99fa2f57d1b26657f4e956a38aec10d61c2ab77f172` |
| `t260-provider-sync-successors-6201817c-0083f39d-20261220/installed-test-readback-first-run.apk` | [release-test-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/release-test-test-signed.apk) | `ae66f0d0d3224c393b8fb159f546046e1281a33d5ec0a3166b5ff4473bf05ef9` |
| `t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/installed-app-readback-0083f39d.apk` | [release-app-0083f39d-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/release-app-0083f39d-test-signed.apk) | `eaea1d88f1c50e33ce707d085db7fda6487b69779c635bc21a9dabdfffa5f76f` |
| `t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/installed-test-readback-0083f39d.apk` | [release-test-0083f39d-test-signed.apk](t260-provider-sync-successors-6201817c-0083f39d-20261220/packet/runtime/release-test-0083f39d-test-signed.apk) | `53e54a0c8386b3bf632187f565fc2ac1a79d957dd390be603e914556912e9463` |
| `t260-runtime-review-packet-6bc58586-20261220/artifacts/app-release.apk` | [t260-runtime-review-packet-6bc58586-20261220.zip](t260-runtime-review-packet-6bc58586-20261220.zip), member `artifacts/app-release.apk` | `a9488fc3bca4b2b2848f000973e77c4e52bd460d7486f2fe8b9785e524aea210` |
| `t260-runtime-test-signed-6bc58586-20261219/installed-target-readback-v4.apk` | [t260-runtime-review-packet-6bc58586-20261220.zip](t260-runtime-review-packet-6bc58586-20261220.zip), member `artifacts/app-release.apk` | `a9488fc3bca4b2b2848f000973e77c4e52bd460d7486f2fe8b9785e524aea210` |
