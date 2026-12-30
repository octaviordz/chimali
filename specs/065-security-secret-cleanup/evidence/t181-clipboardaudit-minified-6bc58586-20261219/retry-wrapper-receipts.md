# API 35 minified clipboard retry receipts

These local wrapper receipts supplement the [failure analysis](failure-analysis-20261219.md). Both retry tests failed their publication assertion. The wrapper exits record command completion.

| Local receipt | Recorded value | Original SHA-256 |
| --- | --- | --- |
| `retry-both-exact-apks-20261219/run-result.txt` | `exitCode=0 completedAt=2026-12-18T23:45:42.1976455-06:00` | `0617306fd1dce6f28a5b9fe8c39584eca307532d3e235a9b5ad7c38d008d0ffe` |
| `retry-exact-apks-20261219/run-result.txt` | `exitCode=0 completedAt=2026-12-18T23:43:19.1490516-06:00` | `2550ccd33cd631fe91904dfd0c8c4a3d30c46ce66d87836fb9ba36e6cb0b4b05` |
| `retry-exact-apks-20261219/run-start.txt` | `Started 2026-12-18T23:43:16.2780806-06:00` | `8317d2ef00ec26b9c1dffcdadbd63617720fd7763b67da3b2d1f76f4de78b12c` |

The two local `filtered-logcat.txt` captures overlap. The first contains
the `bc49d629` publication failure marker. The second contains markers
for both `bc49d629` and `8048f188`. Use the run IDs when comparing the
logs so the repeated marker is counted once.

| Local log | SHA-256 |
| --- | --- |
| `retry-exact-apks-20261219/filtered-logcat.txt` | `221c10c8e7ed22467b74304dba5b9395702ddd02ca9bf26f8f9e8418b98d40c0` |
| `retry-both-exact-apks-20261219/filtered-logcat.txt` | `4a317090fa91c889f3c4039865d16103ba58bc067706e8a6d12f4d4a63e91a28` |
