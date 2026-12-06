# Candidate 9321715 API 35 process-termination observation — 2026-12-05

## Identity and result

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Controller run: `932-api35-process-termination-20261205`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Controller / classifier SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4` / `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Controller record SHA-256: `3426d158d7b51a177ba553f911b885c825c044dbfa1bc7dc96fdf7834fc57346`

The candidate-bound synthetic run killed the target background process with `am kill`, waited past the scheduled deadline, and verified timing. The independent observer found `marker-match` with `sensitiveFlag=true`. The outcome is `Observed`: ordinary process termination did not cause the scheduled clipboard cleanup. The observer then completed ownership-checked cleanup; the marker was verified absent after the clear request. Both disposable APK packages were uninstalled and verified absent (`device-cleanup.txt`).

The controller's generic `executionMode=physical-device` value is not a hardware classification; the fingerprint identifies an AOSP ATD emulator. This is one synthetic emulator run and does not establish behavior on physical API 35 devices, OEM variants, production signing/R8, clipboard history, or data erasure beyond the observer's isolated clipboard check.
