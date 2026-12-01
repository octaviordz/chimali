# T168 Candidate-Bound Runtime, Heap, and Clipboard Evidence

**Candidate:** `15473c612ff89c472805f945170854afad6d0bc3`  
**Tree:** `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Build state:** clean detached checkout at the exact candidate; isolated `heapAudit` and `clipboardAudit` variants; both are debuggable audit builds, not production signing/R8 evidence.  
**Original review:** Do not approve; 343 of 347 rows unresolved. This addendum does not change those dispositions.

## Heap lifecycle captures

The exact candidate built with:

```powershell
.\gradlew.bat :app:assembleHeapAudit :app:assembleHeapAuditAndroidTest -PchimaliTestBuildType=heapAudit --no-configuration-cache
```

The build succeeded. Four synthetic lifecycle tests then passed individually on API 35 ATD emulator `emulator-5554` (`Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`):

| Cohort | Test | Stages | Rooted synthetic marker slots by stage |
|---|---|---|---|
| Mnemonic/recovery | `activityDisposalClearsSyntheticMnemonicOwnerWithoutRetainingLifecycleObjects` | 5; test `OK (1)` | baseline 0/4; derivation 0/4; active 3/4; disposed 0/4; terminal 0/4 |
| Passkey identity | `credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners` | 3; test `OK (1)` | baseline 0/5; active 5/5; terminal 0/5 |
| Vault note | `vaultDetailDisposalClearsSyntheticNoteAndStoredItemOwners` | 4; test `OK (1)` | baseline 0/7; active 7/7; disposed 0/7; terminal 0/7 |
| Vault password/card | `vaultPasswordAndCardDisposalClearsSyntheticPayloadOwners` | 4; test `OK (1)` | baseline 0/21; active 21/21; disposed 0/21; terminal 0/21 |

The positive-control marker remained reachable as two objects at every checkpoint in all four cohorts. The inspector found unrooted exact-marker matches after disposal/terminal: mnemonic 12 matches at disposed and 10 at terminal; passkey 32 at terminal; Vault note 21 at both disposed and terminal; Vault password/card 126 at both disposed and terminal. These matches have unknown origin/lifetime and are not proof of retained live objects. The rooted-object result is limited to Java heap graph reachability at the captured checkpoints; it does not prove zeroization or physical erasure.

These captures partially support review of `U-APP-MNEMONIC-LEAK-TEST-001` and `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001`. Vault UI lifecycle captures do not exercise `VaultRepositoryImpl` deletion or SQLCipher transaction behavior and do not close `U-VAULT-REPOSITORY-READ-OWNER-001`. Native/provider/database copies, production R8/signing, other API/OEM behavior, and uncaptured owners remain outside scope.

**Correction (2026-12-01):** The initial API 29 analysis incorrectly traversed `java.lang.ref.Reference.referent` as a strong edge and therefore misclassified Cleaner/Keystore paths as rooted. That provider-retention interpretation is withdrawn. Reanalysis of all 16 API 29 and 16 API 35 HPROFs with reference-aware inspector SHA-256 `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22` found matching strong-reachability counts on both cohorts: mnemonic 0/4 rooted slots at baseline, 3/4 active, 0/4 disposed and 0/4 terminal; passkey 0/5 baseline, 5/5 active, 0/5 terminal; Vault note 0/7 baseline, 7/7 active, 0/7 disposed and terminal; Vault password/card 0/21 baseline, 21/21 active, 0/21 disposed and terminal. The API 29 raw manifest was regenerated to 97 entries (SHA-256 `e8298f14604bbf6bd5d3b841f896d4032a050d4d24d784b127198cf0c50e9bc9`); API 35 manifest: 95 entries (SHA-256 `331d7c5a41dcace2151a8d72df99bce7e5d282e34136c83d66553945315cefd7`). Original analyzer outputs remain preserved and are superseded. These findings concern Java heap strong reachability at capture checkpoints only; they do not prove zeroization, complete heap absence, native/provider/database/page-cache behavior, or physical erasure. Full corrected stage records and controlled artifact locations are in `t168-candidate-api29-heap-follow-up-20261201.md` and `t168-reference-aware-heap-analysis-correction-20261201.md`.

## Clipboard observer and scheduled cleanup

The candidate's isolated `clipboardAudit` APK pair was built from the same checkout. `ClipboardObserverIsolationTest#observerUsesSeparateProcessAndMetadataOnlyControls` passed 1/1 on each device:

| Device | Test | Controls and cleanup |
|---|---|---|
| API 35 ATD emulator `emulator-5554` | 1 passed | Match and mismatch controls report `EXTRA_IS_SENSITIVE=true`; observer PID is separate; ownership-checked cleanup and follow-up observations pass. |
| Physical Xiaomi Mi A2/API 29, serial `2ac6876` | 1 passed | Same controls and post-cleanup checks pass. |

The host-controlled `scheduled-attempt` procedure separately exercised the synthetic clipboard audit target on both devices. Each run confirmed publication metadata, a 30,000 ms scheduled deadline, `ClearRequestSubmitted`, and an independent observer result of `absent`; the target process stayed alive throughout.

| Device | Run ID | Cleanup request after deadline | Independent absent observation after deadline |
|---|---|---:|---:|
| API 35 ATD emulator `emulator-5554` | `t168cand15473api35sched1201` | 31 ms | 290 ms |
| Physical Xiaomi Mi A2/API 29 | `t168cand15473api29sched1201` | 38 ms | 345 ms |

Both scheduled-attempt procedures used synthetic data, remained awake/unlocked, and verified the marker absent. Those scheduled-attempt runs do not test app-switch delay, process death, locked sleep, OEM background restrictions, clipboard replacement races, production signing/R8, or non-audit UI code paths. Separate exact-candidate APK runs for process termination and force-stop are recorded below. The JSON field `executionMode` says `physical-device` for both runs; it is a generic non-synthetic invocation label, not hardware classification. The API 35 emulator identity above comes from its device fingerprint.

Additional exact-candidate APK observations were captured on the physical Mi A2/API 29 for ordinary process termination and force-stop. Each waited 31 seconds, then found the synthetic sensitive marker still current; each result is **Unverified** because no terminal cleanup receipt was available. The separate observer verified ownership, submitted cleanup, and observed absence. Machine records, candidate APK digests, host-controller digest and cleanup details are in `clipboard-api29-candidate-process-termination-20261201/README.md` and `clipboard-api29-candidate-force-stop-20261201/README.md`. The candidate app/observer APKs are exact; the host controller is a recorded modified-worktree tool, not part of the candidate. These observations do not establish app-driven cleanup after termination or behavior during locked sleep, OEM restrictions, other devices, or production signing/R8.

This evidence is relevant to `U-CLIP-TARGET-AUDIT-ACTIVITY-001`, `U-CLIP-OBSERVER-ACTIVITY-001`, and `U-CLIP-OBSERVER-ISOLATION-TEST-001`. It does not establish all production callers or all clipboard terminal outcomes.

## Exact source and build identities

| Artifact | SHA-256 |
|---|---|
| `LeakCanaryMnemonicOwnerTest.kt` | `b8ba270b3278823b96d1592b7af74a06ec8dda5ed2638fb9cc6d2e7474745ace` |
| `PasskeyCredential.kt` | `6f2839f0b87401d2a0ae2b04c263d5d66ca15fd94a22235771b4bed4bb3c6d04` |
| `ClipboardTargetCopyActivity.kt` | `069d80cabe960d3d7c5db795bfd74e4138291169eb0231899c562ddb25d0ee66` |
| `ClipboardObserverActivity.java` | `acd092ba8fb10c85044f437af9315ee51908e06f0b82c687f27f67b2ac4af699` |
| `ClipboardObserverIsolationTest.kt` | `28ee68d4e452171803b50b4a68357279c2f1a9a13409514bb43e652763a877f2` |
| `run-heap-capture.ps1` | `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2` |
| Candidate `HeapMarkerInspector.java` | `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036` |
| Reference-aware reanalysis inspector (external analysis tool) | `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22` |
| `run-clipboard-observation.ps1` | `247f4c40b23da628373869fc004892084aee51882619366e2f74913671401e1f` |
| `clipboard-observation-classification.ps1` | `c9daf647f28aa64781e24ccf430f4445297f8f84591b416b16a153cb1b63713b` |
| `heapAudit` app APK | `0415bbd6b2f789b471647e18c4ab53de3689af10d4a6b8484ef4d712926f0829` |
| `heapAudit` test APK | `119d31e852f9417c0921351cd88ea40856d18e5c1c96df70c07896939aa50f46` |
| `clipboardAudit` app APK | `00489cc74c0a659e66d757618e8a3c2789eec8a4c8bef26952621eda137a88c8` |
| `clipboardAudit` test APK | `3fe4def8304bb8bba3a74c9d7db41a9de82f2890ec85d332ff9511dd066961b3` |

## Restricted evidence and cleanup

Raw HPROFs, marker dictionaries, original and corrected analyzer output, APKs, summaries, and metadata-only clipboard records are retained outside the repository at `D:\SEC065-heap-t168-candidate-15473c6-20261201`. The regenerated recursive SHA-256 manifest has 95 entries, zero digest mismatches, and SHA-256 `331d7c5a41dcace2151a8d72df99bce7e5d282e34136c83d66553945315cefd7`. Its files and subfolders have inheritance disabled and explicit full control only for the current operator and SYSTEM; the recursive ACL audit found zero unexpected ACEs. The HPROFs and expected-marker dictionaries are not committed.

The isolated audit APKs were uninstalled from both devices after capture. Git removed the temporary worktree registration, but Windows reported `Invalid argument` while Git was deleting `D:\temp\chimali-t168-candidate-15473c6-runtime-20261201`; the residual directory remains and direct recursive cleanup was blocked by the desktop's automatic action review. Treat that path as a partial, unused checkout/build residue; it is not registered as a worktree. The evidence folder retains sanitized reports and manifest references only. The full review remains **Do not approve**, with 343 unresolved rows. Reviewer reassessment is required for these supplemental results; T168 stays open.
