# Candidate-bound app process-restart evidence

This supplement is bound to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6` and canonical capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. It adds device evidence for `U-APP-PROCESS-RESTART-TEST-001`; the canonical capture's `matching_suite_count` remains unchanged because this was a separate supplemental run.

On the physical Xiaomi Mi A2/API 29 and AOSP ATD/API 35 emulator, `ProductionAppProcessRestartTest` registered a synthetic P-256 credential, the runner force-stopped `com.chimali.shrunk`, then the second phase verified a fresh process could recover the credential and produce a valid assertion signature. Both phases passed on both devices. The runner uninstalled the isolated target and instrumentation packages afterward; post-run package queries found neither installed.

The test used `shrunkDebug`. It is debuggable, so despite minification being configured, Android disables R8 optimization and obfuscation. This is not production signing/R8 evidence. The credential and challenge were synthetic, and the APKs were isolated test packages. The runner generates a shared per-run ID and passes it to both phases, but does not print that ID; this limitation is recorded in the manifest.

Run `py -3 verify-evidence.py` here to check candidate/tree/capture identity, source inventory binding, transcript hashes and outcomes, runner copy hash, APK digest format, post-run cleanup, and exact row linkage.
