# Local profile lifecycle device evidence — candidate 237200a

Candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6`; canonical capture `8910af3d-9b5a-425b-8361-8f276f6748b6`.

The exact-candidate `LocalProfileLifecycleTest` passed 7/7 on the physical Xiaomi Mi A2/API 29 and 7/7 on the AOSP ATD/API 35 emulator, with zero failures, errors, or skips. Both reports are retained here and bound to the candidate capture manifest and six candidate source-file hashes in `evidence-manifest.json`.

The synthetic tests exercise encrypted recovery-store creation/reopen, Android Keystore wrapping, encrypted SQLite3MC database creation/reopen, wallet session ownership/fencing, memory-trim behavior, credential signing, and projection rollback. Each run uses unique synthetic IDs, test-only recovery files/database names, and isolated Keystore aliases. Test cleanup removes isolated files and keys; the FIDO2 target/test packages were absent after each run. Existing `com.chimali` packages were preserved.

This is narrow supporting evidence for `U-FIDO-LOCAL-PROFILE-DB-TEST-001`. It is not production release/R8 evidence, hosted integration, iOS/OEM coverage, or proof of WAL/native/provider/physical-media erasure. Independent review is required.
