# Candidate 9321715 API 35 clipboard scheduled-attempt retry 3 — 2026-12-05

## Identity and artifacts

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Controller run: `932-api35-scheduled-retry3-20261205`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Controller SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4`
- Classifier SHA-256: `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target clipboardAudit APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b`
- Observer test APK SHA-256: `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Controller record: `clipboard-observation-932-api35-scheduled-retry3-20261205.json` (SHA-256 `3655760f3c44ea694cb3e7b1d01533ed0f0595ac2f7b5452e6a7323098569efb`)

## Result

The exact-candidate synthetic `scheduled-attempt` run passed. The controller recorded `ClearRequestSubmitted`, verified scheduled timing, and completed cleanup. At 1,108,587 ms elapsed realtime, the independent observer classified the clipboard as `absent`; the controller recorded `marker-not-present-at-observation`. The audit target and observer packages were subsequently uninstalled, and package-list verification confirmed both absent (`device-cleanup.txt`).

The JSON's generic `executionMode=physical-device` value is inaccurate for hardware classification. The recorded fingerprint identifies an AOSP ATD emulator, not a physical device. No real credential was copied.

## Scope limits

This supports only the synthetic scheduled-clear path on this API 35 emulator. It does not cover process death, force-stop, app switching, ownership replacement races, other API 35 OEMs, production R8/signing, OS clipboard history, or heap/native/provider/storage erasure. The other API 35 cases remain unverified. The independent reviewer should reassess affected rows and retain these limits.
