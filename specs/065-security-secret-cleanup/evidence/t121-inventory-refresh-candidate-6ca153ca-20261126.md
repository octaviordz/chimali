# T121 source inventory refresh — candidate `6ca153ca`

## Candidate identity

- Commit: `6ca153ca3531c3336c007eec15ed63df2d21285f`
- Tree: `93d837dcb5244afc3714b30745d7e13efdd2ab2e`
- Candidate checkout: `C:\w\sec065-t123`; clean at capture.

## Refresh and structural results

The 35ce candidate inventory was rebound to this candidate. The two source files changed for the row 8 direct-sink remediation and its privacy tests received exact candidate file hashes. All other inventory entries were carried forward with their existing provenance and rechecked against the exact candidate checkout.

- Configured Gradle modules: 14/14 match.
- Inventory: 737 source files and 641 usage rows; no duplicate paths, missing source files, hash mismatches, broken links, missing owners/classifications, invalid classification/boundary IDs, or populated reviewer fields.
- Candidate revision rows: 2; historical revision rows: 639. One prior outcome-gap row was promoted to the new source revision; 347 remain historical.
- Independent review worklist: 641 unique rows, no missing/extra rows, source/hash/metadata errors, or populated reviewer fields.
- Blank-boundary subset: 501 rows; exact match to the 501 applicable full-worklist rows, with no mismatches or populated reviewer fields.

## Artifact identity

- `source-inventory.json` SHA-256: `BB0F04C61DD5ACFE101D218D3B76042992124F481440875225CF4656A7BA8704`.
- Candidate worklist SHA-256: `FDC15508D88DF75746E93100EDC58774114E99D0A031AB3FC5ADF292C1DB6C08`.
- Blank-boundary subset SHA-256: `5DCD12D5B4B0D2B9AE1A48ACA676FC652F7121C8F20339DB4984F40CE79E6903`.
- The inventory verifier, worklist verifier, blank-boundary subset verifier, exact commands' scripts and outputs are retained in `candidate-6ca153ca-t121-inventory-refresh-20261126/`.

## Limitations

This is structural/source-hash reconciliation only. Independent semantic review and applicable terminal-outcome assertions remain pending for the 641 usage rows; the 348 historical outcome-gap register is not resolved by this refresh. T121 remains open.
