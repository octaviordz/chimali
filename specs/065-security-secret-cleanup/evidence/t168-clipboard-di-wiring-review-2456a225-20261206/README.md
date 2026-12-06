# T168 clipboard DI binding evidence — candidate `2456a225`

This focused handoff binds `U-APP-CLIPBOARD-DI-001` to the exact candidate and capture. In `VaultPasskeyWiringTest.productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder`, the production `ChimaliApplication` Koin graph resolves `ClipboardManagerService` as `AndroidClipboardManagerService`. The same test then resolves that binding in isolated graphs with core/feature modules in both relative orders.

The exact API 35 AOSP ATD capture report has 5/5 cases for the suite; only the named graph-resolution test is attributed to this row. The reviewer must determine whether it supports a narrow DI-registration/module-order disposition.

This does not test clipboard publication, sensitive metadata, ownership checks, scheduled clearing, process death, Android clipboard history, UI, or physical devices. It does not prove production R8/signing; the tested `shrunkDebug` variant is debuggable.

Run `python verify-evidence.py` to validate candidate source bindings, report manifest and XML suite, the specific test case, and this handoff's checksums.
