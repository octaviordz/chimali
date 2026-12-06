# T168 candidate 01b1d8a — production-app process-restart follow-up

This supplement records a focused two-phase `ProductionAppProcessRestartTest` run against candidate `01b1d8a` on the API 35 AOSP Android Test Device emulator. It is separate from the sealed candidate coverage capture and does not change the reviewer response.

## Result

The repository runner `tools/run-hdk-app-process-restart-test.ps1` completed with exit code 0. Its retained output shows both phases passing (`OK (1 test)` each): a synthetic P-256 credential is registered in the isolated `com.chimali.shrunk` app process, that process is force-stopped, and a fresh process recovers the credential and signs an assertion. A separate read-only ADB check recorded both the target and instrumentation packages absent after cleanup in `post-run-package-check.txt`.

## Binding and limits

The manifest binds candidate commit/tree, source and runner hashes, the specs-only execution checkout, device identity, transcript digest, and locally built APK digests. APKs are not copied into evidence. The target is the `shrunkDebug` variant; because it is debuggable, AGP disables R8 optimization and obfuscation. This run does not establish production signing/R8, live HID, broad OEM behavior, heap retention, or provider/native/storage erasure. It is supplemental behavioral evidence for reviewer reassessment of `U-APP-PROCESS-RESTART-TEST-001`, not a replacement for the sealed capture or a disposition.

Run `python verify-evidence.py` from this directory to verify the recorded candidate/source identities, transcript checksum, and two phase results.
