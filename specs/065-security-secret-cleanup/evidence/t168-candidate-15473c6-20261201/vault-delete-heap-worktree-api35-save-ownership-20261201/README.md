# T168 Vault Delete Heap Capture — API 35 Modified Worktree

## Run

- Run ID: `t168vaultsaveapi35dec1`.
- Device: API 35 AOSP ATD emulator `emulator-5554`.
- Test: `LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners`; instrumentation passed **1/1**.
- Worktree: branch `lab/or/chimali`, HEAD `cc47ffebca82b082fb5a71511a72de6e22ce0c52`, committed tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- The current heap test now reflects the save-input ownership fix: after `saveItem` it asserts the submitted item buffers are zero, reloads the synthetic row into a separately owned item for the active checkpoint, then deletes the row and clears that active item.

The run used only a random synthetic vault row with the production `VaultService`, vault repository and encrypted database graph. It queried the exact random test ID and did not enumerate or read other vault entries. The app and instrumentation packages were uninstalled afterward, and the four `/data/local/tmp/heapdump-*` files created by this run were confirmed absent.

## Strong-reachability results

The reference-aware inspector skips `java.lang.ref.Reference.referent`; its source SHA-256 is `095f98df4a0793f8a7619ed02fd1a0396040f308db2c5b14147a545431f70f22`. The positive control is rooted at all checkpoints.

| Checkpoint | Title marker | Payload marker | CRDT marker | Positive control |
|---|---:|---:|---:|---:|
| Baseline | 0/3 rooted | 0/3 rooted | 0/3 rooted | 2/3 rooted |
| Active | 1/9 rooted | 1/8 rooted | 1/8 rooted | 2/3 rooted |
| Deleted | 0/10 rooted | 0/7 rooted | 0/7 rooted | 2/3 rooted |
| Terminal | 0/10 rooted | 0/7 rooted | 0/7 rooted | 2/3 rooted |

The active rooted paths for all three mutable arrays lead through the test's explicit static `VaultItem` owner. No synthetic marker is rooted at deleted or terminal checkpoints. Exact marker matches remain in the dumps without a strong GC-root path; their origin and lifetime are unknown. Sanitized analyzer outputs and instrumentation result are stored here and hashed by `SHA256SUMS.txt`.

## Restricted artifacts and limits

Raw HPROFs, expected-marker dictionary, capture summary, instrumentation log, and compiled inspector remain outside Git at `D:\SEC065-heap-t168-worktree-api35-20261201\vault-delete-save-ownership-worktree`. The target and test APKs remain in ignored Gradle build outputs; their SHA-256 values are `af8636a08f493241bd5d8a2200f1fcb0c5da1d7c2034da8eab15308b0a5b685c` (target) and `2df394b56c65adb348f444aaf252a1773e71cb265d6bc8ac35c5ab090035c6b0` (instrumentation). The modified instrumentation test source SHA-256 is `3db7b5911819293dc1b23ef3eaeebda5d238f11900382fa3d28e06a0b32550da`; `VaultRepositoryImpl.kt` is `38eef0d485f2c059fe3dc55b931051dcac1e8137122607543bd4877de3007771` and `VaultService.kt` is `54cd40e02fd9d16e2813d1580dbe463cd0c3d97c2d365fbf1aa496881a935136`. The 17-entry external manifest SHA-256 is `cf1b0729f8082f890dac8f842016f08ff79f87a2fdb75af9fc2e9657fddbde4a`; every entry was rehashed with zero mismatches. Recursive ACL verification found only the current operator and SYSTEM on all objects after correcting inherited Windows temp-file permissions. The restricted external manifest includes the ACL audit.

Raw HPROF SHA-256 values:

- Baseline: `379abc27a2b6aac117838202953d57e60a73e4312f1281f10003b33d1d91b5f1`
- Active: `120d00dd2c73c588551e910b7a101e47119f0cac1dd735ae1073cddbbc164c06`
- Deleted: `4359266cbdbd37c68f9be33a5add298387c30c927db4a02d1e21954aa20e868c`
- Terminal: `e10e9e3b942203a7c96f8f86d75f04b7561593a9b06004c0172fea8a4a07d873`

This is modified-worktree evidence, not candidate-bound evidence for `15473c6`. It shows Java-heap strong reachability only at these checkpoints. It does not prove zeroization, SQLCipher/WAL/page-cache, native/provider, media, or physical erasure, and the test explicitly clears its own active owner. It does not change reviewer row `U-VAULT-REPOSITORY-READ-OWNER-001`, the original candidate-wide **Do not approve** disposition (343 unresolved rows), or T168 status.
