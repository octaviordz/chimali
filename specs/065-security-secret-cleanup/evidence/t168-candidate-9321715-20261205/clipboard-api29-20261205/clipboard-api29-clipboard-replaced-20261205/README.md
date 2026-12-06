# API 29 clipboard replacement — candidate 9321715

- Candidate: `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`.
- Device: physical Xiaomi Mi A2, Android 10 / API 29, serial `2ac6876`.
- Run: `932-api29-clipboard-replaced-20261205`; target and observer APKs match the API 29 candidate manifest.
- Result: `Passed (replacement independently observed; automatic cleanup safely skipped because ownership was unavailable)`. The target receipt records `SkippedOwnershipUnavailable` with verified timing. Independent observation found the synthetic replacement with `sensitiveFlag=true`; the observer then cleared its own test marker and verified absence. No claim is made that the target automatically cleared replacement content.
- Receipt SHA-256: `49e38e0728f66dffc7f5b36697ee67da01ab94a226e359d57494ab8299c88140`. Controller/classifier SHA-256: `eaf5eb31980e47f512d015771ec9152cdd45e9b0796b56832e05611e8d4d4c66` / `0a900a0bd1e71dab5cfc9bfdc9f12ce7e3e77baf7b6f8e9ebcec7d032f393c7f`.
- Scope: one physical API 29 handset, synthetic clipboard content, isolated unminified `clipboardAudit` packages; no real credential or production/R8 claim.
