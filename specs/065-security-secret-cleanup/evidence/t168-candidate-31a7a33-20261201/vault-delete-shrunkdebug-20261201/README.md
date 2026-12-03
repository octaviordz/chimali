# T168 committed-candidate vault deletion device check

Date: 2026-12-01  
Candidate commit: `31a7a33f53803692568ebe4bd13d4a4e9aa2d44e`  
Candidate tree: `b0318380cb0466f59bf8ece7be91c73a81570a03`

## Result

The full `VaultPasskeyWiringTest` instrumentation class passed on both connected cohorts (4 tests each; 0 failures, 0 errors, 0 skipped): physical Xiaomi Mi A2 / Android 10 / API 29 and Android ATD emulator / API 35. The class includes `productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection`, which creates a UUID-scoped synthetic vault item, verifies save-input buffers are cleared, verifies deletion from the encrypted projection, and clears the returned tombstone state. The other three class tests cover production DI bindings and persistence wiring. The machine-readable test reports are included beside this note.

Command: `gradlew.bat :app:connectedShrunkDebugAndroidTest '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest' --no-configuration-cache --console=plain`.

## Provenance

- Mi A2 serial: `2ac6876`; API 29.
- API 35 ATD serial: `emulator-5554`.
- Candidate app APK SHA-256: `cb88f8a5fe7d52490ed66a3fd500d58206742add504655f9b9c360a1ca228703`.
- Candidate instrumentation APK SHA-256: `94cd426c48980030a40db891ccb489de7a4ff0d59f090cc934ac1c3aa4c77fa1`.
- `VaultPasskeyWiringTest.kt` SHA-256: `5691219067050d6518fd71df844bdc7a899c656f905de6fc7df7d97585d7414b`.
- `LeakCanaryMnemonicOwnerTest.kt` SHA-256: `3db7b5911819293dc1b23ef3eaeeebda5d238f11900382fa3d28e06a0b32550da`.
- `VaultRepositoryImpl.kt` SHA-256: `8043fb50609ea22f41a03c9a61c1cd7cfa4dd0acc7050aa12b1b48b737e313f8`.
- `VaultRepositoryImplIntegrationTest.kt` SHA-256: `ced2010a234c6ec0903ff57e7309422092ee1d1918668b7ee3697a95afaab8a6`.
- Both app and instrumentation test packages were absent from the devices after Gradle completed.

## Limits

This is a synthetic test run on a `shrunkDebug` build. Although its name includes “shrunk”, Gradle reports this build is debuggable and disables code optimization and obfuscation; this is not production R8 or production-signing evidence. It does not establish SQLCipher/WAL/page-cache, heap, native/provider, media, or physical erasure. It does not change the independent reviewer’s prior candidate disposition and does not close T168.
