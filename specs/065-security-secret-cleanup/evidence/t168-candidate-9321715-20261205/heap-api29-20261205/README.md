# Candidate 9321715 synthetic heap supplement — API 29

**Candidate:** `93217150a2639b59cfc425922eb9e28996c28bf0` / tree `ff52d8c8c27220b4bf4e83778bf36a0fea4824b5`
**Device:** Physical Xiaomi Mi A2, Android 10 / API 29 (`2ac6876`)
**Raw artifact directory:** `D:\temp\SEC065-heap-audit-candidate-9321715-20261205` (restricted ACL; HPROFs and marker dictionaries are not in Git)

## Capture

Five exact-candidate `heapAudit` instrumentation runs passed (`OK (1 test)`, exit code 0, no collector cleanup errors), covering mnemonic derivation/disposal, passkey identity disposal, repository deletion, vault detail disposal, and vault payload disposal. The 20 captured HPROFs were analyzed with the candidate-bound `HeapMarkerInspector.java` and LeakCanary Shark 2.14. The APK, test source, collector, inspector, device fingerprint, each HPROF digest, marker dictionary digest, analysis digest, and run identity are recorded in `heap-evidence-manifest.json`.

The positive-control marker was rooted in all 20 HPROFs. The 39 target marker entries were rooted while their synthetic owners were active. No target markers were strongly rooted in any disposal/deletion or terminal checkpoint. Unrooted marker hits remain (77 across all analyzed result rows); their origin is unknown and they are not evidence of a retained production owner.

## API 35 attempt

The API 35 ATD emulator could not provide a complete cohort. The first mnemonic invocation reported `Process crashed` before a checkpoint. After clearing only the isolated audit packages, a retry captured baseline and derivation HPROFs but exceeded the collector's 330-second bound before test completion; that invocation is incomplete and excluded from the API 29 results. Attempt identities and partial HPROF hashes are disclosed in the manifest. There is no API 35 heap conclusion for candidate 9321715.

## Scope and limits

These are synthetic values in the isolated, debuggable `heapAudit` variant on one physical API 29 device. Strong-root analysis covers only recorded roots and the inspector's enumerated managed-heap edges. Zero rooted matches do not establish byte zeroization, absence from unrooted memory, native/provider/OS cleanup, production R8 or signing, process-death cleanup, or storage/physical-media erasure. The new `VaultViewModel` reload-failure regression is a unit-test result in the candidate coverage capture; this repository-delete heap cohort does not directly exercise that failure path.

The audit target and test packages were removed from both devices after capture. Independent reviewers requiring raw HPROFs or marker dictionaries need controlled access to the restricted local directory. `heap-evidence-row-map.csv` is only an author-prepared navigation aid; it assigns no reviewer disposition.