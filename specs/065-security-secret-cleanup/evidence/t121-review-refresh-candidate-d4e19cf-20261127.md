# T121 candidate inventory and review delta — `d4e19cf`

**Review status:** Pending independent refresh review.  
**Candidate:** `d4e19cf78dcd48493c5caa4f723254215688f754` / tree `e2a53476a4fad0f2debffc944a435103b001e5a4`.  
**Candidate checkout:** `D:\temp\chimali-t123-candidate-5148` (clean at refresh).  
**Input:** reconciled e4 candidate inventory and worklist, plus the prior d4 candidate refresh scripts.

This packet supersedes the pending `01632e55` review refresh. It reflects the restored HID permission and retry handling and its regression tests. It does not supersede the candidate-e4 reviewer response; it asks for candidate-bound confirmation of dispositions at d4.

## Candidate refresh result

The candidate inventory and worklist are in `evidence/candidate-d4e19cf-t121-inventory-refresh-20261127/`.

- Candidate scope: 14 modules, 734 inventoried files and 637 active usage rows.
- The prior 637-row worklist has 626 rows with unchanged candidate source hashes; their previous independent dispositions are carried forward pending reviewer confirmation.
- Eleven active usage rows have changed source hashes and blank reviewer fields pending reassessment. The exact paths, IDs and hashes are in `t121-independent-review-worklist.csv`.
- No prior usage row was removed. The restored `BluetoothHidDeviceWrapperPermissionFailureTest.kt` is represented in the candidate worklist.
- The blank-boundary subset contains 497 rows and exactly matches the full worklist.
- Candidate inventory file hashes, unique IDs, and reciprocal usage/file links were verified against the clean candidate checkout.

Changed-source rows pending review:

- `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001` and `U-APP-HEAP-AUDIT-VARIANT-001` (`app/build.gradle.kts`).
- `U-DIAG-CONFIGURED-FIDO-TEST-001` (`ConfiguredFidoDiagnosticPrivacyTest.kt`).
- `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001` (`Fido2AuthNotificationPrivacyDeviceTest.kt`).
- `U-FIDO-AUTH-PROMPT-TEST-OWNER-001` (`AuthenticationPromptScreenTest.kt`).
- `U-FIDO-AUTH-SUCCESS-UI-001` and `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001` (`AuthenticationPromptScreen.kt`).
- `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001` (`CredentialDisplayNameTest.kt`).
- `U-FIDO-CREDENTIAL-LIST-UI-TEST-OWNER-001` (`CredentialListScreenTest.kt`).
- `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001` (`RegistrationFlowIntegrationTest.kt`).
- `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001` (`RegistrationPromptScreenTest.kt`).

The reviewer should reassess those eleven changed rows, confirm carry-forward of the other 626 dispositions, and confirm the candidate's restored HID permission test and the four constants-only Bluetooth module no-use rationales.

## Structural verification

Command:

```powershell
pwsh -NoProfile -File 'specs/065-security-secret-cleanup/evidence/candidate-d4e19cf-t121-inventory-refresh-20261127/verify-t121-review-worklist.ps1' `
  -CandidateRoot 'D:\temp\chimali-t123-candidate-5148' `
  -CandidateRevision 'd4e19cf78dcd48493c5caa4f723254215688f754' `
  -CandidateTree 'e2a53476a4fad0f2debffc944a435103b001e5a4' `
  -EvidenceDirectory 'D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\candidate-d4e19cf-t121-inventory-refresh-20261127'
```

Result: 14 modules; 734 files; 637 usages/worklist rows; 626 unchanged dispositions carried forward; 11 changed-source rows pending; zero removed rows; and 497 blank-boundary rows. All source hashes, reciprocal links and unique IDs passed.

| Artifact | SHA-256 |
|---|---|
| `source-inventory.json` | `76e0a26bf654ae455289097f3d0768b87d892b94906e9a4f4a6a057331cd2093` |
| `t121-independent-review-worklist.csv` | `90cbaecfe3e78bbfe03eb026d9de4b3b14fef85b5861d8076ffb78aa4588e62` |
| `t121-blank-boundary-review-subset.csv` | `f02215fbcc2de5fdd867c290f1f5b72b852b84a0c7c12c260b4c09f18b620f43` |
| `t121-removed-usage-rows.csv` | `e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855` |
| `verification-output.txt` | `28c0a3eb09e35334349c74a50b41f20916441f2cd449a4c283af5f096af9be30` |
| `SHA256SUMS.txt` | `a8f2fc7f700e41d0cbd97730c7998c83b00b8d510b8d8086ecd9637447f65f77` |

## Remaining T121 limits

This refresh is structural and source-bound. It does not close the 348 historical outcome gaps or establish provider/native heap behavior, platform/OEM retention, production-signed runtime behavior, or broader physical-device outcomes. T121 remains open pending candidate-bound review and resolution or explicit disposition of the remaining applicable outcome gaps.

### Reviewer record

- Reviewer / role: Pending
- Carry-forward of 626 unchanged rows: Pending
- Dispositions for 11 changed-source rows and no-use records: Pending
- Accepted limitations and review date: Pending
