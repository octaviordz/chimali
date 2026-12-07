# Local profile lifecycle device follow-up — a06cf640

This supplement runs `LocalProfileLifecycleTest` against exact candidate a06 source on two Android devices. The seven cases passed on physical Xiaomi Mi A2/API 29 and API 35 AOSP ATD (14/14 total). The suite checks synthetic encrypted recovery initialization/reconstruction, Android Keystore-backed wrapping, encrypted FIDO database creation/reopen, synthetic credential signing, provider/session fences, and fixture cleanup.

The reports are separate from the canonical coverage capture. The test uses an `androidDeviceTest` instrumentation build, not a production app release. No app-level R8/signing, live FIDO ceremony, real credential, heap/native/provider erasure, database WAL/page erasure, or physical-media erasure is established. The reports contain only JUnit test names/counters; device Logcat and the APK are not retained. The manifest records the APK digest and validates the local build output when present.

The test packages were absent from both devices after execution. The source, candidate/build identities, reports, APK hash, and cleanup checks are bound in `local-profile-evidence-manifest.json`. Run `python verify-local-profile-evidence.py` from this directory.
