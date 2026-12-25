# Independent reviewer instructions — T260 provider-test isolation

## Verify identity and contents

1. Verify this directory's `SHA256SUMS.txt` before relying on any artifact.
2. Verify the included `prior-runtime-cdddfe92.zip` SHA-256 and its internal manifest. Preserve it unchanged.
3. Confirm candidate `47361726af5c5f3a8b5e62345230e51420bfe098`, tree `57ba68760cbef5b95a8e397f9f53db5f11d2ff02`, parent `cdddfe926577fe0027f9d8242f6049f04d7947cb`, and the included test-source blob `3e091f89c1146db1f7d517bf872f66067294280e`.
4. Review the source path and call chain: `ChimaliApplication.onCreate()` → `Fido2Initializer.init()` → asynchronous `WarmUpHelper.warmUpBouncyCastle()` → `BouncyCastleLoader.ensureRegistered()`.
5. Verify `compile-release-android-test.log` against the exact candidate and command in `README.md`. It records a successful offline compile of the release instrumentation source set, with 156 tasks executed. Treat this as compile-only evidence.

## Review questions

1. Does holding `Security::class.java` across the live provider snapshot, test replacement, production-loader call, assertions and restoration adequately serialize this test against the asynchronous Chimali warm-up, which uses the same monitor?
2. Are all relevant live-registry reads/writes in this test protected for the bounded assertion, including the two provider-list stability tests? Are any remaining test paths vulnerable to the same startup mutation?
3. Is the remaining limitation—unrelated code that mutates the global provider registry without using the shared monitor—adequately disclosed, or is additional isolation required?
4. Is the successful release test-source compile sufficient to establish that the revised test compiles, while preserving the separate runtime/R8/signing gates?
5. Does any part of the predecessor `cdddfe92` runtime evidence remain useful as historical context, while correctly excluding it as execution evidence for `47361726`?

## Required response

Return a candidate-bound response naming the reviewer and role, date, eligibility and conflicts; the disposition; rationale; accepted limitations; specific additional checks required; and SHA-256 hashes for the response artifacts. The four instrumentation cases have not run on `47361726`; specify whether an authorized, artifact-bound device run is required. Keep this source-isolation decision separate from DEX methodology, telemetry attribution, signing, T181/T207 and overall T260 closure. Do not infer release, production, hosted-integration, publication, promotion or task-closure acceptance.
