# T168 candidate-bound app process restart supplement

Date: 2026-12-08

## Identity

- Candidate commit: `d44183459dc63d8c4cd18a3cccf344f592f0bcea`
- Candidate tree: `0b677241f27a84057192422cd27ea73495840807`
- Candidate capture: `d2175280-e3fd-4a37-af7d-72d67084169b`
- Test: `com.chimali.ProductionAppProcessRestartTest`
- Runner: `tools/run-hdk-app-process-restart-test.ps1`
- Test source SHA-256: `9c6e9fe72187e1d16d3388c00713e167200347b67ebbdf4dcbf6ccdcb420aa72`
- Runner SHA-256: `5bcb0cbe6f4537183404a2a0cf6dc0236074560edea7e5709c1869506c0f9a01`
- Device: Android 15 / API 35 emulator, fingerprint `Android/sdk_slim_x86_64/emu64x:15/AE3A.240806.019/12368160:userdebug/test-keys`

## Result

The dedicated runner assembled the candidate's `shrunkDebug` target and matching instrumentation APKs, installed them on the API 35 emulator, and ran both phases successfully (`OK (1 test)` for each):

1. `registerSyntheticCredentialInProductionAppProcess` created a synthetic P-256 credential and verified its attestation signature.
2. The runner force-stopped the target package, confirmed its process was gone, then `recoverAndSignInFreshProductionAppProcess` recovered the credential in a new process and verified a signed assertion.

The runner's `finally` block force-stopped and uninstalled both `com.chimali.shrunk.test` and `com.chimali.shrunk`. The run completed with `Production app-process recovery passed with a synthetic P-256 credential.` The captured console output is in `run-output.txt`.

APK SHA-256 values used for this run:

- `app/build/outputs/apk/shrunkDebug/app-shrunkDebug.apk`: `dcb36c194d3a2761e042fb1ae5e02e724c7866c0c38a47bcb2a79018297006da`
- `app/build/outputs/apk/androidTest/shrunkDebug/app-shrunkDebug-androidTest.apk`: `6fb56ece76b85e39302031ea281b7b90805d9a63ef63531a57b473bf8cfb5500`

## Scope and limits

This is supplemental, exact-candidate `shrunkDebug` instrumentation evidence for synthetic credential persistence and sign-in across an ordinary Android force-stop and fresh process. It is not part of canonical capture `d2175280` and does not establish production signing, production R8 behavior, real-credential safety, release readiness, cross-OEM behavior, or storage/native/WAL erasure. It does not test force-stop clipboard cleanup. The reviewer must independently reassess this supplement before changing `U-APP-PROCESS-RESTART-TEST-001`; T168 remains Pending and open.

## Integrity

`SHA256SUMS.txt` covers this README and the captured runner output. The APK digests above bind the executed APKs but the APKs are not copied into this evidence directory.
