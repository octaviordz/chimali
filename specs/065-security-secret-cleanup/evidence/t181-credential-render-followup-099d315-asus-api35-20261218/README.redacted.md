# T252 credential identity render follow-up — candidate 099d315 / ASUS API 35

## Requested decisions

Please independently reassess the revised candidate and issue separate decisions for:

1. T181 technical row `USAGE-U-FIDO-CREDENTIAL-COMPONENTS-IDENTITY-RENDER-001` — whether the strengthened synthetic render and scroll assertions support the bounded identity-render claim, with explicit limitations.
2. T207 evidence/crosswalk for that same row and candidate — whether the committed test, source snapshots, device run, APK identity and measurement artifact are adequately bound.

Do not carry forward T. A.'s prior T207 decision automatically: it applies to `67d2e5a5`, not this successor. Preserve the earlier T252 response separately.

## Candidate and source

- Candidate commit: `099d315f36e85ce55b224a3b1ffa3fe527c065b9`.
- Candidate tree: `5c0af14c44650e96a485fffaed195b3f8bb08163`.
- Parent: `67d2e5a5715bb80428eff323efe4e35eacfb5057`.
- The test-only change is committed at the candidate. Six tracked source files (five production sources and the device test) match their Git blobs; two other untracked device-test sources were present as build inputs. `source-bindings.csv` includes file SHA-256 values and blob IDs.
- The checkout was dirty. `workspace-source-delta.patch` preserves the tracked comment-only `Fido2DatabaseCleanup.kt` change. Other documentation/evidence changes do not affect the test binary. This is not represented as a clean-checkout build.

## Assertions and result

`CredentialListRenderBoundaryDeviceTest` uses distinguishable synthetic user ID, username, display name, RP ID, and credential indices. It asserts the exact username and RP ID as a pair on the same merged `CredentialItem` semantics node, rejects a mismatched username/RP pair, and verifies the unrendered ID and display-name values do not satisfy the assertions. After scrolling, it requires credential 60's exact pair and verifies credential 0 is no longer visible, then scrolls back and checks credential 0 returns.

The focused test passed 1/1 on physical ASUS AI2302/API 35, zero failures/errors/skips. The generated same-run artifact records **312 Choreographer frames** during scripted scroll traversal, dataset size 120, and the initial/scrolled identity pairs. `device-logcat.txt` contains the same Kermit measurement line and the test start/finish. The captured command is in `gradle-run.txt`.

## APK, device and scope limits

- Device: ASUS AI2302, serial `[device serial redacted]`, API 35, arm64-v8a; identity files are included.
- Local test APK: `feature/fido2/build/outputs/apk/androidTest/fido2-androidTest.apk`, SHA-256 in `apk-provenance.txt`.
- While the package was installed during the test, `com.chimali.fido2.test` base.apk SHA-256 matched the local APK SHA-256. The 163 MB APK remains at the recorded build output path and is not duplicated in this ZIP.
- Synthetic mock repository/data only; one physical device. Compose semantics establish exposed text, not screenshot pixels or visual fidelity. This does not prove every row, other OEM/API versions, real credentials, logs, heap/native/provider/OS copies, production R8/signing, release readiness, or overall T181/T207/T188 closure.
- An earlier exploratory attempt timed out waiting for credential 0 because test timestamps made sort order nondeterministic. The fixture now uses a fixed time base with index-ordered timestamps; the final candidate-bound run passes. The failed experiment is not included as a passing result.

## Verification

`verify_packet.py` checks the packet manifest, source snapshot hashes, candidate identity, JUnit counts/device, exact frame artifact and matching log record, local/installed APK digest equality, and device API/serial. Also verify ZIP CRC before review. No APK is embedded to avoid duplicating a 163 MB generated file.
