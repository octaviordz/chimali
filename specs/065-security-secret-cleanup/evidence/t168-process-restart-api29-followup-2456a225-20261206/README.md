# T168 candidate `2456a225` process-restart supplement — Mi A2/API 29

This candidate-bound supplement ran `ProductionAppProcessRestartTest` in two phases on the physical Xiaomi Mi A2 (Android 10 / API 29, serial `2ac6876`). The test registers a synthetic P-256 credential in the isolated `com.chimali.shrunk` app, force-stops the app, then recovers the credential in a fresh process and signs an assertion. Both phases passed one test, with no failures or errors. The retained instrumentation transcript, post-run package check, source/APK digests, and exact candidate binding are in this folder. APKs are not committed.

Candidate: `2456a2254ef597ccd63e5e34af9626a04c869720` / tree `a546944d4dbb5a92c428271ab05e4ab98bbc108f`. Product/test/runner/build source hashes match the candidate; the execution checkout differs only in `specs/` evidence.

**Limits:** the app variant is debuggable `shrunkDebug`, so AGP disables R8 optimization and obfuscation. This does not prove production signing/R8, live authenticator interoperability, heap/provider/storage erasure, broad OEM behavior, or integration promotion.

Run `python verify-evidence.py` from this directory to validate hashes, candidate source bindings, the two instrumentation phases, package cleanup, and APK digests.
