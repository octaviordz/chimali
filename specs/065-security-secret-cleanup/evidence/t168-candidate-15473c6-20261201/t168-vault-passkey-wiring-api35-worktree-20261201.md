# T168 Vault/Passkey Wiring Android Test — API 35 Worktree Run

## Result

`VaultPasskeyWiringTest` passed **4/4** on the API 35 Android Test Device emulator `emulator-5554` (`Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`). The class includes the synthetic production vault repository deletion case; it uses a random UUID, queries only that row, verifies its removal and tombstoned aggregate, and clears the test-owned item in `finally`.

## Identity and scope

- Executed checkout commit: `cc47ffebca82b082fb5a71511a72de6e22ce0c52`.
- Executed committed tree: `f3c59769b4a0892d8715ebdda6964f403516b935`.
- Candidate reference: `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`.
- Test source was an uncommitted working-tree edit at execution; this is not an exact-candidate run.
- `shrunkDebug` is debuggable. The Android Gradle Plugin reports that R8 optimization and obfuscation are disabled for this variant. This does not validate production release signing or R8.

## Hashes

| Artifact | SHA-256 |
|---|---|
| `VaultPasskeyWiringTest.kt` | `4B2BDFC729DBE6CAE2D64E4BA85CC788F385A68B4FA8C50E00EC83665D01FB7B` |
| `app-shrunkDebug.apk` | `AF13159145B9A98CB71EB00F7481347D3898D447DEA1010924BA3C180FFC7ABC` |
| `app-shrunkDebug-androidTest.apk` | `6262C4FD1DEA1A664FB0E4FA1E2E30FD2006CACE385AE0428FE6C3130129B9EB` |
| Captured instrumentation output | `BD141CDBA5E04FC158A87FA061032F620CD62798C9B6FBEBAC2389AF6B5BC944` |

The captured output is in `modified-worktree-test/vault-passkey-wiring-api35-worktree-20261201.txt`. This focused run adds no candidate-bound reviewer disposition; T168 remains open.
