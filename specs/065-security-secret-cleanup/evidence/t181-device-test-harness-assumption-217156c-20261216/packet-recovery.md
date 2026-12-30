# Original harness packet recovery

All 14 entries in the original manifest matched the retained packet during review. The test source matches the raw Git blob at candidate `217156c`. See the [source binding correction](source-binding-correction.md) for the original CSV field error.

The original APK is available in the local evidence packet at `apk/fido2-androidTest.apk` and matches the original manifest. This record does not rerun the APK.

The local original `device-info.txt` matches the manifest at SHA-256
`a7add6c5997c9a33b5694b87ad7d80af39f000860e4d9a39e73ae47312e738fa`. Review the
[redacted device receipt](device-info.redacted.txt) in Git and use the
local original for exact packet verification.
