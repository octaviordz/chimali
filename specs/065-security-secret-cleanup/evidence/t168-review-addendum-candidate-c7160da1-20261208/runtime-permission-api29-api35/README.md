# c716 Android permission runtime supplement

## Candidate and procedure

This supplement binds a diagnosticDebug APK built from the c716 product sources to candidate `c7160da1d692542e2e938230d7eca1f520a34d5e` / tree `4953a9ce1ce976719b2509b12e7625a10957bf47`. The APK package is `com.chimali.diagnosticdebug` (SHA-256 recorded in `observation.json`). It was installed only after confirming that this isolated package was absent on both devices.

The observer inspected Android Package Manager records on a physical Xiaomi Mi A2 / API 29 and Android ATD / API 35 emulator, used `adb shell pm grant` for the platform-applicable location or Nearby Devices/notification permissions, then verified package removal. The user's normal `com.chimali` app was not replaced or uninstalled.

## Results

- **API 29:** Package Manager listed fine and coarse location declarations. Explicit grants for both returned success and the post-grant dump showed both as granted.
- **API 35:** Package Manager listed Bluetooth advertise/connect/scan and notification runtime permissions. They were denied after fresh install; explicit grants returned success and the post-grant dump showed all four as granted. The API 30-capped location permissions were not in the runtime permission-state records.
- **Cleanup:** Both isolated packages were uninstalled successfully, and `pm path` confirmed absence afterward.

## Limits

This verifies fresh-install Package Manager declarations and permission grant-state handling only. No UI prompt was exercised. The test does not exercise a user denial, Bluetooth scanning/advertising, transport behavior, OEM differences, production R8/signing, or release behavior. The APK binary is not retained; its SHA-256 is recorded as a contemporaneous identifier, not as a reproducible binary artifact. No credential or secret data was used. This evidence requests review of the manifest-permission rows and does not close them automatically.

Run `python -B verify-runtime-permissions.py` from this directory to validate the recorded candidate/device identities, grant transitions, package cleanup, and manifest correspondence.
