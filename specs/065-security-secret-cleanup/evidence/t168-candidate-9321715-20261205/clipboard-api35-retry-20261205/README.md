# Candidate 9321715 API 35 clipboard retry — 2026-12-05

## Identity and artifacts

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Run: `932-api35-scheduled-retry1-20261205`
- Controller SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4`
- Classifier SHA-256: `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target audit APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b`
- Observer test APK SHA-256: `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Sanitized controller record: `clipboard-observation-932-api35-scheduled-retry1-20261205.json` (SHA-256 `e48f31b75cd469314237e2be5635085eff2f5e42758eb902b63ae7adf98c3a82`)

## Result

**Unverified — observer/controller preflight failure.** The controller stopped at `observer-wait-control-match-result` with `ObserverResultUnavailable`. No match/mismatch control, target readiness, target outcome, or clipboard observation was recorded. The audit target activity was not launched, so this attempt provides no evidence about candidate clipboard publication or scheduled cleanup.

The controller record reports `syntheticMarkerCleanupStatus: not-needed` and `cleanupSucceeded: true`. Logcat showed the observer process failed to attach and was killed for start timeout before the target activity was launched. The `clipboardAudit` target and observer test packages were uninstalled after the attempt; a package-list check found neither package installed. This establishes test-fixture cleanup only, not target clipboard cleanup behavior.

The prior API 35 attempt remains intact in `clipboard-api35-attempt-20261205/`. Neither attempt supports an API 35 clipboard behavior claim. Do not combine this failure with the successful API 29 observations or treat it as a candidate behavior failure.

## Scope limits

No synthetic password was copied in this run. No scheduled 30-second removal, process-death behavior, ownership race, or final clipboard state was measured. API 35 clipboard behavior remains Unverified. The record excludes raw logcat and all synthetic marker values.
