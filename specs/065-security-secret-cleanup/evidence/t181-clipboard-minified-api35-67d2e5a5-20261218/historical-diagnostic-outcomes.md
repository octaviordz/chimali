# Historical API 35 clipboard diagnostic outcomes

These local diagnostic runs predate or supplement the sealed candidate packet. The table records runner summaries and original transcript hashes. The receipt does not establish the exact installed APK, candidate identity, production behavior, or why a test failed.

| Local diagnostic directory suffix | Runner summary | Transcript SHA-256 |
| --- | --- | --- |
| `fields` | `Tests run: 1,  Failures: 1` | `99c29828f0a1f1784afa57e71cd2b4e31a3be7c50da834322d5e3b38de5031f3` |
| `function` | `Tests run: 1,  Failures: 1` | `789488cd6e2cdfd56a94dab2d793304fa84a64595a8d8102cde93b607e2e95ab` |
| `hierarchy` | `Tests run: 1,  Failures: 1` | `0a4436c6748dac10a0d47bf500c2dc655a53fa297fca177cee3e25a076a60824` |
| `normal-token` | `OK (1 test)` | `4c136b83a88246d3db59439904814d615ca8c648306eb0aefdac733d6931bce5` |
| `provider` | `Tests run: 1,  Failures: 1` | `a7603310e4c1dd7550c3e03a2af3ed45b63303bd3f6efc73991ce95a161f3bc2` |

## Earlier Gradle attempts

Each local transcript reports failure of
`:app:connectedClipboardAuditMinifiedAndroidTest` and wrapper exit 1.
The suffix identifies the local evidence directory. These receipts do
not independently bind the installed APKs or establish a common cause.

| Local directory suffix | Gradle elapsed time | Transcript SHA-256 |
| --- | --- | --- |
| `43e3330a` | 1m 28s | `03b9ade29e800dd42ba1226ae0abe414da10c83c49ccb687064c1090c9a7313e` |
| `b4848385` | 1m 25s | `6fe171caca09e8d5ab0d5699adc020da198edb4f8658e4a63d8a2824924ddbc4` |
| `b4848385-diag` | 1m 28s | `c53385df20281c2031e4ab5cc53df936fa1c5221a9e91f9a9227d589258c4203` |
| `b4848385-diag2` | 50s | `4048fab91375b6763018343c9ed1fe34e6f0745463063ce3474f1594732a0aff` |
| `ea096160` | 1m 36s | `cf58e61ad89b6e0e392e91ba837945d3b93929a0668db0e3042986834a89b8b9` |

## Installation transcripts for the five diagnostics

All five installation wrappers returned exit 0 and their transcripts
reported Gradle build success. The runner outcomes above separately
record four test failures and one pass. Installation success does not
bind the exact installed APK or establish a passing test.

| Local directory suffix | Gradle elapsed time | Install transcript SHA-256 |
| --- | --- | --- |
| `fields` | 2m 10s | `50d92309cbe4e7120b2b04840f107bf5594a6b5ef78c0f182c816b04b022d1bf` |
| `function` | 2m 8s | `eacd2ac60d3213b5045e088c80526f00fdfa5fde639beebdfad8ab7280e07097` |
| `hierarchy` | 2m 17s | `6927554c226c32d71a38db321ab881027a355d30456e28434af639fb021a1bd2` |
| `normal-token` | 2m 10s | `50d92309cbe4e7120b2b04840f107bf5594a6b5ef78c0f182c816b04b022d1bf` |
| `provider` | 3m 4s | `b39a20cee7d4c157c24ac7488a241802838a1ab18f87d28ba0e5ada862f32018` |
