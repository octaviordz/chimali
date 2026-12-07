# T168 manifest evidence correction and reassessment

Date: 2026-12-02

## Review target

- Candidate commit: `b8859f87c101eb07edc8a6412166fadab1ec0e35`
- Candidate tree: `21a4afea277fba8833bb51625c66d135eed7beea`
- Earlier response: `evidence/t168-review-followups-b8859f87-20261202/t168-independent-review-followups-v9-response.md`
- Reviewer response matrix: `evidence/t168-review-followups-b8859f87-20261202/t168-independent-review-disposition-completed-v9.csv`

The v9 matrix leaves the three rows below `Unresolved` with rationales stating that candidate-bound merged manifest or packaged evidence is not retained. Exact-candidate merged and packaged evidence is retained at `evidence/t168-release-manifest-b8859f87-20261202/`. This packet asks for correction/reassessment of the narrow factual scope only. It does not alter the existing matrix, the original 347-row review, or the overall `Pending` disposition.

## Evidence identity

The supporting directory's `SHA256SUMS.txt` has SHA-256 `f07892df4ca1f2e7b5cea027f642b7482b43c69112d7ad07293191e4e4ccc757`; its 15 listed artifacts were verified with zero missing or mismatched files. Its `README.md` SHA-256 is `9ae302987f9099bedb1d2e7e871eace9fd908199d3c6b2babfd27850e0ec1d95`.

The README binds the evidence to the candidate commit and tree above. Retained artifacts include exact-candidate release and debug merged manifests, the decoded release APK manifest, packaged backup-rule XML, packaged data-extraction XML, build transcripts, APK fingerprint and signature-verification output. The release APK SHA-256 is `30d33b850a37f9db49516a9cd3d864bea22aeffac9eb0f1673c8ee2af29250b4`; it was R8/resource-shrunk and verified with an Android Debug certificate, not a production certificate. The APK binary itself is not retained.

## Narrow findings supported by the artifacts

- `merged-release-manifest.xml` contains `android:allowBackup="false"`, references `@xml/backup_rules` and `@xml/data_extraction_rules`, and has no CAMERA permission.
- `merged-debug-manifest.xml` contains CAMERA; the debug-only variant also includes legacy external-storage permissions that are absent from release.
- `apk-manifest.xml` confirms the packaged release has no CAMERA permission, `allowBackup=false`, and references the packaged backup-rule resources (the APK resource table represents these as resource IDs).
- The decoded packaged backup rules retain exclusions for app data domains, and the data-extraction rules apply exclusions to both cloud backup and device transfer.
- The release manifest contains a merged static permission set. This establishes merge/package configuration only; it does not establish runtime grants/denials or permission lifecycle behavior.

## Reassessment requested

Please verify the evidence manifest and record a separate dated disposition and rationale for each row. For each, assess whether the exact-candidate static merge/package claim can receive a limited disposition while retaining the runtime, OEM and production-signing limits below. If a row remains unresolved, identify the specific criterion or evidence defect that prevents even this narrow static finding from being accepted; please correct the factual statement that merged/package evidence is absent.

| Usage ID | Existing v9 disposition | Reassess this narrow evidence | Keep unresolved unless independently supported |
| --- | --- | --- | --- |
| `U-APP-DEBUG-CAMERA-MANIFEST-001` | Unresolved | Release/debug merged manifest difference and packaged release CAMERA absence | Runtime camera permission flow, scanner/provider retention, OEM behavior, production R8/signing |
| `U-APP-MANIFEST-BACKUP-001` | Unresolved | Exact release merge and packaged backup-rule references/content | Actual backup/restore/device-transfer execution, OEM behavior, production signing |
| `U-APP-MANIFEST-PERMISSIONS-001` | Unresolved | Exact release merged and packaged static permission composition | Runtime grant/denial flows, OEM behavior, production R8/signing |

## Reviewer record

- Reviewer / role:
- Review date:
- Candidate commit/tree verified:
- Supporting manifest verified (15 entries):
- `U-APP-DEBUG-CAMERA-MANIFEST-001` disposition and rationale:
- `U-APP-MANIFEST-BACKUP-001` disposition and rationale:
- `U-APP-MANIFEST-PERMISSIONS-001` disposition and rationale:
- Accepted limitations:

This supplemental review must not change the original 347-row response or overall disposition. T168 remains open and no integration/release readiness is implied.