# T181 / T188 simulated assessment owner-disposal review

## Requested disposition

Please independently assess `USAGE-U-FIDO-SIMULATED-ASSESSMENT-CREDENTIAL-OWNER-001` for the exact candidate and evidence below. Decide whether the direct byte-array assertions support the narrow fixture-disposal claim and whether the remaining private-key-provider cleanup uncertainty is an acceptable limitation or requires another test/design change.

## Candidate and evidence identity

- Candidate commit: `d1c02b823467f96264eb1c9da26f28bee2ffc221`
- Candidate tree: `e5bfc4ff8750f6b8d7494a87f2811f22730b640e`
- Branch: `codex/t189-consent-registration-fix`
- Test command: `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.performance.SimulatedAssessmentFixtureDisposeOwnershipTest`
- Result: one test passed; zero failures, errors, or skips.
- Report timestamp: `2026-12-16T09:32:02.731Z`.
- Toolchain: Gradle 9.6.0; Microsoft OpenJDK 25.0.5.1.

The exact JUnit XML is `runs/TEST-com.chimali.fido2.performance.SimulatedAssessmentFixtureDisposeOwnershipTest.xml`. The test and fixture source copies are under `inputs/`, and `source-bindings.csv` records their SHA-256 digests.

## What the test directly observes

The host test runs synthetic registration through the simulated assessment fixture, confirms that the stored public-key encoding, relying-party credential ID, and generated public-key byte array contain nonzero values before disposal, invokes `dispose()`, then checks those arrays are zero-filled afterward. It uses reflection to inspect private fixture fields and reads the same backing arrays after disposal.

## Limits

- This is a JVM host test of a synthetic performance fixture, not a product-user ceremony or physical-device test.
- It verifies three byte-array buffers only. It does not observe copies held by external code or prove heap, provider, native, OS, storage, or media erasure.
- The fixture also calls `keyPair.private.destroy()` inside `runCatching`; this test does not assert whether the provider key was destroyed or whether that call succeeded. The reviewer should assess that gap explicitly.
- The evidence does not change the c90 coverage capture or establish any production/release, hosted-integration, or overall T181/T188 acceptance.

Verify `SHA256SUMS.txt` and run `verify_packet.py` before relying on the packet.
