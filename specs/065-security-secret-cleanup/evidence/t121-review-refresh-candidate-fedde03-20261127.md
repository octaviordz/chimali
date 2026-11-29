# T121 candidate inventory and review delta — `fedde03`

**Review status:** Pending independent refresh review.  
**Candidate:** `fedde03cc98d7a39e7b8c050c34f15a910132147` / tree `119b03ff82448eec6410bc93d2ad819248b02d29`.  
**Candidate checkout:** `D:\temp\chimali-t123-candidate-5148` (clean at validation).  
**Input:** reviewed candidate-e4 inventory/worklist; see `t121-boundary-scope-reviewer-response-candidate-e4c64e9-20261126.md`.

## Candidate refresh result

The candidate copy of the inventory and worklist is in `evidence/candidate-fedde03-t121-inventory-refresh-20261127/`. The original e4 files in the repository were not overwritten.

- The candidate has 14 configured modules, 733 inventory file records, and 636 active usage rows. Source hashes match the exact fedde03 tree; usage/file links are reciprocal and unique.
- Of the 637 e4 reviewed rows, 620 have unchanged source hashes and retain their prior independent dispositions pending carry-forward confirmation.
- Sixteen active usage rows reference changed candidate source files. Their candidate hashes are refreshed and their reviewer fields are blank pending reassessment.
- One old usage row, `U-FIDO-BT-WRAPPER-PERMISSION-TEST-001`, points to a test file removed from this candidate. It is recorded separately in `t121-removed-usage-rows.csv`; it is not counted as an active usage.
- The candidate reintroduces the `:core:bluetooth` module with a build file, placeholder iOS README, fixed HID descriptor constants and a test for those constants. These four files are listed as preliminary `Assessed-no-relevant-usage` records with explicit rationales; the independent reviewer is asked to confirm that no classified usage row is needed.
- The blank-boundary subset contains 497 rows and matches the full candidate worklist.

Structural verification command:

```powershell
pwsh -NoProfile -File 'specs/065-security-secret-cleanup/evidence/candidate-fedde03-t121-inventory-refresh-20261127/verify-t121-review-worklist.ps1' `
  -CandidateRoot 'D:\temp\chimali-t123-candidate-5148' `
  -CandidateRevision 'fedde03cc98d7a39e7b8c050c34f15a910132147' `
  -CandidateTree '119b03ff82448eec6410bc93d2ad819248b02d29' `
  -EvidenceDirectory 'D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\candidate-fedde03-t121-inventory-refresh-20261127'
```

Result: 14 modules, 733 files, 636 usages, 620 dispositions carried forward, 16 changed-source rows pending, one removed row, and 497 blank-boundary rows. All candidate file hashes, reciprocal usage links and unique IDs passed. The exact output is retained in `candidate-fedde03-t121-inventory-refresh-20261127/verification-output.txt`.

| Artifact | SHA-256 |
|---|---|
| `source-inventory.json` | `aad4864ba7b86ce3ae34fc058d33315d38b28ae35025cbf8f4fbbf1825b43ead` |
| `t121-independent-review-worklist.csv` | `eb6387d275c4f0fb444540f0e08a71619bed08a70b63328f1756bb9ecc96c7b1` |
| `t121-blank-boundary-review-subset.csv` | `dd318bbfdd258dea582b5a9808debbbeae4ffbee972bfb74c5cc1de788f8d2d0` |
| `t121-removed-usage-rows.csv` | `b8eff5f5206157db63c52658c8e2444d7f1b9a32d09a29e9a5e0a65a5ff18e7f` |
| `verification-output.txt` | `68700318d5c7ae866e62f0026c15dc3a010a2faee4b896003ba0e87725d3c608` |
| `SHA256SUMS.txt` | `f658ba5a93501acc436f795d0f9f2e0ed4a33b2a1fab1b83b65bb2fd145af663` |

## Changed usage rows for independent reassessment

The table lists each source hash from the reviewed e4 candidate and the exact replacement hash in fedde03. All 16 rows currently have no reviewer disposition in the refreshed worklist.

| Usage ID | Candidate source | e4 source SHA-256 | fedde03 source SHA-256 |
|---|---|---|---|
| `U-APP-DIAGNOSTIC-RELEASE-VARIANT-001` | `app/build.gradle.kts` | `d037873cf66de271c0be536a87ba7acd43b3d6622aa4bd9d4dfd82cfbd35155a` | `4f15deeaa78c299f0031e4e458ef9f7413d4549b188043a84b909469dfab017f` |
| `U-APP-HEAP-AUDIT-VARIANT-001` | `app/build.gradle.kts` | `d037873cf66de271c0be536a87ba7acd43b3d6622aa4bd9d4dfd82cfbd35155a` | `4f15deeaa78c299f0031e4e458ef9f7413d4549b188043a84b909469dfab017f` |
| `U-DIAG-CONFIGURED-FIDO-TEST-001` | `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt` | `54cec2380e1a12fe87789c35fe87b10ece347b42814c860e4662c11c5b5ce1f7` | `81f4aa4bcdb0545f26087bff89e3f92c1d6b45f91048736ab5a2d54bb2dd1d44` |
| `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001` | `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt` | `12d2f43665b77df2910c4b61a79c8b55696ee69a63feb2efa74a29813d7715d9` | `08e55545df625c3a6675d471db7ae1044a58c490f36d69dcac0dabd7b54cfc1b` |
| `U-FIDO-AUTH-PROMPT-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt` | `33edb513eff6b39aee9cbb7d782811b044c7202c5ee2ee572f95e7e6c2e9bf48` | `a76e8e3d2789e7f388a851a9f9ac34f2ba6b63c9971e93c62e333beb1bc17d9f` |
| `U-FIDO-AUTH-SUCCESS-UI-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt` | `e87c02777ca7683ef597335c7242dfdb678f262a42350576ca139408ddf50058` | `8c867dbd5414129aee6501748583f40c499604e01f72c4d10c6913f7d4b90db3` |
| `U-FIDO-BT-LOG-002` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | `7e416643d9ee6b23c4ce804f9154e2b186c9255c9cd3ac8105212f6361c260b4` | `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f` |
| `U-FIDO-BT-TRANSPORT-CANCEL-TEST-001` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportLifecycleTest.kt` | `88ff184128810212eabb185c41b8104536784a9051f6f7a9258bbc9cf807ba1a` | `c69406a6ca31b48706627afb1c7c26018baf54d9371884d507b39eb7f5860abf` |
| `U-FIDO-BT-WRAPPER-INVALID-ADDRESS-LOG-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidDeviceWrapper.kt` | `7e416643d9ee6b23c4ce804f9154e2b186c9255c9cd3ac8105212f6361c260b4` | `8248c1176315db02b90faa44359831b63355bf6440f8a084911afdd3158fcc3f` |
| `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/CredentialDisplayNameTest.kt` | `9dd43bc8f43b74db3466c0052ea83009e34feae3605c4acf02d307a297047901` | `e3c8c8e6e11a28a8e429c2f4e8ba3a5bc6d1f963f13d1c1191fd4ab0fbd4f23f` |
| `U-FIDO-CREDENTIAL-LIST-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListScreenTest.kt` | `76d17fc6148bbe6d75a3885ce970e4c478c29833c7a8dbe7fd1fe75bcb752504` | `becbf38b8624a0a1361200027ce386e7e8c9463f22c8a5e9307127b78cb72d4a` |
| `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt` | `e87c02777ca7683ef597335c7242dfdb678f262a42350576ca139408ddf50058` | `8c867dbd5414129aee6501748583f40c499604e01f72c4d10c6913f7d4b90db3` |
| `U-FIDO-PERF-DIRECT-LOG-OWNER-001` | `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/performance/BaselineMeasurements.kt` | `9f56c17a105a83799f559909b90248981d87cc47a625a923343b1dd0f081f840` | `50f7ab766b915c76ebea8c08cd56205fa76f37f2056cef68bd6d13b1af0f0119` |
| `U-FIDO-PERF-DIRECT-LOG-TEST-001` | `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/util/performance/BaselineMeasurementsPrivacyTest.kt` | `408c965f22e542294c0e345792217e6c1f4d17e4d39193d7558ff65bdb6979e6` | `43d3efda48dbc7936b2b7a42c8f09d9233b9e543063b0cdae32031775000a065` |
| `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/integration/RegistrationFlowIntegrationTest.kt` | `998a3e1efbbc8758d78e73855efa31d7a755a5e94837cb0c5d32f7c3b3f8c980` | `5cb188b4bade4b478391632e68a1cfca83a0f0d42475df2c0a1d0f333f58ed40` |
| `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001` | `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreenTest.kt` | `0be433782fcb93ab4ed1de8fe2fa35eb5fffe0283783d54fdebfac4016406145` | `1dc9c7ee5f985aeed1fe104e8b2ff46316372c80a796d96d56c13542c9e3d532` |

The removed row is the old `BluetoothHidDeviceWrapperPermissionFailureTest.kt` test owner. The active production inventory no longer contains that file; its retirement and the replacement constants-only module scope need reviewer confirmation.

## Current limits

This refresh is structural and source-bound. It does not close the 348 historical owner/outcome gaps, or establish provider/native heap behavior, platform/OEM retention, production-signed runtime behavior, or physical device outcomes. T121 remains open until the changed-source review, carry-forward confirmation, and remaining outcome gaps are resolved or explicitly accepted within the task criteria.

### Reviewer record

- Reviewer / role: Pending
- Carry-forward of 620 unchanged rows: Pending
- Dispositions for 16 changed-source rows: Pending
- Disposition of the removed test row and four new no-use records: Pending
- Accepted limitations and review date: Pending
