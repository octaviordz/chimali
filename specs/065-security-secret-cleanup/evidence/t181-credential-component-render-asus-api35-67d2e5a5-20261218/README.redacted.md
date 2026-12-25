# T181 credential-component render supplement — physical ASUS/API 35

## Requested decisions

Please make separate candidate-bound decisions for:

1. **T181 technical row** `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001`: does the runtime test support the narrow claim that the production `CredentialItem` path renders synthetic relying-party/user-name identity text through the current boundary conversion on this device? State whether this is sufficient for the row and give limitations.
2. **T207 evidence/crosswalk** for the same row: does the packet adequately bind the row, relevant production sources, untracked test source, build output, ASUS identity and JUnit result? Identify any provenance gaps.

Do not transfer decisions to other rows or candidates.

## Candidate and checkout

- HEAD commit: `67d2e5a5715bb80428eff323efe4e35eacfb5057`
- HEAD tree: `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- The copied tracked UI/model sources match their Git blobs at HEAD (see `source-bindings.csv`).
- The device test source and two other FIDO device-test sources were untracked build inputs and are copied under `inputs/`; this was a dirty checkout, not a clean candidate build. `workspace-source-delta.patch` records the unrelated tracked comment edit to `Fido2DatabaseCleanup.kt`.
- The test APK's local SHA-256 is in `apk-hash.txt`; it was not included and its installed bytes were not independently hashed from the device.

## Run and result

- Physical ASUS AI2302, serial `[device serial redacted]`, Android 15/API 35, arm64-v8a. Fingerprint is in `device-fingerprint.txt`.
- Gradle task: `:feature:fido2:connectedAndroidTest`, filtered to `CredentialListRenderBoundaryDeviceTest`. The saved transcript shows only ASUS AI2302 was selected and reports `BUILD SUCCESSFUL`.
- JUnit XML timestamp `2026-12-18T08:24:23`: 1 test, 0 failures, 0 errors, 0 skips. The XML records the device serial.
- The test mounts production `CredentialListScreen`/`CredentialItem` with 120 synthetic `PasskeyCredential` values (`render-boundary.example`, `credential-user-NN`), waits for a matching visible username marker, performs six upward and six downward scroll gestures, and requires at least one Choreographer frame. It erases the synthetic credential owners and ID arrays during teardown.
- The filtered instrumentation log records the test start and finish. The test writes a frame-count artifact to app external files and checks it is non-empty, but that artifact was not retrieved into this packet; the JUnit pass is the retained evidence for the assertion.

## Scope and limitations

This run exercises a synthetic list render and scroll on one ASUS/API 35 device. It does not test real credential content, all list rows/fields, screenshot pixels, other OEM/API versions, logging sinks, process death, heap/native/provider/OS copies, production R8/signing, release readiness, or overall T181/T207/T188 closure. Test source is untracked; checkout is dirty; installed APK digest is unavailable. The test's semantic assertion proves at least one username marker was visible, not every item or field.

## Integrity

`SHA256SUMS.txt` covers every packet file except itself. The included verifier checks its entries, copied source hashes, JUnit counts, APK digest format, and test lifecycle log lines. Verify the ZIP CRC and packet manifest before review.
