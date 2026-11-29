# T122 Fido2HomeScreen launcher catch-path probe — candidate 3b

- Frozen candidate: 3b349c903db7fa495133d29e71d9ebc802980ef0 / tree a09d615a0386bf9ac4aef64b3356173d00e0774.
- Variant: non-debuggable, R8-minified/resource-shrunk diagnosticRelease, development signed, isolated .diagnosticrelease package.
- Test method: launcherSecurityExceptionUsesSanitizedCatchPath invokes the exact candidate launchDiscoverability function with a synthetic ActivityResultLauncher whose launch() throws a marker-bearing SecurityException.

## Result

The test passed **1/1** on the physical Mi A2 / Android 10 / API 29 and **1/1** on the AOSP Android 15 / API 35 emulator (the full selected test class passed 2/2 on each cohort, including the helper-only test). The existing catch path invoked its error callback; the fixed diagnostic reached the configured private file; the synthetic exception text was absent from private storage and Logcat; and the fixed diagnostic was absent from process-filtered Logcat.

## Limits

The probe does not launch Android's system discoverability activity or exercise an OS-generated launcher failure. It uses temporary R8 keep seams for the Fido2HomeScreen helper and AndroidX ActivityResultLauncher ABI to keep the synthetic test double compatible with the minified target. Therefore this is not evidence of unmodified production R8 mapping/signing, Bluetooth behavior, rotation/fallback, or additional OEM behavior.

The candidate checkout was restored to clean state after the run. Both diagnostic packages were absent from both devices; the normal app package was not targeted.

## Artifact hashes

- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/build-and-test-facts.txt` — SHA-256 `CDCB12D78BAB7BCC5CA10C35619D4319A7B5C5020A26DC7549751041584FB53E`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/device-facts.txt` — SHA-256 `22530D48F29A44A95E913A8107058522C9B3B987878D4F7AA778C5F6042E2FAE`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/probe-source.kt` — SHA-256 `BB9271348F0FF89C01488F9151D358B464C60716D7CC1A3CC97540DA5B1C7AA0`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/sanitized-logcat-excerpts.txt` — SHA-256 `8C9DC59F20FADFD660F782CFB5022674AC93656DC11CECCE7028B70C7276020C`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/temporary-r8-probe-seams.txt` — SHA-256 `66951DFF62C98D25F6B10154D859C9CF3E3C39A565DB0DB0FBE973508C49E7FB`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/TEST-AOSP-API35-emulator.xml` — SHA-256 `94191A2DE5A2BB26CC45852C1F0CA3DB53AED9E96D7641D3B75B7671465A7348`.
- `evidence/candidate-3b-t122-fido2-home-launcher-catch-release-api29-api35-20261125/TEST-Mi-A2-API29.xml` — SHA-256 `187833990F3001FD6BD69DB4DC8275185503DACB5BE34E0CB1C8998D65649E7A`.
