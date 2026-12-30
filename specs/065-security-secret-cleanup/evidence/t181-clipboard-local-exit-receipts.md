# Historical clipboard command exit receipts

These local receipts matched the batch inventory byte-for-byte. Exit codes describe the recorded command outcome only. The associated test reports and build provenance determine whether any test ran and what it established.

| Local receipt | Exit code | SHA-256 |
| --- | --- | --- |
| `t181-clipboard-minified-api35-43e3330a-20261218/exit-code.txt` | 1 | `f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04` |
| `t181-clipboard-minified-api35-67d2e5a5-20261218/exit-code.txt` | 0 | `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` |
| `t181-clipboard-minified-api35-b4848385-20261218/exit-code.txt` | 1 | `f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04` |
| `t181-clipboard-minified-api35-b4848385-diag-20261218/exit-code.txt` | 1 | `f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04` |
| `t181-clipboard-minified-api35-b4848385-diag2-20261218/exit-code.txt` | 1 | `f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04` |
| `t181-clipboard-minified-api35-b4848385-manual-20261218/exit-code.txt` | 0 | `13bf7b3039c63bf5a50491fa3cfd8eb4e699d1ba1436315aef9cbe5711530354` |
| `t181-clipboard-minified-api35-ea096160-20261218/exit-code.txt` | 1 | `f1b2f662800122bed0ff255693df89c4487fbdcf453d3524a42d4ec20c3d9c04` |
| `t181-clipboardaudit-minified-6bc58586-20261219/retry-both-exact-apks-20261219/run-result.txt` | 0 | `0617306fd1dce6f28a5b9fe8c39584eca307532d3e235a9b5ad7c38d008d0ffe` |
| `t181-clipboardaudit-minified-6bc58586-20261219/retry-exact-apks-20261219/run-result.txt` | 0 | `2550ccd33cd631fe91904dfd0c8c4a3d30c46ce66d87836fb9ba36e6cb0b4b05` |

The manual `b4848385` attempt returned wrapper exit 0. Its local
`instrumentation-transcript.txt` reports one test and one failure in
20.286 seconds. The transcript SHA-256 is
`9a9a72a23fe78730c7de0ca1d4380cdc8408edcf1811ec626a605f60135006d2`.
The test outcome is a failure. The transcript alone does not establish
the exact installed APK or its candidate binding.
