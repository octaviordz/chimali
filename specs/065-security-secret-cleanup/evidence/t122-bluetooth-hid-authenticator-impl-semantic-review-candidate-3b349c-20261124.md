# T122 BluetoothHidAuthenticatorImpl diagnostic source review

## Candidate and source identity

- Frozen candidate: `3b349c903db7fa495133d29e71d9ebc802980ef0` / tree `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source: `core/bluetooth/src/main/kotlin/com/chimali/core/bluetooth/impl/BluetoothHidAuthenticatorImpl.kt`.
- Candidate source SHA-256: `2d9724bd70da9c924177edbb46cf1cc9eb771ebb0f791af78b0bff85a220add9`.
- Census: four active Logger calls at candidate lines 92, 144, 169 and 198; all four are fixed literals with the fixed `BluetoothHID` tag.

## Source-to-destination assessment

The constructor permission-denial and `startAdvertising()` permission-denial calls are ERROR diagnostics. The successful registration and `sendConfirmation()` calls are DEBUG diagnostics. None interpolates permission names, exceptions, device addresses/names, host identifiers, report data, credentials or connection-state payloads.

`Fido2Initializer` installs the candidate Kermit writers. The configured debug/test probes show the two ERROR messages in process Logcat and private crash output. The two DEBUG messages appear in process Logcat and are absent from the private crash file, whose writer accepts INFO and higher. This severity split is consistent with the configured writer behavior, not evidence of dropped sensitive data. All four call sites have candidate-bound configured debug/test observations on physical Mi A2/API 29 and API 35 AOSP emulator:

- `t122-bluetooth-hid-authenticator-impl-configured-api29-api35-candidate-3b349c-20261123.md` — constructor `getProfileProxy()` permission failure; fixed message and synthetic exception marker assertions.
- `t122-bluetooth-hid-advertising-permission-configured-api29-api35-candidate-3b349c-20261124.md` — `registerApp()` permission failure; fixed message, marker omission and IDLE-state assertions.
- `t122-bluetooth-hid-authenticator-callbacks-configured-api29-api35-candidate-3b349c-20261124.md` — successful registration and confirmation callbacks; fixed DEBUG labels, marker omission and private-writer threshold assertions.

## Limits and review status

The callback probes use mocked Bluetooth profile/device objects; no Bluetooth radio, Android profile service, remote host or live callback timing was exercised. No non-debuggable/release routing, production signing/R8, rotation/fallback or additional OEM claim is made. The broader T122 independent semantic review remains pending; this implementer source review is not an independent acceptance. T122 remains open.
