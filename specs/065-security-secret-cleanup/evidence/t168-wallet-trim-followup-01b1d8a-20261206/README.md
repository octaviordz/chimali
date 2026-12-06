# T168 candidate 01b1d8a — severe memory-trim callback follow-up

This supplement records one focused `WalletSessionMemoryPressureCallbackTest` run against the exact `01b1d8a` source tree on API 35 AOSP ATD. It is separate from the sealed coverage capture and reviewer response.

## Result

`:app:connectedShrunkDebugAndroidTest` ran `severeAndroidTrimCallbacksFenceTheProductionWalletGeneration`: **1 test passed, 0 failures/errors/skips**. The test calls the production `ChimaliApplication.onTrimMemory` callback for `TRIM_MEMORY_RUNNING_CRITICAL`, `TRIM_MEMORY_BACKGROUND`, and `TRIM_MEMORY_MODERATE`, and asserts each call advances the `MasterSeedProvider` session generation.

## Cleanup and limits

The two Chimali packages were absent before execution. After the Gradle task, explicit `adb uninstall` calls returned `DELETE_FAILED_INTERNAL_ERROR`; a subsequent package-list query returned no Chimali packages. Both the command results and the observed post-run package listing are retained in `post-run-cleanup.txt`.

The target was `shrunkDebug`. Since that build is debuggable, AGP disables R8 optimization and obfuscation. This is narrow runtime evidence for the tested callback on one API 35 emulator; it does not establish production R8/signing, heap erasure, or behavior across OEM devices. Reviewer disposition remains pending.

Run `python verify-evidence.py` from this directory to verify the checksums, candidate source bindings, XML result, and cleanup record.
