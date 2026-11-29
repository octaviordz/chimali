# T121 candidate inventory and review delta — `01632e55`

**Review status:** Pending independent refresh review.  
**Candidate:** `01632e555851ef23dae3ae1974fc0ada90cbdce4` / tree `c40f7efe679be6ff22bb589b5e9adb45f9b1ab1e`.  
**Candidate checkout:** `D:\temp\chimali-t123-candidate-5148` (clean at validation).  
**Input:** reviewed candidate-e4 inventory/worklist; see `t121-boundary-scope-reviewer-response-candidate-e4c64e9-20261126.md`.

This packet supersedes the `fedde03` refresh packet for current-candidate review. It preserves that earlier candidate's evidence as history; the refreshed candidate restores the e4-reviewed debug-only `BaselineMeasurements` emitter and its conditional host assertions.

## Candidate refresh result

The candidate copy of the inventory and worklist is in `evidence/candidate-01632e55-t121-inventory-refresh-20261127/`. The original e4 files in the repository were not overwritten.

- The candidate has 14 configured modules, 733 inventory file records, and 636 active usage rows. Source hashes match the exact `01632e55` tree; usage/file links are reciprocal and unique.
- Of the 637 e4-reviewed rows, 622 have unchanged source hashes and retain their prior independent dispositions pending carry-forward confirmation.
- Fourteen active usage rows reference changed candidate source files. Their candidate hashes are refreshed and reviewer fields are blank pending reassessment. The row IDs and current hashes are in `t121-independent-review-worklist.csv`.
- One old usage row, `U-FIDO-BT-WRAPPER-PERMISSION-TEST-001`, points to a test file removed from this candidate. It is recorded separately in `t121-removed-usage-rows.csv`; it is not counted as an active usage.
- The candidate reintroduces the `:core:bluetooth` module with a build file, placeholder iOS README, fixed HID descriptor constants and a test for those constants. These four files are listed as preliminary `Assessed-no-relevant-usage` records with explicit rationales; the independent reviewer is asked to confirm that no classified usage row is needed.
- The blank-boundary subset contains 497 rows and matches the full candidate worklist.
- The e4-reviewed `BaselineMeasurements.kt` and `BaselineMeasurementsPrivacyTest.kt` source hashes are unchanged in this candidate. Both direct `Log.println` calls remain guarded by `isDebug`; the production-output regression present in the superseded `fedde03` candidate is corrected.

Structural verification command:

```powershell
pwsh -NoProfile -File 'specs/065-security-secret-cleanup/evidence/candidate-01632e55-t121-inventory-refresh-20261127/verify-t121-review-worklist.ps1' `
  -CandidateRoot 'D:\temp\chimali-t123-candidate-5148' `
  -CandidateRevision '01632e555851ef23dae3ae1974fc0ada90cbdce4' `
  -CandidateTree 'c40f7efe679be6ff22bb589b5e9adb45f9b1ab1e' `
  -EvidenceDirectory 'D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\candidate-01632e55-t121-inventory-refresh-20261127'
```

Result: 14 modules, 733 files, 636 usages, 622 dispositions carried forward, 14 changed-source rows pending, one removed row, and 497 blank-boundary rows. All candidate file hashes, reciprocal usage links and unique IDs passed. The exact output is retained in `candidate-01632e55-t121-inventory-refresh-20261127/verification-output.txt`.

| Artifact | SHA-256 |
|---|---|
| `source-inventory.json` | `9defa88e0d0c9834c9103cc93006f88d907c088c010cbced54dacb43e01ce737` |
| `t121-independent-review-worklist.csv` | `3ed4406ae6b013dada22dc81d3dd1246171573efab7dcc541026fbe76abf6afc` |
| `t121-blank-boundary-review-subset.csv` | `b835d27667820ab52fd23295e9986dc2a16ba50d5242ab49fda51c2360dba7bd` |
| `t121-removed-usage-rows.csv` | `b8eff5f5206157db63c52658c8e2444d7f1b9a32d09a29e9a5e0a65a5ff18e7f` |
| `verification-output.txt` | `fe6b36e7147c5efd391bf01b440f5dd076fbc45ec273b5a77bfebfa7b7e669cb` |
| `SHA256SUMS.txt` | `034ed9d9e5c092ea30e531cbe3916b9cc3445dbf5287451e1b7dcb67573cb226` |

## Changed-source rows

The following 14 rows have refreshed source hashes and no current reviewer disposition: `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001`, `U-APP-HEAP-AUDIT-VARIANT-001`, `U-DIAG-CONFIGURED-FIDO-TEST-001`, `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001`, `U-FIDO-AUTH-PROMPT-TEST-OWNER-001`, `U-FIDO-AUTH-SUCCESS-UI-001`, `U-FIDO-BT-LOG-002`, `U-FIDO-BT-TRANSPORT-CANCEL-TEST-001`, `U-FIDO-BT-WRAPPER-INVALID-ADDRESS-LOG-001`, `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001`, `U-FIDO-CREDENTIAL-LIST-UI-TEST-OWNER-001`, `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001`, `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001`, and `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001`.

The reviewer should inspect these sources and the exact `01632e55` candidate, confirm whether the 622 unchanged dispositions carry forward, reassess the 14 changed rows, confirm retirement of the deleted test row, and confirm the four no-use records for the constants-only Bluetooth module.

## Current limits

This refresh is structural and source-bound. It does not close the 348 historical owner/outcome gaps, or establish provider/native heap behavior, platform/OEM retention, production-signed runtime behavior, or physical device outcomes. T121 remains open pending candidate-specific review and resolution or explicit disposition of the remaining outcome gaps.

### Reviewer record

- Reviewer / role: Pending
- Carry-forward of 622 unchanged rows: Pending
- Dispositions for 14 changed-source rows: Pending
- Disposition of the removed test row and four new no-use records: Pending
- Accepted limitations and review date: Pending
