# T168 Vault Save Input Cleanup — Modified Worktree

## Finding and change

`VaultRepositoryImpl.saveItem` transferred the caller's payload array directly into a command, which cleared that array when command processing ended, but copied the title and left the original title and CRDT arrays intact. `VaultViewModel` callers already treat submitted `VaultItem`s as consumed and clear them in `finally`.

The repository now makes that ownership contract explicit at the `VaultService.saveItem` boundary: it erases the input item's title, payload, and CRDT arrays from an outer `finally`. This also covers cancellation before the IO block starts and failures before command construction. The interface documents the consume-and-clear behavior. Tests cover successful save persistence, cancellation during aggregate execution, and cancellation before command construction; each asserts all three mutable input buffers are zeroed.

## Identity and validation

- Branch: `lab/or/chimali`.
- HEAD: `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / tree `f3c59769b4a0892d8715ebdda6964f403516b935`.
- This is modified-worktree evidence, not candidate-bound evidence for reviewed candidate `15473c6`.
- Command: `./gradlew.bat :feature:vault:testDebugUnitTest :feature:vault:ktlintCheck --no-configuration-cache --console=plain`.
- Result: **PASS** — 104 unit tests across 23 XML reports, zero failures/errors/skips; KtLint passed.
- Focused integration XML and source SHA-256 values are listed in `vault-save-consumes-input-worktree-20261201-SHA256SUMS.txt`.
- `git -c core.whitespace=cr-at-eol diff --check` passed.

## Limits

The unit suite uses the existing in-memory SQLDelight/SQLite integration path. It does not establish physical-device SQLCipher/WAL/page-cache erasure, heap reachability, production R8/signing behavior, or independent reviewer acceptance. The reviewed candidate and its original disposition remain unchanged; T168 remains open.
