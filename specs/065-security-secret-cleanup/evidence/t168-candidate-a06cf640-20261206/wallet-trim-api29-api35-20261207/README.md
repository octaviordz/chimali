# Candidate-bound wallet memory-trim callback follow-up — a06cf640

Exact candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` ran `WalletSessionMemoryPressureCallbackTest#severeAndroidTrimCallbacksFenceTheProductionWalletGeneration` on physical Mi A2/API 29 and API 35 ATD. Both reports show 1 test, 0 failures, 0 errors, 0 skips. The test directly invokes `ChimaliApplication.onTrimMemory` for CRITICAL, BACKGROUND, and MODERATE, and verifies that the production `MasterSeedProvider` session generation advances for each level.

This is callback-wiring and generation-fence evidence only. It does not simulate OS-delivered memory pressure or prove seed/key erasure from managed/native/provider heaps or physical memory. `diagnosticDebug` is debuggable and does not establish production signing/R8. The APKs are not included; their local hashes and candidate source bindings are in `wallet-trim-evidence-manifest.json`. The isolated diagnostic target and test packages were verified absent after execution.

Run `python verify-wallet-trim-evidence.py` from this directory.
