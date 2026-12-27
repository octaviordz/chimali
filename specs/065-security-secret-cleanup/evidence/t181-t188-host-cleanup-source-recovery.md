# T181 and T188 host-cleanup source recovery

All 77 snapshot entries match the raw Git blobs at the repository paths in their packet binding CSVs. Each candidate path resolved to the expected blob ID, and the raw bytes matched both the binding SHA-256 and the original packet manifest. To recover a snapshot, run `git show <candidate>:<repository_path>` and compare the raw bytes with the manifest entry for `packet_path`.

| Packet bindings | Candidate | Entries |
| --- | --- | ---: |
| [t181-t188-host-cleanup-review-32647e7-20261216](t181-t188-host-cleanup-review-32647e7-20261216/source-bindings.csv) | `32647e77ce5070e9db9b0111353977c3265ce32a` | 15 |
| [t181-t188-host-cleanup-review-416438ef-20261216](t181-t188-host-cleanup-review-416438ef-20261216/source-bindings.csv) | `416438efdf0a82d6728328f59e074c9f0f565957` | 21 |
| [t181-t188-host-cleanup-review-47f91ecc-20261216](t181-t188-host-cleanup-review-47f91ecc-20261216/source-bindings.csv) | `47f91ecc4a7ca9fc607a87cdcb9b2efc17915ba3` | 21 |
| [t181-t188-host-cleanup-review-cb83f8ce-20261216](t181-t188-host-cleanup-review-cb83f8ce-20261216/source-bindings.csv) | `cb83f8ce175713ad6c289e8dd65a06d574470742` | 20 |

This records source recovery. No test was rerun and no reviewed decision was changed.

## Retained host reports

The four committed ZIPs passed their SHA-256 sidecar and CRC checks. All 36 archived JUnit reports are byte-identical to the unpacked copies and match their packet manifest. Retrieve the reports from the named ZIP rather than storing a second copy. Totals are per historical packet and can include repeated tests across candidates.

| Archive | Reports | Tests | Failures | Errors | Skips |
| --- | ---: | ---: | ---: | ---: | ---: |
| [t181-t188-host-cleanup-review-32647e7-20261216.zip](t181-t188-host-cleanup-review-32647e7-20261216.zip) | 7 | 62 | 0 | 0 | 0 |
| [t181-t188-host-cleanup-review-416438ef-20261216.zip](t181-t188-host-cleanup-review-416438ef-20261216.zip) | 10 | 80 | 0 | 0 | 0 |
| [t181-t188-host-cleanup-review-47f91ecc-20261216.zip](t181-t188-host-cleanup-review-47f91ecc-20261216.zip) | 10 | 80 | 0 | 0 | 0 |
| [t181-t188-host-cleanup-review-cb83f8ce-20261216.zip](t181-t188-host-cleanup-review-cb83f8ce-20261216.zip) | 9 | 76 | 0 | 0 | 0 |
