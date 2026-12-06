# Candidate 9321715 API 35 clipboard replacement attempt 1 — 2026-12-05

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Run: `932-api35-clipboard-replaced-20261205`
- Device: AOSP ATD API 35 (`Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`)
- Controller / classifier SHA-256: `b64a7644f82818c8b09d1e4d9afc1e3b386a4310026d5c5fa523ce174d18eab4` / `5e7673ce29c9266d259f0fed0e8992ea93c61879e6e22e1dc401231ba70b04b4`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Receipt SHA-256: `e4061527dc153f03e807531033e62d287bff8b40d905b5c136fa2e5f2d8402d6`

The old controller reported `Failed (scoped clipboard behavior assertion)`, but the record shows this was caused by no target cleanup receipt arriving within the wait. The target copy receipt was `MetadataConfirmed`; both positive and replacement controls passed; there was no target terminal outcome, final independent observation, or timing result. The observer cleanup cleared its synthetic replacement and verified absence. Both audit packages were subsequently uninstalled and verified absent (`device-cleanup.txt`). This record does not establish that product cleanup ran or that it cleared another app's clipboard entry. See the corrected controller retry 3 and its `Unverified` result.
