# Mnemonic IME boundary follow-up — candidate `a06cf640`

This separate supplement records focused execution of `DevelopmentToolsScreenTest.manualRecoveryDisablesImeLearningAutofillAndExtractedText` against source identical to candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` / tree `aeed8e59a53375f9da513773564584bb4ac2cd26`.

| Device | API | Result | Assertions |
| --- | ---: | --- | --- |
| Physical Xiaomi Mi A2 | 29 | 1/1 passed | No personalized learning, extracted-text UI or fullscreen IME; no autocorrect/autocomplete; no surrounding text exposed; autofill excluded for descendants. |
| Android ATD emulator | 35 | 1/1 passed | Same assertions. |

The focused test submits only the synthetic word `synthetic`. The reports contain only suite/test identity and result metadata. The test APK SHA-256 is recorded in `evidence-manifest.json`; the APK is not included. Post-run package checks found no `com.chimali.fido2.test` package on either device. The user's installed `com.chimali` app was preserved; the Mi A2's pre-existing `com.chimali.diagnosticrelease.t122probe` package was also left untouched.

The exact candidate source hashes are bound in the manifest. The task was built from checkout `2bd4fb95bf8624d26ec77c209c356ba7a66b34c1` / tree `695553e41b9395ab5d94bebfb57600729fab855b`; the product and test sources listed in the manifest are unchanged from the a06 candidate. This is a focused Android device-test build, not production signing/R8 evidence. It verifies Android `EditorInfo`/view configuration observed by this test; it does not prove that every OEM keyboard honors those hints or that no keyboard/provider retains data outside the tested API boundary.

Run `python verify-mnemonic-ime-evidence.py` from this directory. The verifier checks candidate/source bindings, both result XMLs, the recorded local APK digest when that build output is present, and the supplement checksums.
