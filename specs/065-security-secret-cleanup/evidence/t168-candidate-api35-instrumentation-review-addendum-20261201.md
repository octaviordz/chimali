# T168 Candidate API 35 Instrumentation Review Addendum — 2026-12-01

## Exact candidate capture

- Candidate commit: `0fef38a219f01d17fe438899b45caf523c5b033f`
- Candidate source/tested tree: `eef13cad10e47524ed318f00be5c1036ead71a09`
- Candidate coverage run: `54e341fc-4cf0-4ce6-846c-3cc69b20ddb1`
- Retained run manifest: `evidence/t162-retained-candidate-54e341fc-20261201/candidate-run/54e341fc-4cf0-4ce6-846c-3cc69b20ddb1/manifest.json` (SHA-256 `b2485b1c1b830e8c4323ee9ae87c47bab0de31e6a521958cdadf50139195d96a`)
- Device: Android ATD emulator, API 35, x86_64; not a physical device.

The trusted manifest records the exact candidate source/tree, a clean preflight and postflight, and executed Android device-test tasks for `:app`, `:core:common`, `:feature:fido2`, and `:feature:settings`. The relevant report files below are retained artifacts whose SHA-256 values match the run manifest.

## Row-specific observations

| Usage row | Candidate-bound API 35 observation | Limit |
| --- | --- | --- |
| `U-CLIP-OBSERVER-ISOLATION-TEST-001` | `ClipboardObserverIsolationTest.observerControlsRunOutsideTargetProcessAndExposeOnlyClassification` is present in the app instrumentation report, but **skipped**. The skip states that the serialized host controller did not provision `clipboard-observer.expected`. Report: `reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`; SHA-256 `1f1b3108ad6fbdc91bd97e734a585a04370d6e6217582ee98eec8159046806a1`. | Do not count the skipped JUnit test as passed. Separately, the host-controlled synthetic `scheduled-attempt` run in `t168-candidate-0fef38a-20261130/clipboard-api35-scheduled-exact-20261201/` passed on the API 35 emulator using the exact candidate `clipboardAudit` APKs: target reported a 30,000 ms schedule, clear submission was 33 ms after the deadline, and a metadata-only observer found the clipboard absent 251 ms after the deadline. This gives one candidate-bound API 35 scheduled-cleanup observation; it does not convert the skipped JUnit test into a pass or prove other clipboard lifecycle cases. |
| `U-SEC065-FIDO-017-PERSISTENCE-CEREMONY-TEST` | `CredentialPersistenceCeremonyTest` ran both `persistentCeremoniesRecoverForEverySupportedSignatureAlgorithm` and `p256RegistrationAndAssertionRecoverFromEncryptedEventAndProjectionStores`; both passed. They are in the feature FIDO Android-device report, which had 87 test cases with no failures, errors, or skips. Report: `reports/tests/feature/fido2/build/outputs/androidTest-results/connected/androidMain/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`; SHA-256 `ff500f3feb5558f0ed2f712a86963941064522b87ca5c317350cff5967742ca3`. Candidate test-source SHA-256: `f3dc398dde13aedb567228ca4c0dbde66467b593c590e75049d589f485ce49e6`. | Synthetic persistence and ceremony execution on this emulator do not establish live CTAP2/BLE/HID behavior, `hmac-secret`, physical/OEM behavior, production signing/R8, or provider/native/heap erasure. |

The app instrumentation task reported 20 cases with 5 skipped; the clipboard test above is one of those skips. The run used a debug-enabled `shrunkDebug` app. It must not be represented as production R8 or release-signing validation.

## Reviewer action

Please reassess the candidate-bound runtime evidence for the two named usage rows. Record the clipboard observer JUnit case as skipped, and assess the separate API 35 host-controlled run alongside the physical API 29 runs in the clipboard addendum. Distinguish the two passing FIDO ceremony cases from the broader unverified FIDO and memory-erasure claims. Do not change the original 347-row response in place; keep all other unresolved rows open unless separately supported by candidate-bound evidence.
