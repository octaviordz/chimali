# T168 exact-candidate manifest merge evidence

Date: 2026-12-02
Candidate commit: b8859f87c101eb07edc8a6412166fadab1ec0e35
Candidate tree: 21a4afea277fba8833bb51625c66d135eed7beea

## Results

- The release and debug manifest merge tasks both completed successfully from this detached candidate checkout. A fresh `:app:assembleRelease` also completed and its APK manifest/resources were decoded for direct package inspection. Full build transcripts and decoded APK outputs are retained below.
- Release merged package: `com.chimali`.
- Release `android:allowBackup`: `false`.
- Release `android:fullBackupContent`: `@xml/backup_rules`.
- Release `android:dataExtractionRules`: `@xml/data_extraction_rules`.
- CAMERA permission in merged release: `False`.
- CAMERA permission in merged debug: `True`.
- Packaged release rules exclude the `root`, `file`, `database`, `sharedpref`, `external`, `device_root`, `device_file`, `device_database`, and `device_sharedpref` domains. `data_extraction_rules.xml` applies those exclusions to both `cloud-backup` and `device-transfer`. APK inspection decoded the shrinker-renamed XML resources and confirmed the same rules in the built APK.

## Scope and limitations

This establishes static manifest/resource merge results and inspected APK contents for the exact candidate release variant. The APK was minified and resource-shrunk; its SHA-256 and size are in `release-apk-fingerprint.txt`, while the 63 MB generated APK itself is not retained. It was signed with the Android Debug certificate, so this is not production-signing evidence. It does not prove backup/restore or transfer behavior on a device, OEM behavior, Play/device policy, runtime permission grant or denial, QR scanner behavior, or production signing. No device was used. Do not infer a row disposition or release readiness; reviewer follow-up is required.

## Files

- `candidate-main-manifest.xml`, `candidate-debug-manifest.xml`: candidate source inputs.
- `merged-release-manifest.xml`, `merged-debug-manifest.xml`: exact-candidate merged outputs.
- `packaged-backup-rules.xml`, `packaged-data-extraction-rules.xml`: exact-candidate packaged release resources.
- `release-manifest-build.txt`, `debug-manifest-build.txt`, `release-apk-build.txt`: full manifest and APK build transcripts.
- `apk-manifest.xml`, `apk-backup-rules.xml`, `apk-data-extraction-rules.xml`: decoded packaged APK contents.
- `apk-signature-verification.txt`, `release-apk-fingerprint.txt`: signature and artifact identity record.
- `SHA256SUMS.txt`: integrity manifest for all files in this packet except itself.


