# Clipboard DI Instrumentation Supplement

- Candidate: `fa7073bcfef3d70b720731574c7ea66fe7136f89` / tree `1d9117eb965771fea0ee58748531e1aa35fb3f4f`.
- Separate supplemental run: `d48dfbe0-52b3-4361-bb1e-ad9eb90b99ed`, API 35 Android Test ATD, Android 15, `shrunkDebug`.
- Exact test: `VaultPasskeyWiringTest.productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder`; **1 passed, 0 failures/errors/skips**.
- The test resolves `ClipboardManagerService` from the actual `ChimaliApplication` Koin graph and from isolated graphs using both core/feature module orders. It verifies the resolved binding is `AndroidClipboardManagerService`.
- The report and full Gradle transcript are included. APK size/SHA-256 fingerprints are recorded in `execution.json`; APK binaries are not duplicated in this packet. The installed target package `com.chimali` remained on the ATD after the run; the test package was absent. No app data was cleared.

This is separate from canonical capture `808f6e8c-bdcd-4805-afc1-49bc325d6a03`. It supports only DI binding resolution on one API 35 ATD. It does not exercise clipboard publication, `EXTRA_IS_SENSITIVE`, ownership checks, timed clearing, process termination, production R8/optimization/signing, or other platforms and runtimes.
