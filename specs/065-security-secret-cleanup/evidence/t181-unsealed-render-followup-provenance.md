# Unsealed credential render follow-up reports

Both local reports match their inventory digests. Neither has a packet manifest. The generic installed APK receipt has the same bytes in both folders, while the local instrumentation APK digests differ. Candidate-bound execution remains Unverified for both reports. The [sealed credential-render follow-up](t181-credential-render-followup-099d315-asus-api35-20261218/SHA256SUMS.txt) has separate evidence and verification.

| Local evidence directory | Report SHA-256 | Local test APK SHA-256 | Generic installed APK receipt digest |
| --- | --- | --- | --- |
| `t181-credential-component-render-asus-api35-followup-099d315-20261218` | `72bef363add66c73fbc9b632fc5f897cd18831e619b2274ecdc9a9801d818024` | `2a2eaff3d24b6654b2408ded2a65dd7da284241c1877144ed369652ce609f7ea` | `e9938a11cab3f718c1f9a486a2c9fd6e57b2123418d0844f370e53d7c96061d8` |
| `t181-credential-component-render-asus-api35-followup-20261218` | `c43451dc6230684a72f5deb0672e4a33bf77b3ee777900ee77578c22e97b526a` | `4300d83ad079f6c83002d059bb0465d6697c9b8b4257be0341e0e442879c0584` | `e9938a11cab3f718c1f9a486a2c9fd6e57b2123418d0844f370e53d7c96061d8` |

Both XML files report one test with zero failures, errors, and skips.
The `099d315`-named directory also retains a frame-count receipt
(SHA-256 `9bdd8574fb8bfc4f95e0d647d25e800d0c1a7f36ac9ba9f58dd0a3581efcf6a0`)
and an installed test APK hash receipt
(SHA-256 `b79621e1f554e56ecfd90d827c5b542bec3ea164825d57539e41713e6ddd3510`).
These are hashes of the receipt files. The dedicated installed test APK
receipt in the `099d315` folder records the same digest as the local
`fido2-androidTest.apk` (`2a2eaff3...`). The generic installed APK receipt
(`e9938a11...`) is a separate record. The test package path identifies
`com.chimali.fido2.test` in the `099d315` folder and
`com.chimali.fido2.explore07.test` in the other folder. This comparison
clarifies artifact roles. The two unsealed reports still lack complete
candidate and execution provenance.

## Local capture measurements

The `099d315`-named local log contains one `T252_RENDER` marker
reporting 305 frames during synthetic scrolling. The other local log
contains no `T252_RENDER` marker. Both Gradle transcripts report build
success. These observations stay scoped to the unsealed captures. The
sealed follow-up reports a separate 312-frame traversal.

| Local capture | Device log SHA-256 | Gradle transcript SHA-256 |
| --- | --- | --- |
| `followup-099d315` | `f8c404e0edd3a59cd485d8203cf8c5a913789ee177fe694296d0071d41a570f9` | `8106b982ddd9e046bdcf595ea936cd32cbddf2a3703b05b223d38f05caaac1b1` |
| `followup` | `c7851ab9c4865c1402df9b665c01de12634a873241ebfbfaf312789cc9177ad2` | `633110fa3c3ea4d22babbb606724eb6c810fb8cc34e21a96fb78cf50b4cab040` |

## Original APK receipt files

The hashes below identify the local receipt files. The two generic
installed APK receipts are byte-identical. The original installation
paths remain local.

| Local evidence directory | Receipt | Receipt SHA-256 |
| --- | --- | --- |
| `t181-credential-component-render-asus-api35-followup-099d315-20261218` | `installed-apk-hash.txt` | `670cf0140779496039e3bba64d1a95cc141f73d477e4059442d7d1e598c6f44a` |
| `t181-credential-component-render-asus-api35-followup-099d315-20261218` | `installed-test-package-path.txt` | `f4c42201e48942c3d50a817ab62dd09ef2c77177427a8609d6d0906cb346210b` |
| `t181-credential-component-render-asus-api35-followup-099d315-20261218` | `local-apk-hash.txt` | `33245873eb6ad72b5639f74d8fe5050db98186246ae3604135992fbf6a5dbc00` |
| `t181-credential-component-render-asus-api35-followup-20261218` | `installed-apk-hash.txt` | `670cf0140779496039e3bba64d1a95cc141f73d477e4059442d7d1e598c6f44a` |
| `t181-credential-component-render-asus-api35-followup-20261218` | `installed-package-path.txt` | `b20eeb448c17cd453624489b60f1a741cd3c8eff692aae8bf182c2316a446ce1` |
| `t181-credential-component-render-asus-api35-followup-20261218` | `local-apk-hash.txt` | `b12d5aae1920205a873a7062fdd47d4998890d00bdddfd9b3a5a96f498345383` |
