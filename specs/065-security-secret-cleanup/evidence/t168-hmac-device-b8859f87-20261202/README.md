# T168 Android HMAC-secret processor evidence

Date: 2026-12-02
Candidate commit/tree: b8859f87c101eb07edc8a6412166fadab1ec0e35 / 21a4afea277fba8833bb51625c66d135eed7beea
Candidate processor SHA-256: c7f2a3eeaa03d57a0d895c20bf0a098a07ad9d5be4eb9e490e5bea81ed966982.

## Results

- A temporary implementation-authored instrumentation overlay ran three synthetic tests on the exact candidate source in the heapAudit variant: Android JCA HMAC execution, processor-owned seed-copy clearing while preserving the borrowed salt, discarded result clearing on session-owner cancellation, and unsupported input omission. All three tests passed on physical Mi A2/API 29 and API 35 ATD (3/3 each; zero failures/errors/skips).
- The overlay used fixed synthetic seeds, a synthetic credential identifier, and a fake MasterSeedProvider. It did not access a real wallet, credential, host, or provider key store.
- The same overlay does not run against the R8-minified shrunkDebug target: all three cases fail with NoSuchMethodError because candidate R8 output removes HmacSecretProcessor.process as unused. The R8 usage excerpt is retained. This is not a failure of the candidate’s active assertion flow; it means this test-only overlay cannot invoke a method removed from the minified package.
- Candidate source confirms hmac-secret is not advertised in GetInfo and AssertionExtensionOutputProvider.encode returns null. The GetAssertion path calls this fail-closed provider and does not call HmacSecretProcessor.

## Limits

The heapAudit test APK is a test overlay, not a test contained in candidate b8859f87. It is an unminified, debug-signed, isolated variant and does not exercise the live CTAP2 hmac-secret exchange or a real session provider. It does not prove JCA Mac / SecretKeySpec internal copies are erased, full heap/provider/native erasure, production R8/signing, or live host signing behavior. Treat this as narrow Android runtime evidence only. U-FIDO-HMAC-PROCESSOR-OWNER-001 remains unresolved until independent review and broader ownership limits are addressed; T168 remains open.

## Contents

- HmacSecretProcessorDeviceTest.kt: temporary overlay source; its SHA-256 is in apk-hashes.txt.
- heapAudit-*.xml: candidate-bound device execution reports for the synthetic test overlay.
- shrunkDebug-*.xml: failed diagnostic reports from the minified variant.
- heapAudit-build.txt, shrunkDebug-diagnostic-build.txt: full build transcripts.
- shrunkDebug-r8-usage-excerpt.txt: exact R8 removal evidence.
- AssertionExtensionOutputProvider.kt, GetAssertionUseCase.kt, Ctap2ResponseBuilder.kt, protocol-fail-closed-excerpts.txt, protocol-source-hashes.txt: candidate protocol path/source evidence.
- apk-hashes.txt: test/target APK hashes and source hashes; APK binaries are not retained.
- SHA256SUMS.txt: integrity manifest for all evidence files except itself.
