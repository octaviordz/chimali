# T168 Vault Delete Heap Worktree Supplement — 2026-12-01

## Result

The API 35 ATD heap-audit test passed (`OK (1)`) for a random synthetic vault item using the production `VaultService`, encrypted database wiring, and vault aggregate. The test confirmed the synthetic row existed after save, was absent after `deleteItem`, and its aggregate state was tombstoned. It queried only the random test ID. No user vault rows were enumerated or read.

This is a **modified-worktree** run, not an exact-candidate run. The executed checkout was commit `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / committed tree `f3c59769b4a0892d8715ebdda6964f403516b935`; the instrumentation source had an uncommitted change to hold the synthetic `VaultItem` through a named static owner during the active checkpoint. Relevant production source and Gradle inputs under `app/src/main`, `feature/vault/src/main`, `core/database/src`, and the corresponding module build files were unchanged from candidate `15473c612ff89c472805f945170854afad6d0bc3` when captured. The instrumentation test source SHA-256 was `ABFE30C4BB0C21170E4AC9B610BC82E42AB129D61C8F64C93389742B38627BF1`.

## Heap observations

Run ID: `t168vaultdelapi35dec3`; device: API 35 ATD emulator `emulator-5554`; instrumentation method: `vaultRepositoryDeleteClearsSyntheticReturnedStateOwners`.

| Checkpoint | Title marker | Payload marker | CRDT marker | Positive control |
|---|---:|---:|---:|---:|
| Baseline | 3 matches, 0 rooted | 3, 0 | 3, 0 | 3, 2 rooted |
| Active | 9 matches, 1 rooted | 7, 0 | 8, 1 rooted | 3, 2 rooted |
| Deleted | 10 matches, 0 rooted | 7, 0 | 7, 0 | 3, 2 rooted |
| Terminal | 10 matches, 0 rooted | 7, 0 | 7, 0 | 3, 2 rooted |

At the active checkpoint, the rooted title `char[]` and CRDT `byte[]` paths led through `LeakCanaryMnemonicOwnerTest.heapAuditVaultDeleteItemOwner` to the synthetic `VaultItem`. The payload marker had no rooted match even while active. After deletion, the test explicitly zeroed the test item, removed that static test owner, cleared marker references, and closed its local Koin graph; no synthetic marker object was reachable from the inspected GC roots at the deleted or terminal checkpoints. The positive control remained rooted throughout, showing that this analyzer run could find its controlled static root.

The inspector still found exact marker matches that were not reachable from the captured GC roots after deletion. Their origin and lifetime are unknown. This observation is limited to Java heap graph reachability at these checkpoints. It does not establish that all repository, database, native/provider, stack, runtime, or filesystem copies were cleared; it is not zeroization or physical-erasure proof. The test's explicit static test owner and explicit cleanup also mean the result does not independently prove that production code clears every possible returned-state owner.

## Run integrity and retained artifacts

The runner reported four heap stages for process `22199` and `OK (1 test)`. HPROF SHA-256 values:

| Artifact | SHA-256 |
|---|---|
| `t168vaultdelapi35dec3_baseline.hprof` | `27ECE19C88EBE2C33B63C00FC7585932A3BE07289278909CBDC9B296AC177A40` |
| `t168vaultdelapi35dec3_active.hprof` | `4777D41B954CF790029F031D45C1C15258172EE4AA670F421E40708245AAF559` |
| `t168vaultdelapi35dec3_deleted.hprof` | `3B3A2C0DF31F83C50519AF8248964B9118A647FC840A9F500546836F319B847B` |
| `t168vaultdelapi35dec3_terminal.hprof` | `F6EADA5A1C6C1986DB7C3A97B30CBBD40419451E221D71811F3CE0CC10124D85` |

Sanitized capture summary SHA-256: `A6AB4EAB1A5A30F4B40A96C661A7CECA01E33970A18DAA57A88AD65D534E7889`. Expected-marker dictionary SHA-256: `8B7317126A1B35F8AA31A1243D38C945F01086E85DD4A55604859FADE3E6E5E2`. Analyzer output SHA-256: `3B9DFB1F234C676B5D7C6C4F1BE2CB056898B64F100CAC7F6A58D227F94D82B1`. App APK SHA-256: `EB0645D6C6C136F036F2599EA484AE2D401740CF88D0317BDF9C97AC074F386C`; test APK SHA-256: `EFF8F13EDBD94F57FE70D6E90D28406F8B6074E91B3E547EB2454C09F88EB91E`.

Raw HPROFs, marker dictionaries, analyzer outputs, APKs, and capture metadata remain outside Git under `D:\SEC065-heap-t168-candidate-15473c6-20261201\vault-repository-delete`. Inheritance is disabled and explicit full-control access is limited to the current operator and SYSTEM across all 19 audited files and directories; verification found zero unexpected access entries. The synthetic audit packages were uninstalled after capture. A prior attempt `t168vaultdelapi35dec1` stopped at a test-app cast before database access; a second successful test run `t168vaultdelapi35dec2` lacked rooted active markers and is superseded for reachability analysis by this run. Those earlier run artifacts remain retained in the restricted evidence location.

## Review and candidate status

The new capture does not change candidate `15473c6`'s existing **Do not approve** disposition or its 343 unresolved reviewer rows. This worktree test source must be committed and a new candidate captured before this evidence can be treated as candidate-bound or submitted for candidate-specific independent review. T168 remains open.
