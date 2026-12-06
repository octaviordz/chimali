# Candidate 9321715 API 35 clipboard replacement retry 3 — 2026-12-05

## Identity

- Candidate commit/tree: `93217150a2639b59cfc425922eb9e28996c28bf0` / `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
- Capture run: `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`
- Controller run: `932-api35-clipboard-replaced-retry3-20261205`
- Device: AOSP ATD API 35, Android 15, `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`
- Corrected controller / classifier SHA-256: `eaf5eb31980e47f512d015771ec9152cdd45e9b0796b56832e05611e8d4d4c66` / `0a900a0bd1e71dab5cfc9bfdc9f12ce7e3e77baf7b6f8e9ebcec7d032f393c7f`
- Target / observer APK SHA-256: `497ba11ae747f6fed09f5558193f26942f6dfd99c1a4093d99183e1bfe4f536b` / `a3396edd5cec9e683c2c4de0bec2b9f894457e20c8fa93d21e2b0099679ffa1d`
- Receipt SHA-256: `b3e62ad966e81a1b79d978d0c3235d772858874ec1593aaeb318ca3db499676d`

## Result

Target publication was `MetadataConfirmed`; the synthetic replacement control was independently recognized as `replaced`. No target cleanup receipt arrived. The corrected controller records `attemptOutcomeObserved=false`, `NoTerminalOutcomeObserved`, timing `unverified`, `behaviorFailure=false`, and status `Unverified` rather than treating missing evidence as a behavioral failure. The independent final observation was `replaced` with `sensitiveFlag=true`. The observer then cleared only its own synthetic replacement and verified absence. Both audit packages were uninstalled and verified absent (`device-cleanup.txt`).

This does not prove that the target service preserved replacement content during a cleanup callback because no target callback was observed. It records that no product cleanup outcome was available and that the replacement remained present at independent observation. No real credential was used; this is one emulator run.
