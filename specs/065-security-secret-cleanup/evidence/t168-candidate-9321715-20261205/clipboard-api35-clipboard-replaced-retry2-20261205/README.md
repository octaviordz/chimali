# Candidate 9321715 API 35 clipboard replacement attempt 2 — 2026-12-05

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Run: `932-api35-clipboard-replaced-retry2-20261205`
- Device: AOSP ATD API 35 (`Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`)
- Controller / classifier SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4` / `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Receipt SHA-256: `bca6b2295835828defd19e10b416b3fb728971dfa046a44a3e0ca5936b8d56a8`

As in attempt 1, the old controller reported `Failed (scoped clipboard behavior assertion)` after no target cleanup receipt arrived. Candidate publication metadata was confirmed and the replacement control passed; no target terminal outcome, final independent observation, or timing result was recorded. The observer cleanup cleared its synthetic replacement and verified absence. Both audit packages were subsequently uninstalled and verified absent (`device-cleanup.txt`). This is not evidence that the product erased later clipboard content. The corrected controller retry 3 records the missing outcome as `Unverified` and retains the independent `replaced` observation.
