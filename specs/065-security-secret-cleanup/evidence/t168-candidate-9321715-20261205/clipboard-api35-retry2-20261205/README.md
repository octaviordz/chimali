# Candidate 9321715 API 35 clipboard retry 2 — 2026-12-05

## Identity and artifacts

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Run: `932-api35-scheduled-retry2-20261205`
- Controller SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4`
- Classifier SHA-256: `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target audit APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b`
- Observer test APK SHA-256: `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Sanitized controller record: `clipboard-observation-932-api35-scheduled-retry2-20261205.json` (SHA-256 `dc74534f3c03135426ee8bbb23846386723dc4c9adb3170b68d2f73f4677e9f0`)

## Result

**Unverified — device preflight and cleanup could not complete.** The controller failed at `private-token-handoff` with `ObserverPreflightFailed`. No synthetic token was handed to the target or observer, no audit activity was launched, and no clipboard copy or observation occurred. The record reports `syntheticMarkerCleanupStatus: not-needed`; its overall `cleanupSucceeded: false` reflects that the controller could not finish device cleanup while Android's package/activity services were unavailable.

The emulator was offline/restarting during the failed cleanup. After Android services returned, both disposable audit packages (`com.chimali.clipboardaudit` and `com.chimali.clipboardaudit.test`) were uninstalled and a package-list check found neither installed. A separate direct `AndroidJUnitRunner` probe of `ClipboardObserverIsolationTest` ended with `shortMsg=Process crashed`; API 35 logcat reported that the audit target process failed to complete startup. This is a harness/device startup failure, not a clipboard behavior result.

The `executionMode` field in this controller record is a generic non-synthetic invocation label; the device fingerprint above identifies an emulator, not physical hardware. The earlier API 35 attempts remain retained separately. API 35 clipboard behavior remains Unverified.

## Scope limits

This run provides no evidence about publication, the 30-second deadline, cleanup, ownership races, process death, or final clipboard state. The direct instrumentation probe is not included as a passing observer result. Raw logcat and all synthetic marker values are excluded.
