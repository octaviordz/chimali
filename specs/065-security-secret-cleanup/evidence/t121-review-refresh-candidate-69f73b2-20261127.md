# T121 candidate inventory and review delta — `69f73b2`

**Review status:** Pending independent refresh review.  
**Candidate:** `69f73b2e4f4b65f6f53f61f948cc3585588fa85e` / tree `6a28c41d99581b7d54fb8af2eae30d193f449793`.  
**Candidate checkout:** `D:\temp\chimali-t123-candidate-5148` (clean at refresh).  
**Input:** reconciled e4 candidate inventory and worklist.

This is the current candidate refresh. It supersedes the pending T121 refresh packets for `01632e55` and `d4e19cf`. The unused constants-only `:core:bluetooth` module and its app dependency are removed, matching the reviewed e4 scope. The HID wrapper permission/retry regression tests are restored and included as active candidate usages.

## Candidate refresh result

Candidate inventory and worklist are under `evidence/candidate-69f73b2-t121-inventory-refresh-20261127/`.

- Candidate scope: 13 modules, 730 inventoried files and 637 active usage rows.
- 628 rows have unchanged candidate source hashes; prior independent dispositions are carried forward pending reviewer confirmation.
- Nine rows have changed source hashes and blank reviewer fields pending reassessment. Exact paths, stable IDs and hashes are in `t121-independent-review-worklist.csv`.
- No prior active usage row was removed.
- The blank-boundary subset contains 497 rows and exactly matches the full worklist.
- Inventory source hashes, reciprocal links, and unique row IDs passed verification against the clean candidate checkout.

Changed-source rows:

- `U-DIAG-CONFIGURED-FIDO-TEST-001` — `app/src/androidTest/kotlin/com/chimali/security/ConfiguredFidoDiagnosticPrivacyTest.kt`.
- `U-FIDO-AUTH-NOTIFICATION-PRIVACY-DEVICE-TEST-001` — `feature/fido2/src/androidDeviceTest/kotlin/com/chimali/fido2/service/Fido2AuthNotificationPrivacyDeviceTest.kt`.
- `U-FIDO-AUTH-PROMPT-TEST-OWNER-001` — `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreenTest.kt`.
- `U-FIDO-AUTH-SUCCESS-UI-001` and `U-FIDO-AUTH-CHOOSER-SCREEN-OWNER-001` — `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/presentation/ui/AuthenticationPromptScreen.kt`.
- `U-FIDO-CREDENTIAL-DISPLAY-NAME-TEST-001` — `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/CredentialDisplayNameTest.kt`.
- `U-FIDO-CREDENTIAL-LIST-UI-TEST-OWNER-001` — `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/management/CredentialListScreenTest.kt`.
- `U-FIDO-REGISTRATION-FLOW-UI-TEST-OWNER-001` — `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/integration/RegistrationFlowIntegrationTest.kt`.
- `U-FIDO-REGISTRATION-PROMPT-UI-TEST-OWNER-001` — `feature/fido2/src/androidTest/kotlin/com/chimali/fido2/presentation/ui/RegistrationPromptScreenTest.kt`.

The reviewer should reassess these nine changed rows, confirm carry-forward of the other 628 dispositions, and confirm the final source scope matches the candidate. The obsolete HID authenticator interface/implementation/Koin module and the unused constants-only Gradle module are absent.

## Structural verification

Command:

```powershell
pwsh -NoProfile -File 'specs/065-security-secret-cleanup/evidence/candidate-69f73b2-t121-inventory-refresh-20261127/verify-t121-review-worklist.ps1' `
  -CandidateRoot 'D:\temp\chimali-t123-candidate-5148' `
  -CandidateRevision '69f73b2e4f4b65f6f53f61f948cc3585588fa85e' `
  -CandidateTree '6a28c41d99581b7d54fb8af2eae30d193f449793' `
  -EvidenceDirectory 'D:\octav\source\repos\Chimali\specs\065-security-secret-cleanup\evidence\candidate-69f73b2-t121-inventory-refresh-20261127'
```

Result: 13 modules; 730 files; 637 usages/worklist rows; 628 unchanged dispositions carried forward; nine changed-source rows pending; zero removed rows; and 497 blank-boundary rows. All candidate source hashes, reciprocal links and unique IDs passed.

| Artifact | SHA-256 |
|---|---|
| `source-inventory.json` | `af18bcb7e69a210ccb0aad65b47cc0be2d5687f26d406111dbb8c2574dacc1bc` |
| `t121-independent-review-worklist.csv` | `deaeac0fe80d143c8f780b0e1ee40c251d3edbfc21ce1401e8b9828cdbb71b1e` |
| `t121-blank-boundary-review-subset.csv` | `4dcd1f9043a3142996128acf35f1bb6042010f05c491105b0f6096179dbE1238` |
| `verification-output.txt` | `6c2c4c7695dfe9c49b3cb4c0c2e2a50311883890430b75eb2249a12d89d0085f` |
| `SHA256SUMS.txt` | `e9dc60d261a3009856b77c837402b4f8d0c1808d82fb8e7d5d9c7b04a27f9bdc` |

## Candidate-69 results for changed test sources

Seven changed test source files are hash-bound to candidate 69 and have matching executed suites in the final coverage run: 28/28 test cases passed on the API 35 emulator. This proves those suites executed against the candidate, while the assertions, composition disposal, build-flag argument, and physical/runtime limits remain for disposition. See `evidence/t121-changed-test-results-candidate-69-run-20785eb3-20261127.md`.
## Candidate-bound notification cleanup test

The exact candidate-69 coverage run includes a passing API 35 emulator case for the notification cleanup helper and public notification redaction. Its precise scope, source/XML/manifest hashes, preconditions and process-boundary limitation are documented here: `evidence/t121-notification-cleanup-candidate-69-run-20785eb3-20261127.md`. This evidence supports the matching changed-source row but does not demonstrate real process restart, SystemUI/lock-screen behavior or physical/OEM behavior.
## Changed-source review guide

A source-diff guide now summarizes the nine changed-source worklist rows, the actual candidate-e4-to-69 diffs, and focused review questions for test cleanup, assertion strength, fixture values, and diagnostic build-flag verification. It is implementation-side triage only; it does not assign independent dispositions or claim new test/runtime evidence.

Guide: `evidence/t121-changed-source-review-guide-candidate-69f73b2-20261127.md`.
## Additional carry-forward evidence: revised BND-ERR-001 scope response

The revised independent response for candidate e4 concludes `BND-ERR-001` is Not applicable for the 24 disputed `CLS-ERR-001` rows. A candidate-bound crosswalk now confirms that all 24 usage IDs and full source SHA-256 values match in candidate 69, each source path has the same Git blob ID in both candidates, and `docs/security/platform-text-boundaries.md` has the same Git blob ID in both candidates. This supports carrying forward those 24 scope determinations to candidate 69; reviewer confirmation is still requested. The check does not close the historical outcome gaps or other T121 limits.

Crosswalk and row-level hashes: `evidence/t121-boundary-scope-carryforward-check-candidate-69f73b2-20261127.md`.
## Remaining T121 limits

This refresh is structural and source-bound. It does not close the 348 historical outcome gaps or establish provider/native heap behavior, platform/OEM retention, production-signed runtime behavior, or broader physical-device outcomes. T121 remains open pending candidate-bound review and resolution or explicit disposition of the remaining applicable outcome gaps.

### Reviewer record

- Reviewer / role: Pending
- Carry-forward of 628 unchanged rows: Pending
- Dispositions for nine changed-source rows: Pending
- Accepted limitations and review date: Pending




