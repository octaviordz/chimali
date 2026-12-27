# T181 consent repository API evidence recovery

Both original archives passed SHA-256, ZIP CRC and internal manifest verification. Each source table identifies raw Git blobs that can be recovered with `git show <candidate>:<path>`. Those bytes match the original source snapshots and their SHA-256 values.

| Binding table | Candidate | Source entries | Retained execution |
| --- | --- | ---: | --- |
| [t181-user-consent-repository-api-source-followup-099d315-20261218](t181-user-consent-repository-api-source-followup-099d315-20261218/source-bindings.csv) | `099d315f36e85ce55b224a3b1ffa3fe527c065b9` | 7 | Source-only packet |
| [t181-user-consent-repository-api-followup-8c8dddd-20261218](t181-user-consent-repository-api-followup-8c8dddd-20261218/source-bindings.csv) | `8c8dddd564f032ef61031989234a6e0c58d6c09c` | 7 | 9 tests, 0 failures, 0 errors, 0 skips |

The retained XML matches the archived report byte for byte. The original packet records unrelated checkout changes, so the test result retains its historical build-input limitation. No test was rerun.
