# Candidate-bound BouncyCastle diagnostic-release evidence

This supplement is bound to candidate `237200aa3f4e05c346e8cb3f4be27aaff600b07a` / tree `a8bf4d63ed7a64f507900ec82ffd04d56e6bc2a6` and canonical capture `8910af3d-9b5a-425b-8361-8f276f6748b6`. It is linked as supplemental evidence for `U-FIDO-BOUNCY-CASTLE-LOADER-DIAGNOSTIC-OWNER-001`.

The non-debuggable, minified `diagnosticRelease` target passed three instrumentation cases on both the physical Mi A2/API 29 and AOSP ATD/API 35 emulator. The tests load the bundled BouncyCastle provider from the target APK classloader, check EC/Ed25519/ML-DSA services, generate synthetic key pairs, round-trip public keys, verify signatures, and reject a changed message. The isolated `.diagnosticrelease` and `.diagnosticrelease.test` packages were removed afterward. The Mi A2's existing `.diagnosticrelease.t122probe` package remained installed and was not targeted.

Scope is narrow: the test does not call `BouncyCastleLoader.ensureRegistered`, so it does not verify provider registration or the loader's diagnostic path. `diagnosticRelease` uses `devRelease` signing and extra diagnostic-only R8 rules; this is not production R8/signing evidence. Test-generated private-key objects and message/signature buffers are not explicitly erased; no user secrets were used. The canonical coverage suite count remains unchanged.

Run `py -3 verify-evidence.py` here to verify candidate/source identity, build/test transcripts, R8 task, APK hashes, device identity, cleanup, and blank reviewer fields.
