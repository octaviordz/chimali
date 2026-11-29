# T122 source-inventory provenance correction — candidate 3b

## Finding

The file `candidate-3b-source-inventory-snapshot-20261122.json` has a misleading name: its embedded metadata identifies commit `2627644114f95f7f0c33e7448abc5e0f3961cc26` and tree `82661bc30660c8ca77a69207e2c246f83caf3109`, not frozen candidate 3b (`3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`). Its SHA-256 is `6801837C3C3EDCD0A043F6F89F18C338BED66C86B134C9CFC652ED792A0AFD26`.

Use `source-inventory-candidate-3b-before-qr-scanner-reassessment-20261124.json` for exact candidate-3b source hashes and inventory provenance. Its embedded commit/tree match 3b and its SHA-256 is `491251BC659522AF572680F3636B9D887490BF43F29E732FB1FADFBB3BF9E6B2`. It records the same 736 file paths and 640 usage IDs as the older snapshot. Across all inventory rows the usage IDs and file paths match except for a T121 classification/boundary/symbol reassessment of `U-FIDO-MNEMONIC-DEVTOOLS-UI-001`; the test-usage paths are unchanged.

## T122 source identity check

Parsed all 56 candidate source rows in `diagnostic-emitter-dispositions-candidate-3b349c-20261123.md` and compared each row's SHA-256 with the corrected candidate-3b snapshot. **56/56 source hashes match.** The source census and per-emitter source identities therefore remain candidate-bound; the original source-inventory file digest `8BD5CEB2B7A3B8CDCABAD7A63801C72F1C766D50ECC1304B18F30F2AA6321086` cited in the disposition header is not represented by a preserved file found during this audit, so that historical inventory-file digest cannot be independently verified here.

## T121 test-usage crosswalk impact

The FIDO and core-domain/security test-usage crosswalks cite the misleadingly named older snapshot. Comparison against the corrected 3b snapshot found 223 relevant test/helper usage IDs and paths unchanged across the combined FIDO, core-security and core-domain test-source subset. Thus the reported suite-to-path matching counts remain applicable as execution mappings. They still do not show that assertions are adequate for owner terminal outcomes or retention.

## Review instruction and limits

The T122 independent reviewer brief and handoff now point to the corrected exact-candidate snapshot. Keep the older JSON untouched as historical evidence; do not interpret its filename as proof that its embedded inventory is from candidate 3b. This correction does not change product source or the frozen candidate, validate every inventory field semantically, or close T121/T122.

## Supporting-report text repair

The audit also found three T122 supporting Markdown reports with escaped path characters, embedded form-feed characters in paths/`finally`, and PowerShell variables expanded to empty placeholders. Reconstructed their candidate/source/probe/APK identity fields from the candidate-3b snapshot and evidence-index records, and restored the descriptive text from retained JUnit XML, assertion summaries and device facts. No test result or product-source claim was changed. Evidence-index digests now match the corrected reports.
