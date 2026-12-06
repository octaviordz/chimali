# Candidate 9321715 API 35 app-switch safe-skip retry 2 — 2026-12-05

## Identity and result

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Controller run: `932-api35-app-switch-retry2-20261205`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Controller / classifier SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4` / `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Controller record SHA-256: `0656c63901848865d28ecc2f00352b3e3f62b164a9b953dceb1bc92552f712d9`

The controller confirmed target backgrounding and reported `SkippedOwnershipUnavailable`: it could not read current clipboard ownership while backgrounded, so automatic clearing was safely skipped. Timing was verified; the independent observer found `marker-match` with `sensitiveFlag=true`. The observer then performed ownership-checked cleanup and verified absence. Both disposable APK packages were uninstalled and verified absent (`device-cleanup.txt`).

The controller reports `Passed` for this defined safe-skip behavior. This does not claim that automatic clipboard removal succeeded; the marker remained until observer cleanup. The first app-switch attempt is retained separately as Unverified because it had no terminal outcome. Both are synthetic runs on one AOSP ATD emulator; the JSON field `executionMode=physical-device` is generic and not a hardware classification.
