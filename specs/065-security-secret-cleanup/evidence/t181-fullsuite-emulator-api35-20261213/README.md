# Supplemental evidence — full fido2 device suite at c90 (API 35 emulator)

**Status: supplemental only. No tracking-CSV disposition changed.** This directory preserves the unfiltered `connectedAndroidDeviceTest` result XML that was not itemized in the sealed R2/R3 packets. Row-level adequacy is for the independent reviewer to decide; a passing suite does not by itself prove a specific reviewed assertion.

## Contents

- `TEST-full-device-suite-c90-api35.xml` — full JUnit-style result: 35 suites, 99 tests, 88 pass / 4 fail / 7 skip (timestamp 2026-12-13T20:56:29Z)
- `device-fingerprint.txt` — emulator identity
- `PROVENANCE.md` — commit/tree, APK hash, command, failure/skip classification

## Suites that passed which were NOT itemized in R3

These ran green at c90 on the API 35 emulator (Compose UI tests execute on-device; they are not host Robolectric tests):

| Suite | Tests | Candidate tracking rows it may inform (unverified mapping) |
|---|---|---|
| `presentation.integration.RegistrationFlowIntegrationTest` | 4/4 | `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`, `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001` (partial) |
| `presentation.ui.RegistrationPromptScreenTest` | 8/8 | `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001` |
| `presentation.ui.AuthenticationPromptScreenTest` | 7/7 | `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001` (partial) |
| `presentation.ui.CredentialDisplayNameTest` | 2/2 | `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001` (partial) |
| `presentation.management.CredentialListScreenTest` | 3/3 | `USAGE-U-FIDO-SEARCH-CREDENTIALS-USECASE-OWNER-001` (partial) |
| `presentation.ui.AuthenticatorDashboardComponentsTest` | 9/9 | `USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001` (partial) |
| `Fido2SettingsMigrationTest` + `WalletRecoveryPreferenceMigrationTest` | 2/2 | `USAGE-U-FIDO-CONSENT-CONTEXT-MIGRATION-001`, `USAGE-U-FIDO-MIGRATION-2-001` (partial) |
| `presentation.ui.*` lifecycle/screen suites (EditPairedDevice, PairedDevicesSection, LifecycleClearedState, DevelopmentTools, TransportSettingsDuringCeremony) | 11/11 | `USAGE-U-SEC065-FIDO-024-EDIT-SCREEN`, `USAGE-U-FIDO-CONNECTED-HOST-SCREEN-001` (partial) |

Also green and already covered by R3's 55-test suite: crypto, repository, UV service, performance assessment, notification privacy, `BluetoothHidTransportDisconnectDeviceTest`, `FidoBleLifecycleDeviceTest`.

## Explicitly NOT established by this run

- Physical BLE/HID peer interoperability (2 corpus/reconnect tests skipped — physical peer absent; gate stays open)
- Perf measurement validity (5 perf tests skipped pre-tracing; later quiet-condition passes in `perf-emulator-api35/` are emulator observations only)
- Provider/OS/IME behavior, production (minified release) variants, heap/renderer-lifetime claims
- iOS rows

## Preserved failures

The 4 failures and 7 skips are retained verbatim in the XML. The 3 BLE failures are emulator Bluetooth-stack absences (documented in `ble-emulator-api35/PROVENANCE.md`); the perf `check()`-vs-`assumeTrue()` harness inconsistency is documented in `perf-emulator-api35/PROVENANCE.md`.
