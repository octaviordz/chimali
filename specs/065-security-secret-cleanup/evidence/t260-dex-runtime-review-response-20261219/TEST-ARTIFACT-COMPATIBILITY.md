# T260 test-source compatibility assessment

## Finding

The reviewed target candidate `6bc58586fa92ef65ca798495268f2421deab24a5` does not contain `app/src/androidTest/kotlin/com/chimali/ProductionProviderRegistrationTest.kt`. That class is present at descendant commit `d882912acb6f17c1087a077d70295b99257259bc` (tree `f11f6c41f553c0c8b466cca0477d0a065eac9ad8`). Its Git blob is `854501bc6cd513473623a7c116e4781c689eeedd`; the preserved standalone source SHA-256 is `e6fab4c06cd821e7629a52ecbe575320ca5f1c786d2b1a8e5f2ca5b6bf4fc77d`.

The reviewed target `BouncyCastleLoader.kt` has the same Git blob at both commits: `9e8c440977f1a694453e457d66a966248cebf908`. `app/build.gradle.kts` is also unchanged between `6bc58586` and `d882912`. The complete commit diff contains only the new instrumentation test plus two files in the `androidTestClipboardAuditMinified` and `clipboardAuditMinified` source sets. No ordinary release source path is changed by that diff.

The sealed `d882912` compile addendum records a successful `:app:compileReleaseAndroidTestKotlin` run. This is compile evidence for the d882 tree and its test source; it is **not** evidence that a test APK was built against or executed with the `6bc58586` target APK. The earlier Nokia runtime result uses a different candidate and is not transferable.

## Feasible route without changing the 6bc product source

The instrumentation test source can be treated as a separately identified test input, while the app-under-test remains an exact `6bc58586` release build. A future run must build the test APK against that exact target, record both source identities and artifact hashes, verify the installed target matches the 6bc release APK, and report which provider branch ran. Do not call the result a same-commit test-source run: it would be a test artifact overlay against a 6bc target.

Alternatively, the test may be committed to a successor candidate, which would require a new candidate binding and review. The project owner has not yet selected between these two test-source governance paths. Neither path resolves the missing production signing identity or authorized device.

## Current status

No test artifact was built for 6bc, no release APK was assembled, and no instrumentation test ran. Keep T260 and the separate T181/T207 decisions open. Owner confirmation is required on whether a separately hash-bound instrumentation artifact is acceptable and on the exact production-equivalent signer, variant, target/API, test signer policy, and provider-origin requirement.
