# R4 transfer record (outside the sealed directory)

- Candidate commit: `c90dcff66996510ae0f74a2b2fbf94654fe0fc55`
- Candidate tree: `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`
- Sealed evidence dir: `t190-t201-followup-evidence-20261013/`
- R4 manifest: `t190-t201-followup-evidence-20261013/reassessment4-SHA256SUMS.txt`
  - SHA-256: `47b7fb5bc8add4ccd263d61ea76f8f0f0792016c5706c8cdec019222d01fa4be` (56 entries, verified 0 failures)
- Transfer archive: `t190-t201-r4-transfer-20261213.zip` (65 files)
  - SHA-256: `083b188b0290851276e18c16216b310ce77ecca4df42a1cb07cccfab4dec518f`
  - Contents: full sealed `t190-t201-followup-evidence-20261013/` dir +
    `prior-decisions/` copies of the T186 reviewer responses (R2.csv, R3.csv,
    R2/R3 SHA256SUMS, READ-ME.md, VERIFICATION.md).
- Crosswalk↔ID check: `r4-row-crosswalk.csv` 12 unique usage_ids == the 12
  `reviewer_disposition=Unresolved` IDs in the T186 R2/R3 responses; all 12 present
  in the T185 136-ID ledger (10 partitioned r2/r3; VAULT-R8 and
  FIDO-LIST-MACROBENCH partitioned accepted_inventory as R2-requested additions).
- Prior 51-file progress note superseded by the sealed 56-entry manifest; the
  initial provider observation (`dumpsys-clipboardaudit-minified-test-package.txt`)
  and the later removal evidence (`*-postfix.*`) are both preserved.
