# T168 candidate `2456a225` process-restart supplement

This exact-candidate supplement runs `ProductionAppProcessRestartTest` in two phases on Android 15 / API 35 AOSP ATD `emulator-5554`. The test registers a synthetic P-256 credential in the isolated `com.chimali.shrunk` app, force-stops that app, then recovers the credential in a fresh process and signs an assertion. Both instrumentation phases passed one test with no failures or errors. The retained transcript, package-absence check, source/APK digests, and exact candidate binding are in this folder. APKs are not committed.

The candidate commit is `2456a2254ef597ccd63e5e34af9626a04c869720` / tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`. Product/test/runner/build source bindings match that commit; the execution checkout differs only in `specs/` evidence.

**Limits:** this is the debuggable `shrunkDebug` variant; AGP disables R8 optimization and obfuscation for it. The result does not prove production signing/R8, live authenticator interoperability, heap/provider/storage erasure, OEM behavior, or integration promotion.

Run `python verify-evidence.py` from this directory to validate hashes, exact source bindings, the two phase results, device/package cleanup observations, and locally retained APK digests.
