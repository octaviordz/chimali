# Candidate source delta — 9321715

Compared with candidate `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce`, this exact candidate changes two source files:

| Path | Change | Candidate SHA-256 |
| --- | --- | --- |
| `feature/vault/src/main/java/com/chimali/feature/vault/internal/VaultViewModel.kt` | On successful item deletion, immediately removes matching list owners from state and zeroes title/payload/CRDT buffers before list reload. | `334d888466bb3aa672ae3dd0c484e955457ba7de0086ba83ac7142024850a8ae` |
| `feature/vault/src/test/java/com/chimali/feature/vault/internal/VaultViewModelTest.kt` | Adds a synthetic regression for successful deletion followed by failed list reload; asserts state removal and all three mutable buffers are zero. | `a594d646fbb9ece8f554501bd6ea9b2bfb79b94fd06371124daca719ecc440a4` |

The new test is present in exact capture `1d32ed62-c8db-4f5b-a3f6-c4ebd9fe683d`; its JUnit report digest is recorded in `test-report-attribution-audit.json`. No production R8, heap erasure, or provider/native cleanup claim follows.
