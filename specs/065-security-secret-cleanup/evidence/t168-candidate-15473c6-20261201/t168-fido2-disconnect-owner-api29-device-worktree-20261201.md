# T168 FIDO2 Disconnect Owner API 29 Device Run

## Result

`BluetoothHidTransportDisconnectDeviceTest#hidDisconnectCancelsPendingAuthenticationAndErasesTheProductionWalletOwner` passed **1/1** on the physical Xiaomi Mi A2 / Android 10 (API 29), fingerprint `xiaomi/jasmine/jasmine_sprout:10/QKQ1.190910.002/V11.0.28.0.QDIMIXM:user/release-keys`.

The instrumentation test constructs the production `BluetoothHidTransportImpl`, `GetAssertionUseCase`, `Fido2CryptoService`, and `WalletMasterSeedProvider` with a synthetic in-memory credential repository and an isolated, randomly named DataStore file. It dispatches a synthetic CTAP2 assertion request into the production transport, verifies that the user decision remains pending and the production wallet session is live, then calls production `disconnect()`. Assertions confirm that the pending decision is cancelled, the wallet generation is invalidated, the ceremony lock is released, and the candidate RP text is erased. `finally` cancels request owners, clears synthetic buffers and session state, and deletes only the isolated test file.

## Boundaries

The test registers a synthetic channel and directly dispatches a parsed HID message. It does **not** call `BluetoothHidDeviceWrapper.initialize()`, obtain the system HID profile proxy, register an HID app, advertise, pair with a host, exchange live Bluetooth reports, or complete a CTAP ceremony with an external client. Therefore it is physical-device evidence for the Android production transport's disconnect and wallet-owner cleanup path, but it does not resolve the independent review's live Bluetooth HID runtime/heap gap. It records assertions in the test, not heap evidence; it does not prove zeroization of every heap/native/provider copy or release R8/signing behavior.

## Source and run identity

This was executed from the current checkout commit `cc47ffebca82b082fb5a71511a72de6e22ce0c52` / committed tree `f3c59769b4a0892d8715ebdda6964f403516b935`. The FIDO2 Android device-test source, Android production source sets, and `feature/fido2/build.gradle.kts` were byte-identical to candidate `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`; unrelated worktree changes remain outside this module. This is source-equivalent evidence for the exercised FIDO2 module, not a full clean-checkout candidate run.

| Artifact | SHA-256 |
|---|---|
| `BluetoothHidTransportDisconnectDeviceTest.kt` | `B0BC21F0B144D4CB253950E3F6DE39B9ADFA8C51B355E04748A2F7F4437EF7D0` |
| `BluetoothHidTransportImpl.kt` | `CA80FD7ED6499831A90C44A4C9F50209766DB7746FE533BDCFE77784A445E488` |
| `BluetoothHidDeviceWrapper.kt` | `9DE69CC7D7C3F6A9CD35B127BAE0697A57419449C074109E3A0B343D8F5F7BBE` |
| `feature/fido2/build.gradle.kts` | `4AE8E19D1B8E9D38DFF81A134660513700D4D892502EBC216EF9CA26A7245EEF` |
| `fido2-androidTest.apk` | `5DA1B9B2B5DD335CA4A140561E7DC032E439AE1844A5D7DCAC41E0CEA2463ABA` |
| Instrumentation output | `49D0DA85B348AD62D81BC55513AA751CEB8C3E73A17F255A7333DAD8674EC671` |

Captured instrumentation output is `modified-worktree-test/BluetoothHidTransportDisconnectDeviceTest-Mi-A2-API29-worktree-20261201.txt`. The test package was uninstalled after the run. This supplement does not change candidate `15473c6`'s **Do not approve** disposition; T168 remains open.
