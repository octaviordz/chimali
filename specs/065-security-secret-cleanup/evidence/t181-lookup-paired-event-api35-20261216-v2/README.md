# T181 lookup-trace and paired-event API 35 supplement

## Purpose

This packet supersedes the earlier lookup-only handoff `t181-lookup-trace-sink-api35-20261216.zip` for the two rows named below. It adds an exact rebuilt APK run for the paired-event path and direct assertions over the original cleanup owners. It does not change the sealed earlier packet.

Request separate T181 and T207 decisions for each row:

- `U-FIDO-LOOKUP-TRACE-SINK-001` — emitted diagnostic field allowlist and coroutine pairing.
- `U-FIDO-BT-TRANSPORT-PAIRED-EVENT-001` — successful event publication and cleanup of request and candidate owners before event publication.

No T188 disposition is requested or implied.

## Candidate and build

- Candidate commit/tree: `b557e3fb77d94e067648b0b6f5aa756ca71a7229` / `78e59f6867df76c68f38dca2b4c0459b5277ba8e`.
- The checkout had unrelated dirty documentation, evidence and tooling work. The 15 reviewed production/build inputs are checked byte-for-byte against the candidate Git objects.
- The device APK also compiled three untracked FIDO test sources. All three are copied under `inputs/` and SHA-256 bound in `source-bindings.csv`; they are not represented as committed candidate tests. `prepare_sources.py` regenerates this complete 18-input ledger.
- Build: Gradle 9.6.0, command `:feature:fido2:assembleAndroidDeviceTest --rerun-tasks --no-configuration-cache -Pf062OverheadExplore07TestApplicationId=com.chimali.fido2.traceprivacy.test`.
- The forced build completed successfully with 122 tasks executed. The only build warnings relevant to this packet are the repository's existing debug/minified build warning, manifest/namespace notices, native library strip notices, and Kotlin/Compose deprecation warnings; these are retained in the build transcript.
- Local and installed test APK SHA-256: `e5e5c02b3ede0add445e9c8d4f51d14f8499f7dddd8e39baa3ac5659d248144a`. The APK is not included in this packet; its build metadata and installed path/hash receipt are.

## Device evidence

- Device `emulator-5554`: Android 15 / API 35, x86_64 Android Test ATD, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`; Perfetto v46.0.
- The synthetic instrumentation package used the isolated ID `com.chimali.fido2.traceprivacy.test`. The exact installed APK digest matched the local APK before execution. The test package and device-side Perfetto file were removed after capture; postflight confirms normal non-root shell access and no installed package path.
- `BluetoothHidTransportPairedEventDeviceTest#successfulAssertionPublishesInteractionSuccessfulForConnectedHost` passed 1/1. It uses a synthetic Bluetooth MAC and reflection to force wrapper state to `Connected`; there is no physical BLE/HID peer or real host connection. After the real handler returns and the event is observed, the test checks that the retained request RP text, decoded client-data hash, and retained candidate-summary RP owner contain only zero characters/bytes. The assertions occur before test teardown. This supports only those exact owners and success path.
- `LookupTraceSinkPrivacyDeviceTest#lookupSectionEmitsSinkEventsWithCorrelationFieldsOnly` passed 1/1 with Perfetto active. Filtered tagged logcat records 1 `lookup_mapping`, 4 paired `coroutine_resume`/`coroutine_suspend` segment pairs, and 1 successful terminal event. Every event has only its allowlisted correlation fields and synthetic identifiers.
- The first lookup attempt was assumption-skipped because its 20-second Perfetto session expired before `Trace.isEnabled()` was true; that attempt is retained and excluded. The successful second attempt used a 120-second maximum trace window and passed with raw instrumentation status `0`.
- Raw Perfetto trace: `lookup-trace.pftrace` (4,061 bytes). The implementation agent has not decoded the trace protobuf. Please inspect it if your decision relies on async trace-slice confirmation; logcat pairing alone is not a decoded Perfetto analysis.

## Scope limits

These are synthetic test-path observations on one API 35 emulator. The paired host device is synthetic; no physical peer or BLE pairing took place. The test source was untracked at the bound candidate, and the full APK was assembled from a dirty checkout (with all three untracked FIDO test inputs disclosed). The results do not establish API 29/OEM behavior, real ceremony correctness, broad diagnostic-sink safety, heap absence, native/provider/OS erasure, production R8/signing, release readiness, hosted integration, publication, promotion, or task closure. The test does not assert cleanup after a failing paired-event publication or process death.

## Verification

Run from this directory:

```powershell
python prepare_sources.py
python verify_packet.py --repository D:\octav\source\repos\.worktrees\chimali\sec065-t176-c90dcff6
python -m unittest -v test_verify_packet.py
```

`verify_packet.py` verifies the archive manifest, exact candidate tree, all 19 source input bindings, full successful APK rebuild, matching local/installed APK digests, both instrumented runs, cleanup assertions, event-field schema, event counts, cookie pairing and trace presence. The five negative tests reject unexpected/duplicate fields, missing events and an unpaired segment.

## Requested reviewer response

Return four row-level outcomes: one T181 and one T207 disposition for each usage ID. Include reviewer identity/role/date and an independence statement, exact candidate/tree, rationale, accepted limitations, evidence references, response hash manifest, and any concern that should remain unresolved. Keep the two task registers and two usage rows distinct.
