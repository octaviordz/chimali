# T181 prompt identity and replacement lifecycle — ASUS/API 35

## Requested decisions

Please make four distinct candidate-bound decisions:

- T181 `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001` — technical behavior.
- T207 evidence/crosswalk for `USAGE-U-FIDO-BIOMETRIC-PROMPT-IDENTITY-BOUNDARY-001`.
- T181 `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001` — technical behavior.
- T207 evidence/crosswalk for `USAGE-U-FIDO-REGISTRATION-PROMPT-SCREEN-UI-OWNER-001`.

Decide separately whether the physical-device Compose execution supports these narrow owner/lifecycle claims and whether the evidence binds the sources, tests, APK and run adequately. Do not transfer a decision across rows or candidates.

## Candidate and checkout

- HEAD commit `67d2e5a5715bb80428eff323efe4e35eacfb5057`; tree `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`.
- Relevant tracked production and test files are copied under `inputs/` and mapped in `source-bindings.csv`.
- This was a dirty checkout. The tracked comment-only change to `Fido2DatabaseCleanup.kt` is in `workspace-source-delta.patch`. Three other untracked FIDO device test sources were build inputs and are included and hashed. Do not call this a clean checkout build.
- Local test APK SHA-256 is in `apk-hash.txt`; installed APK bytes were not independently read back or hashed.

## Run

- Device: physical ASUS AI2302, serial `[device serial redacted]`, Android API 35, arm64-v8a. Fingerprint: `device-info.txt`.
- Gradle task and filter are recorded in `gradle-run.txt`. `ANDROID_SERIAL` restricted the run to this ASUS.
- JUnit XML timestamp `2026-12-18T08:29:27`: two tests, two passed, zero failures/errors/skips. The report binds both suites to the ASUS serial.
- `BiometricPromptComponentIdentityBoundaryDeviceTest` uses a recording fake launcher. It observes the current synthetic title/subtitle/description/fallback text, a changed identity cancelling the old session and launching a replacement, and disposal cancelling the replacement.
- `RegistrationPromptSystemCallbackDeviceTest` uses a fake launcher/session. It verifies cancellation of the old synthetic prompt, ownership of its replacement, delivery of a delayed old success with the old prompt ID, and later disposal cleanup.
- These are Compose/runtime tests on a physical device. They do **not** invoke the real Android BiometricPrompt or a real registration service/system ceremony.

## Limits and integrity

Synthetic identities and fake launchers only; one physical ASUS/API 35; no real biometric operation, system registration ceremony, other OEM/API behavior, production R8/signing, heap/platform-copy evidence, release readiness or task closure. `SHA256SUMS.txt` covers all packet files except itself. Run `verify_packet.py` and verify ZIP CRC before review.


