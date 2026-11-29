# T122 artifact digest reconciliation — candidate 3b — 2026-11-23

## Findings and corrections

A manual integrity pass found malformed, truncated, stale, and literal-placeholder SHA-256 declarations in candidate evidence links. The evidence index validator had not rejected these forms on `Unverified` rows, and its digest parser did not recognize Markdown links delimited by double backticks.

The index now points to the verified file bytes for the affected records:

| Artifact | Correct SHA-256 |
|---|---|
| `source-inventory.json` used by the candidate 3b backup-policy owner review | `71c721b842c61aa3dcc58c464a5c7ba0276f2628514f8c7abd2ea2150671eb4b` |
| FidoBleGattServer host-test XML | `cc3fe491602e92da13e46e49cecbe474a13ec70385356260646f27e38a1f7b7c` |
| PrfKeyDerivation probe source | `baaea005d30933135693ee87f916757dea1d474bc78e553aadd09a85b0b2dbd6` |
| U2fApduCommandHandler host report | `f0178ae5c11d3458369baddb90a19c81c235e3037c7cc71970490d3d9e03666f` |
| RawCtapOperation API 35 test XML | `ed75ea3f3143a13a1978a7e0be345736159c3fb15cfdd92d7dddb82de3651e6b2` |
| FIDO settings API 29 test XML | `64b5f29baf1208e3e8cdd89fea3237e39fb620412a11af9b500d088b3a9f4ead` |
| BuildVariant configured API 35 report | `45b891c538d98221e4c1398ffa277dbd8c64820facfe1eb6d03f6af649fa6cc9` |
| WalletMasterSeedProvider configured API 35 report | `23b4b63f503ad9658a82db63ee6f9839494665e119821d6c3b6ed58135015112` |

The six RawCtapOperation unsupported-command artifacts that had literal PowerShell variable placeholders were replaced with their measured SHA-256 values: report `fec3cead80dc36fa60f9e5dabdd13e8aca67ee6bb24d30296099cc720919f9c9`, probe source `a273cb11279b5ebb952ddfaffeba613a23f7031f0c4b921c01a0d4626dffe452`, API 29 XML `64d1caf71413db840ea7721c79cd2157e49b33422b078adfc7fadc54234c3ccc`, API 35 XML `63d5499a5ad422348bd4bfc06953fa77ab374e3fb4504a7d6752380dc5cbbd31`, API 29 Logcat `cd0978decc62688a4d253408e5ea2d4132a706b144e217217241114b9555e5af`, and API 35 Logcat `864a11744d5edad4f87ceee729e15bd58bd506c6fa98719af088b1d695b7ad13`.

## Validator correction and verification

`tools/security/validate-feature-065-evidence.ps1` now parses digest links using either single or double Markdown backticks and rejects malformed parenthesized SHA-256 declarations even on `Unverified` candidate rows. Its synthetic checks accept a valid double-backtick digest and reject a placeholder such as `$reportHash`.

After correcting the affected references, candidate validation reported 804 records, zero real-record errors, 2,633 artifact hashes, and 20/20 rejected synthetic invalid records. This validates evidence structure and digests; it does not establish that every cited artifact supports its associated security claim or close T122.
