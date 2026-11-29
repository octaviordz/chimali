# Bluetooth HID transport semantic log review — candidate 3b

## Scope and method

- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`, tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/transport/BluetoothHidTransportImpl.kt`, candidate SHA-256 `ca80fd7ed6499831a90c44a4c9f50209766db7746fe533bdcfe77784a445e488`.
- Reviewed all 28 active Logger code lines and every interpolated value. This is implementer-side source inspection, not independent acceptance or runtime evidence.

## Result

All messages are fixed operation/status labels except three bounded protocol fields: CTAPHID command byte, payload length, and CTAP2 command byte. These are selectors/size metadata; the log calls do not include payload bytes, RP/account identifiers, host address/name, user data or exception objects/messages. The dynamic selectors can reveal which protocol command was used, so this source review does not substitute for a policy decision about operational metadata.

Candidate-bound test-process probes on physical Mi A2/API 29 and API 35 AOSP now cover injected profile/permission failure, `initialize()` and `registerApp()` connect failures, `disconnect()` unregister failure, `connectDevice()` startup permission failure, host `IllegalStateException` and `IllegalArgumentException`, and the `CancellationException` case, plus synthetic Idle/Advertising/Error/Connected observer states and biometric-prewarm failure, a complete CTAPHID_CANCEL report through `processReport()`, and one malformed-size report parser failure through the same method. Checked configured private-file and process Logcat outputs contained fixed messages without injected marker text; Debug state messages were absent from the private writer but visible in Logcat. These probes use a mocked wrapper; they do not establish real Bluetooth behavior, ordinary app initialization or diagnosticRelease/R8 routing. The API 35 diagnosticRelease stale-unregister probe remains a confirmed missing-diagnostic branch: `SecurityException` escaped `connect()` and neither the wrapper permission label nor transport failure label appeared in the checked private file or target-PID Logcat.

The `connectDevice()` `CancellationException` probe also showed the candidate catches it as an `IllegalStateException`, returns `Result.failure`, and leaves the caller coroutine active. This is a control-flow behavior requiring semantic review; it does not show secret text in the diagnostics. Injected exceptions are retained as causes on returned failures, so the tests prove omission from the checked logs only, not safety of every downstream result consumer.

## Non-diagnostic event and storage path

On successful host interaction, `publishSuccessEvent()` passes the host MAC address, optional friendly name and device class to `Fido2Event.InteractionSuccessful`. `Fido2EventBus.publish()` emits this through an in-memory `MutableSharedFlow`; `PairedDeviceEventCoordinator` forwards those values to `SavePairedDeviceUseCase`, which writes the paired-device record. `PairedDevice.sq` defines the persisted MAC/name/class fields, and `Fido2Module` wires `fido2.db` through the SQLite3MultipleCiphers encrypted driver. The repository's SQL-failure diagnostics use fixed messages and do not interpolate those fields. This is an intentional product-data path, not a logger destination; T122 reviewers should assess it against its paired-device/data-storage requirements without treating it as diagnostic output.

The transport's `connect()` catch paths also call `BluetoothHidDeviceWrapper.reportError()` with fixed messages (`HID connection failed` or `Failed to start HID transport`). The wrapper publishes those messages as `HidConnectionState.Error`; the transport observer emits a separate fixed error label, and the home screen displays the state message. Static call-site tracing found no exception-derived value passed to this UI/state sink. This direct state/UI path is distinct from the `connectDevice()` returned `Result`, which retains its thrown exception as the cause.

## Remaining limits

Other `Logger` callsites, actual callback/receive behavior, ordinary app initialization, release routing, fallback and other direct diagnostic destinations remain incompletely exercised. Current-file rotation is verified only for one malformed-report diagnostic through test-process configured writers; startup cancellation is verified only with a synthetic suspended wrapper initializer. Broader current/rotated behavior across emitters and other cancellation branches remain open. This is implementer-side source analysis and bounded runtime evidence, not independent acceptance. The disposition remains Limited and T122 remains open.

## Cross reference

- `evidence/t122-bluetooth-hid-transport-permission-configured-api29-api35-candidate-3b349c-20261123.md`

## Actual caller cancellation and UI result handling

A follow-up probe cancelled the actual caller Job while `connectDevice()` was in the startup path awaiting a mocked `hidWrapper.initialize()`. The Job remained cancelled, but `connect()` caught the cancellation through its `IllegalStateException` handler, returned a fixed `TransportException` with message `Failed to start HID transport`, and `connectDevice()` emitted `Bluetooth HID host connection failed`. The marker in the cancellation message was absent from configured private output and process Logcat on Mi A2/API 29 and API 35 AOSP emulator. This differs from the earlier probe that threw a cancellation exception while leaving the caller Job active. Source tracing found `Fido2HomeViewModel.connectDevice()` launches the call and does not inspect the returned `Result`; the fixed wrapper error state is the other user-visible route. This remains implementer-side analysis and synthetic-wrapper evidence; no real profile cancellation or independent semantic acceptance is claimed. See `t122-bluetooth-hid-transport-actual-cancellation-candidate-3b349c-20261125.md`.

A further `processReport()` probe reached the command dispatcher's unknown CTAPHID branch using a synthetic registered channel and marker-bearing payload. The fixed `Unknown CTAPHID command 0x23` warning reached configured private output and Logcat on physical Mi A2/API 29 and API 35 AOSP emulator; the channel and payload markers were absent. This covers one additional dispatcher branch only and uses synthetic session state. See `t122-bluetooth-hid-transport-unknown-command-candidate-3b349c-20261125.md`.

A marker-bearing unsupported CTAP2 command (`0x7E`) was also sent through an actual encoded `CTAPHID_CBOR` report, parser, `processReport()`, dispatcher and request owner. The fixed `Unsupported CTAP2 command 0x7e` warning appeared in configured private output and Logcat on Mi A2/API 29 and API 35 AOSP emulator; the synthetic channel and payload markers were absent. This covers only that unsupported-command branch and synthetic session state. See `t122-bluetooth-hid-transport-unsupported-ctap2-command-candidate-3b349c-20261125.md`.

A synthetic CTAPHID_INIT broadcast request with an eight-byte marker nonce exercised actual parser, dispatcher, channel allocation and INIT handler behavior. The fixed channel-assignment diagnostic reached configured private output and Logcat on Mi A2/API 29 and API 35 AOSP emulator; broadcast CID and nonce markers were absent. The sender was not started, so response delivery is outside this evidence. See `t122-bluetooth-hid-transport-init-channel-assignment-candidate-3b349c-20261125.md`.

A zero-millisecond test budget drove an actual synthetic registered CTAPHID_CBOR/GET_INFO request through the candidate expired-deadline branch. The fixed timeout warning appeared in configured private output and Logcat on physical Mi A2/API 29 and API 35 AOSP emulator; channel and payload markers were absent. This is a deterministic expired-budget seam, not evidence of a naturally elapsed user ceremony, credential-handler execution or response handoff. See `t122-bluetooth-hid-transport-ceremony-timeout-candidate-3b349c-20261125.md`.
