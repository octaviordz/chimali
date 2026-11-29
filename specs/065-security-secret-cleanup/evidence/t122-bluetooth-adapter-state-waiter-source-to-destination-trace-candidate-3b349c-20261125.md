# Bluetooth adapter state waiter source-to-destination trace — candidate 3b

## Candidate identity

- Frozen commit: `3b349c903db7fa495133d29e71d9ebc802980ef0`.
- Frozen tree: `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Candidate checkout: `D:\octav\source\repos\.worktrees\chimali\sec065-t123-candidate-3b349c`; clean at the frozen commit when inspected.

## Source and route identities

| Source | Candidate SHA-256 | Relevant route |
|---|---|---|
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothAdapterStateWaiter.kt` | `8bff2fc5eeb65ccd8a801714dc2c46a5bf427fc29af88a077802062cb179ba1a` | Two fixed Kermit calls: bounded TURNING_ON `Logger.d`, and `Logger.e` on `SecurityException`. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/Fido2Initializer.kt` | `8b352b6aaff0f3682e53336e8513b1b45de9e2810b6771a05335619c94e8c5db` | Adds privacy-scrubbed Logcat only when `isDebug`; always adds `LocalCrashReportingLogWriter`. |
| `core/common/src/androidMain/kotlin/com/chimali/core/common/BuildVariant.kt` | `1fce595afb70d1c765f916db5a296d3c3c79624304a0c2de952777f2bfdb0371` | `isDebug` reflects the application's `FLAG_DEBUGGABLE`. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/PrivacyScrubbingLogWriter.kt` | `a85df698762a984a2eaf5d76f25b4312dc7535b79c79e8f3c91d38e6839e8518` | Scrubs messages and strips throwable details before forwarding to Logcat. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/util/logging/LocalCrashReportingLogWriter.kt` | `ac8bb158f7ade974f93937006a50b839830be530e11a0ef8b547af3e43c32036` | Scrubs messages and drops severities below INFO before file output. |
| `feature/fido2/src/commonMain/kotlin/com/chimali/fido2/util/logging/PrivacyLogScrubber.kt` | `b5105885eca0fcde0109fe8cfcd44f118837a25a888ca2f6720a5ef6059f7e48` | Shared message scrubber used by both configured writers. |

## Branch and destination classification

`waitForBluetoothToTurnOn()` reads the adapter state and emits a DEBUG message only while it is `STATE_TURNING_ON`, with a fixed 500 ms delay and a local attempt number bounded to 1–10. It then re-reads state. The message contains no adapter identity, address, device name, permission detail, exception, or user data. In debug builds it routes through the scrubbed process Logcat writer; the private writer drops DEBUG. In non-debuggable release builds, the initializer does not configure Logcat and the private writer drops DEBUG, so this branch has no configured destination.

If reading `adapter.state` throws `SecurityException`, the waiter emits the fixed ERROR `registerApp: Failed to query Bluetooth state (permission denied)` and returns `BluetoothAdapter.ERROR`. In debug builds the message routes through scrubbed Logcat and the private file writer; in non-debuggable releases it routes to the private file only. The throwable is not passed to Kermit. The synthetic SecurityException release-derived output check is recorded in `t122-bluetooth-adapter-waiter-release-destination-api29-api35-candidate-3b349c-20261125.md`.

## Evidence boundary

This is a static source/configuration trace. The `STATE_TURNING_ON` wait/retry path has not been dynamically exercised, and the listed destination behavior is derived from the exact candidate routes rather than a call-site runtime observation. The existing release-derived permission-failure probe uses a test-only R8 keep seam and development signing; it is not production signing/R8 evidence. The trace does not establish hardware permission enforcement, adapter state timing on an OEM, actual delivery to any destination, writer rotation/fallback for the DEBUG message, or overall T122 completion. Independent semantic review remains pending.
