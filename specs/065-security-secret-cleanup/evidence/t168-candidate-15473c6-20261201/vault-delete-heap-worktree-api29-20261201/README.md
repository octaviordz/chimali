# T168 Vault Repository Delete — API 29 Worktree Heap Supplement

## Run identity

- Candidate context: 15473c612ff89c472805f945170854afad6d0bc3 / tree 938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a.
- Executed worktree: cc47ffebca82b082fb5a71511a72de6e22ce0c52 / tree f3c59769b4a0892d8715ebdda6964f403516b935.
- This is modified-worktree test evidence, not candidate-bound evidence. The heap test source is uncommitted.
- At capture commit `cc47ffeb`, tracked production blob IDs for `VaultRepositoryImpl.kt` (`2c976eb554c2b938b8b7d214fa9eb9309648ea0b`), `VaultModule.kt` (`c4e81fb8cc018c5a3075e238fc4ee3969f821ee7`), and `EncryptedDriverFactory.kt` (`f495c5dbd2ddc9d457ff7c0780d7d9de136a7a6c`) matched candidate `15473c6`. The worktree now includes a separate cancellation-propagation change to `VaultRepositoryImpl.kt`, captured and tested in `vault-cancellation-cleanup-worktree-20261201/`; this later change was not in the heap run.
- Device: physical Xiaomi Mi A2 / Android 10 / API 29; fingerprint xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys; ADB serial 2ac6876.
- The heapAudit build uses isolated application ID `com.chimali.heapaudit` (`.heapaudit` suffix in `app/build.gradle.kts`), so `databaseModule` opened the audit package's private `vault.db`, not the normal `com.chimali` package's database. The isolated app and test packages were uninstalled after capture.
- Run: t168vaultdelapi29dec1.
- Test: LeakCanaryMnemonicOwnerTest.vaultRepositoryDeleteClearsSyntheticReturnedStateOwners.
- Instrumentation output: OK (1 test).
- Target heapAudit APK SHA-256: AD41BD7F33DB05B0B9CE2297AFF37DAA7454CA70F39F0CA003395C93097143B0.
- heapAudit test APK SHA-256: E076504D595D3DF8DDB4C8911EF668B3AD88685A77C0B2DBECB5BC13E8E3760C.
- Test source SHA-256: ABFE30C4BB0C21170E4AC9B610BC82E42AB129D61C8F64C93389742B38627BF1.
- Reference-aware inspector source SHA-256: 095F98DF4A0793F8A7619ED02FD1A0396040F308DB2C5B14147A545431F70F22.

## Heap observations

The test creates a random synthetic vault row through the production VaultService and encrypted database wiring; it queries only that UUID. It verifies the row is inserted, deleted, and the aggregate state is tombstoned. The fixture holds a named static VaultItem owner at the active checkpoint, then deletes the row, clears its test-owned arrays and references, and closes its local Koin graph before deleted/terminal checkpoints.

| Checkpoint | Title marker | Payload marker | CRDT marker | Positive control |
|---|---|---|---|---|
| Baseline | 0/3 rooted | 0/3 rooted | 0/3 rooted | 2/3 rooted |
| Active | 1/6 rooted | 0/4 rooted | 1/5 rooted | 2/2 rooted |
| Deleted | 0/7 rooted | 0/4 rooted | 0/4 rooted | 2/2 rooted |
| Terminal | 0/7 rooted | 0/4 rooted | 0/4 rooted | 2/2 rooted |

At the active checkpoint, the rooted title char array and CRDT byte array lead through LeakCanaryMnemonicOwnerTest.heapAuditVaultDeleteItemOwner to the synthetic VaultItem. The payload marker had no rooted match even while active. The positive control remained rooted in all four dumps. Exact marker matches that were not rooted remain in deleted/terminal dumps; their origin and lifetime are unknown.

Raw HPROFs, marker dictionary and capture metadata remain outside Git at D:\SEC065-heap-t168-vaultdelete-worktree-api29-20261201. Their SHA-256 values are recorded below. The folder has inheritance disabled; recursive verification found only the current operator and SYSTEM with Full Control on all 13 retained objects, with no inherited ACEs. The isolated heapAudit and test packages were uninstalled after capture.

## Limits and review status

This demonstrates Java-heap strong reachability only at the captured checkpoints, in a synthetic debug heapAudit build on one API 29 device. The test explicitly clears its test-owned item after deletion; this is not proof that all production owners or SQLCipher/database/page-cache/provider/native/media copies are erased. It is not zeroization or physical-erasure evidence and does not test production R8/signing. The unrooted matches have unknown origin. This run does not change reviewer row U-VAULT-REPOSITORY-READ-OWNER-001, the original 347-row Do not approve disposition, or T168 status. T168 remains open.

## Raw artifact SHA-256 values (outside Git)

- baseline HPROF: BC530F3690B8AA48FAEAA0F5F3B3F34ABB8F4F527143837197692175FD3706AF
- active HPROF: E1DBB09FE548B5F4E207DF9E9BBC796A6BC1AC6C515BE840C329BD57499D442E
- deleted HPROF: 8604493C0DCB124EBEF0B867A3527BE273C56C6A007F05322C3B5DFACDCC2B58
- terminal HPROF: 2FDF18168264EA1D087B4E4742001F39DC8FA5CB858A606FA21FD392F16F5A37
- expected-marker dictionary: 91E8BA55BCD6A57356B5A8D23539DB35BF137EA0ADF4AF221CA1CC1027C0172D

- capture-summary.json SHA-256: 901935DFDE80D9A944AD6D4B4B73CE4B662E5D8B0D64C23C9FF33E5C757B0E57
