# T181/T188 HdkManager API ownership review packet

Date: 2026-12-16

## Requested review

Review `USAGE-U-SEC-HDK-MANAGER-API-001` against the exact candidate and the included host report. The earlier T181 triage listed insufficient API-level evidence for borrowed-input behavior, owned result buffers, and error behavior.

This candidate adds one interface-typed contract test. It calls `HdkManager` through its public interface, verifies borrowed input arrays are unchanged, checks returned child factor/scalar arrays are independent from the inputs and from each other, erases the returned sensitive arrays, and confirms invalid zero-factor input fails without mutating borrowed arrays.

The included evidence covers the Android host test path and the `HdkP256` Android implementation. It does not prove a full passkey ceremony, all implementations/platforms, provider behavior, release/R8, native zeroization, or every production caller's cleanup. Do not infer T181/T188 closure.

## Candidate and test run

- Candidate commit: `6403a138063a5a04fbca7669ffdf636f7934b7f0`
- Candidate tree: `fff22d9e3b332d70c9526197674e4318db9350a1`
- Branch: `codex/t189-consent-registration-fix`
- Command: `./gradlew.bat :core:security:testAndroidHostTest --tests com.chimali.core.security.impl.SecurityApiOwnershipContractTest`
- Result: 4 tests, 0 failures, 0 errors, 0 skipped.
- Environment: Gradle 9.6.0 wrapper, Windows x64, OpenJDK 25.0.5.1; no device workload.

## Packet contents

`candidate-source/` contains the exact interface, data type, implementation, curve helper, test, and report used for review. `source-bindings.csv` records repository paths and SHA-256 digests. `review-rows.csv` is the row-specific response template. `verify_packet.py` checks the manifest, report counts, included source hashes, and optionally the named Git candidate.
