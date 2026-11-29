# BluetoothHidReportSender diagnostic source review — candidate 3b

- Date: 2026-11-24.
- Frozen candidate: commit `3b349c903db7fa495133d29e71d9ebc802980ef0`; tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Production source: `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/bluetooth/BluetoothHidReportSender.kt`.
- Source SHA-256: `c649136713b365ca23a536f1e365143edf662b9cf691548551e01d98c680bfae`.
- Candidate comparison: the worktree source matches the frozen candidate byte-for-byte. Inspected all five Kermit call sites and their sender/copy/exception boundaries.
- Review type: implementer static source trace; not independent acceptance or runtime evidence.

## Source findings

Two pre-dispatch warnings are fixed literals for a missing HID profile or host device. The dispatch debug message contains only the fixed 62-byte report size and the Boolean returned by `sendReport`; the permission and illegal-state catches use fixed messages and do not include exception details. No device address, report ID, report bytes, CTAP/APDU payload, exception class/message or peer identity is interpolated into these logger expressions. The report is copied into a fixed-size temporary array and cleared in `finally`; the caller-owned input is not cleared here.

The fixed size and delivery Boolean still reveal that a report dispatch was attempted and whether Android accepted it. A reviewer should decide whether this event/delivery correlation is acceptable under CLS-FIDO-005/006, especially when joined with transport timing logs. This source trace does not assess Android framework or Bluetooth stack diagnostics.

## Output evidence and limits

The indexed host and physical Mi A2/API 29 and ASUS/API 35 probes cover a synthetic `IllegalStateException` from the HID provider. They observe the fixed failure diagnostic in debug/test Kermit Logcat, absence of a synthetic exception marker, unchanged caller input and zeroed staged report. They do not exercise a real Bluetooth HID profile, successful dispatch, null profile/device, permission denial, release routing/private-file output, rotation/fallback, or platform/OEM/native retention. Those limits remain UnVerified; T122 remains open.
