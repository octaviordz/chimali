# Candidate 9321715 synthetic clipboard supplement — API 29

**Candidate:** `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
**Device:** Physical Xiaomi Mi A2, Android 10 / API 29 (`2ac6876`)
**Variant:** Isolated `clipboardAudit` debug target and separate metadata-only observer APK

## Observations

| Case | Result | Independent observation and cleanup |
| --- | --- | --- |
| Scheduled cleanup | Passed | After the 30-second scheduled attempt, observer classified the clipboard as absent. |
| Ordinary process termination | Observed | Timing was verified; the synthetic marker remained after the scheduled deadline (`sensitiveFlag=true`). The observer then cleared only its owned marker and verified absence. |
| Force-stop / process death | Unverified for app cleanup | The synthetic marker remained (`sensitiveFlag=true`) and no target terminal cleanup outcome was observed. The observer then ownership-checked and cleared its marker, verifying absence. |
| Clipboard replacement | Passed for safe-skip behavior | Target reported `SkippedOwnershipUnavailable` with verified timing. Observer confirmed the synthetic replacement remained (`sensitiveFlag=true`), then ownership-checked cleanup removed only its synthetic marker and verified absence. This does not claim target automatic removal. |

All four receipts report successful harness cleanup. `receipt_sha256` records the raw capture digest for the original three runs; those raw files remain in restricted local storage. `packet_receipt_sha256` records the digest of the sanitized receipt included here and is the digest verified against this packet. For the replacement run, captured and packet receipt digests are identical. APK/source/controller hashes, device fingerprint, and package-removal status are listed in `clipboard-evidence-manifest.json`. The replacement run uses the corrected controller/classifier; per-run hashes identify it separately from the three earlier runs. Receipt scans found no 64-character token literal; clipboard text and the random ownership token are not included.

## Scope and limits

These synthetic observations are candidate-bound but cover only one physical API 29 handset and a debuggable, unminified audit variant. They do not establish production signing/R8, API 35 or other OEM behavior, clipboard history/provider behavior, or handling of real credentials. Ordinary process termination left the synthetic marker past the 30-second deadline. Force-stop cleanup has no observable app terminal callback and remains Unverified. Replacement behavior only demonstrates that automatic clearing safely skipped when ownership was unavailable; the observer subsequently removed the synthetic replacement marker. This supplement does not change the independent 348-row review template or T168's Pending state.

Both audit packages were removed from the Mi A2 after the run. The attempted API 35 cohort is documented separately under `../clipboard-api35-attempt-20261205/`; it produced no valid publication or cleanup receipt and remains Unverified.
