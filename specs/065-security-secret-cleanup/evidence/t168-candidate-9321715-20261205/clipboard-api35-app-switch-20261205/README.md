# Candidate 9321715 API 35 app-switch observation — 2026-12-05

## Identity and result

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Controller run: `932-api35-app-switch-20261205`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Controller / classifier SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4` / `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Controller record SHA-256: `18bf6fc16002c1727fb9f7299ba50d8c26b33da7ef0ea75c9031729befa9f1ed`

The controller confirmed that the target moved to the background. The independent observer then found the synthetic marker (`marker-match`, `sensitiveFlag=true`), but the scheduled deadline and terminal target outcome were not observed. The controller reports `Unverified`, with `NoTerminalOutcomeObserved`; do not infer that app-switch cleanup succeeded or failed. The marker was subsequently removed through ownership-checked observer cleanup and verified absent. Both disposable APK packages were uninstalled and verified absent (`device-cleanup.txt`).

The generic controller value `executionMode=physical-device` does not identify hardware; the fingerprint identifies an AOSP ATD emulator. This one synthetic run does not establish production R8/signing, physical-device/OEM behavior, clipboard history behavior, or broader data erasure.
