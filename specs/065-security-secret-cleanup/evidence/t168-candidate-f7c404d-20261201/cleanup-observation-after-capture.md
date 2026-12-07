# Post-capture temporary filter observation

- Candidate: `f7c404d2823d54c2d300046e2707d1c52d7d87f6` / tree `2be8a74e4a7dbdae4968900ff8869a16e7154842`
- Capture run: `5630134f-5f2c-478c-801e-b3d4975b0433`
- Device: Android 15 / API 35 x86_64 ATD, `emulator-5554`
- Observation date: 2026-12-01

The capture reported that cleanup of the private FIDO2 test-filter file failed because `run-as` could no longer find package `com.chimali.fido2.test` after the Gradle workload.

Post-run checks found:

- The package manager returned no APK path for `com.chimali.fido2.test`; a direct `run-as` attempt returned `unknown package`.
- The run-specific staged file `/data/local/tmp/chimali-coverage-not-tests-5630134f-5f2c-478c-801e-b3d4975b0433.txt` was absent.
- The app-private path could not be inspected after the test package was removed. The absence of an accessible package does not provide a direct read-back of that private file.

**Disposition:** the staged temporary file is verified absent. Cleanup of the private app-data copy remains **Unverified** because it could not be read after package removal. This does not change the completed capture or comparison result. No unrelated, older temporary files on the emulator were modified.
