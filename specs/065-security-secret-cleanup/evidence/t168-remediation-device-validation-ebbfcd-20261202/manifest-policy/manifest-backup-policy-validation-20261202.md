# T168 merged manifest backup-policy guard validation

Date: 2026-12-02

## Provenance and scope

Validation ran in the dirty implementation worktree `D:\temp\chimali-sec065-remediation-ebbfcd`, branch `codex/sec065-t168-remediation`, HEAD `ebbfcd4c97d9f8803ec6a81aed750ec44bd4c47`, committed tree `3e6f40f7deaaab2ef1630c6b4a3202e7c0839b9a`. There were 73 changed, deleted, or untracked paths at capture time. This is not candidate-bound evidence for `b8859f87` and does not change reviewer dispositions.

## Enforced policy

`verify-debug-camera-manifest.ps1` checks the actual merged debug and release manifests. Debug must declare `android.permission.CAMERA`; release must not. Both variants must explicitly set `android:allowBackup="false"` and reference `@xml/backup_rules` and `@xml/data_extraction_rules`.

The verifier also parses the referenced source resources. The legacy `full-backup-content`, Android 12+ `cloud-backup`, and `device-transfer` sections must each exclude `path="."` for all nine configured app-data domains: `root`, `file`, `database`, `sharedpref`, `external`, `device_root`, `device_file`, `device_database`, and `device_sharedpref`. Any `<include>` fails closed. Both modern sections are required; Android's [Auto Backup documentation](https://developer.android.com/identity/data/autobackup) states that a missing mode section enables that mode for all eligible app content.

Android 16 QPR2 (API 36.1) adds an optional cross-platform transfer mode with required target-platform identifiers. This repository has no configured iOS app identity, and both merged variants set `android:allowBackup="false"`. Android's [application manifest documentation](https://developer.android.com/guide/topics/manifest/application-element) says that this setting disables app backup and restore. The cross-platform transfer path was not exercised on API 36.1; behavior beyond the documented app-wide opt-out remains unverified.

## Validation results

- `:app:processDebugMainManifest :app:processReleaseMainManifest --no-configuration-cache`: passed; 36 actionable tasks, all up to date.
- `:app:processDebugResources :app:processReleaseResources --no-configuration-cache`: passed; 186 actionable tasks, 16 executed and 170 up to date. This confirms Android's resource processing accepts both backup-rule XML files.
- Merged-manifest verifier: passed against the generated debug and release manifests and the current backup rule resources.
- Verifier fixtures: valid legacy/cloud/device-transfer policy accepted; a synthetic fully excluded Android 16 QPR2 cross-platform section is also accepted. Sixteen negative cases rejected. Cases cover omitted debug CAMERA, leaked release CAMERA, enabled backup in either variant, missing legacy or modern rule references, missing database exclusions in legacy/cloud/device-transfer policy, missing `device-transfer`, a legacy `<include>`, malformed merged-manifest XML, and cross-platform sections with missing exclusions, required identifiers, or iOS platform declaration, or with an `<include>`.
- PowerShell parsed the verifier, fixture script, and `tools/local-ci.ps1` without syntax errors; the whitespace-aware Git diff check passed.
- The verifier and fixture script are wired into `tools/local-ci.ps1` immediately after debug/release manifest processing.
- Exact commands and output: `backup-policy-validation-transcript.txt` (SHA-256 `24048F4DDF8B79680A87AC86CB8C0BC0856EE37F7BBEECBC965C9CC95C7D1F2E`).

## Artifact hashes

| Artifact | SHA-256 |
| --- | --- |
| `tools/security/verify-debug-camera-manifest.ps1` | `082620C9A09F7CF2808DFB6DC0F4ADBC1D148AFF4A1AE01122450D5CB377F0DB` |
| `tools/security/test-debug-camera-manifest-verifier.ps1` | `1EADD997A0C5EC3351B2D981C19ACADA604D132558789DF695C8CF4532BD4BB8` |
| `tools/local-ci.ps1` | `064D1429FC899FA74E21E92C6D8A164BD9D88B00D523D4E95AF8C55E907F5EBB` |
| `app/src/main/res/xml/backup_rules.xml` | `865CAE97840E81B9950D70457A05C5C1125A68364B0A83F44CD3DAA030BC7E96` |
| `app/src/main/res/xml/data_extraction_rules.xml` | `CB029B35DB0E976C087100424E16E14A6256B46962398887520E51508C3B5842` |
| Merged debug manifest | `8DB32CF00A9699EBD34C50A08CA966AF3ED39F6FD2C5899B20B6FC9664D3BDDA` |
| Merged release manifest | `EB30C3F34283AD6099BC24910024B5A33D9A965F7F472A5B4A08CBFB729C1F8A` |

## Limits

This validates static merged-manifest attributes and resource rules in an uncommitted worktree. It does not test Android backup/restore execution, Android 16 QPR2 cross-platform transfer behavior, OEM-specific transfer behavior, production signing, Play delivery, or the manifest of a refreshed candidate. T168 remains open, and no reviewer disposition is inferred from this result.
