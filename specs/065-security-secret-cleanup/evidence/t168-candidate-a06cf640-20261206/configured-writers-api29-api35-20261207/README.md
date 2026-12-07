# Configured FIDO diagnostic writer follow-up — a06cf640

This supplement records exact-candidate instrumentation of the configured FIDO diagnostic writers on the physical Xiaomi Mi A2/API 29 and API 35 AOSP ATD. It covers `ConfiguredFidoDiagnosticPrivacyTest` in isolated `diagnosticDebug` and `diagnosticRelease` variants.

| Variant | Mi A2/API 29 | API 35 ATD | Assertions exercised |
| --- | --- | --- | --- |
| `diagnosticDebug` | 2/2 passed | 2/2 passed | Configured local file and Logcat contain redacted fixed fields; synthetic secret markers and throwable detail are absent. Rotation and filesystem-failure fallback output are fixed and omit markers, tags, paths, and exception detail. |
| `diagnosticRelease` | 2/2 passed | 2/2 passed | Release-derived local file retains only redacted fields; Logcat omits the diagnostic run ID and marker. Rotation and fallback checks also pass. |

The four retained JUnit XML files contain no raw Logcat. The tests inspect Logcat in-process and assert on synthetic markers; raw output was not retained. APKs are not included. The manifest records APK digests and verifies them against local build outputs when present. Both exact diagnostic package IDs were confirmed absent from package manager paths and exact package listings after instrumentation. The Mi A2 had a separate pre-existing `com.chimali.diagnosticrelease.t122probe` package; it was not touched.

The candidate is `a06cf6400fae57c991cbf2a4be97ded66fce269f` / tree `aeed8e59a53375f9da513773564584bb4ac2cd26`. Build commit `4bf2166255b43235a2ee6585d9882f8a468b23e1` / tree `38dbbe59a8be4b9f2f6b23e41dc7ad0ceda99adf` has no `app/`, `core/`, or `feature/` source delta from that candidate. The configured logging source and test are hash-bound in the manifest.

This supports independent reassessment of configured local FIDO writer redaction, Logcat privacy behavior, rotation, and fallback handling. `diagnosticRelease` is devRelease-signed and includes test-only R8 keep seams; it does not represent production signing or an unmodified production R8 build. Synthetic markers do not establish retention behavior for real credentials, other destinations, iOS, OEM breadth, or all T168 rows. No reviewer disposition is assigned here.

Run `python verify-configured-writers.py` from this directory. The parent packet manifest also covers these files.
