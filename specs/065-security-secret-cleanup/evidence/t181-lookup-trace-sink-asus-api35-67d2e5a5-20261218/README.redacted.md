# T181 lookup-trace sink privacy — ASUS API 35 supplemental review

## Requested independent decisions

Please issue two separate candidate-bound decisions for `U-FIDO-LOOKUP-TRACE-SINK-001`:

1. **T181 technical disposition:** Does the observed synthetic API 35 sink execution support the narrow assertion that this lookup-trace path emits only correlation/event fields and completes its mapping/segment/terminal lifecycle? State accepted limitations explicitly.
2. **T207 evidence/crosswalk disposition:** Does the packet adequately bind the reviewed source, test, device run, test APK digest, raw trace, and filtered logcat to the recorded candidate/worktree state? Identify any provenance gaps.

Do not transfer either decision to T188, another candidate, or overall task/release status.

## Identity and working-tree state

- Git HEAD: `67d2e5a5715bb80428eff323efe4e35eacfb5057`
- HEAD tree: `d7f6e6fb0963a7fd7ee65bb1c7c9727dfbd378c1`
- The relevant tracked production sources copied under `inputs/` match their Git blobs at HEAD (see `source-bindings.csv`).
- The checkout was **not clean**. A tracked comment-only edit to `Fido2DatabaseCleanup.kt` is included as `workspace-source-delta.patch`; unrelated documentation/evidence edits existed. The lookup-trace test and two other FIDO device tests were untracked build inputs and are copied and hashed under `inputs/`. The packet does not claim the test was committed at HEAD or that this was a clean checkout.
- The focused test APK was produced by the Gradle task from this workspace, SHA-256 recorded in `apk-hash.txt`; APK not bundled. The installed APK bytes were not independently queried by package path/hash. Treat APK-to-installed-binary identity as a limitation.

## Run

- Physical device: ASUS AI2302, serial `[device serial redacted]`, Android API 35, arm64-v8a. Device fingerprint is in `device-fingerprint.txt`.
- Instrumented test: `LookupTraceSinkPrivacyDeviceTest#lookupSectionEmitsSinkEventsWithCorrelationFieldsOnly`.
- Gradle command and captured output are in `gradle-run.txt`. `ANDROID_SERIAL` constrained the task to the ASUS; the Nokia was not included.
- Gradle reported `BUILD SUCCESSFUL`; the JUnit XML records 1 test, 0 failures, 0 errors, 0 skips. It records device serial and timestamp.
- Perfetto v46 was started before the successful run using the config recorded below, streamed on stdin to avoid device-side config-file permissions. The raw trace is `lookup-trace.pftrace`.
- Trace config: 30-second `linux.ftrace`, category `view`, `atrace_apps` set to `com.chimali.fido2.traceprivacy.test`; 8 MiB discard buffer. Exact config is `perfetto-config.txt`.
- One earlier ASUS-only attempt skipped because Perfetto had not yet become active; the successful run began with tracing already active. The successful run is the only passing result claimed here.

## Observed output

The filtered `ChimaliT062` output in `lookup-tag-logcat.txt` contains 10 records: one accepted `lookup_mapping`, four `coroutine_resume` and four `coroutine_suspend` records with `paired=true`, then one `lookup_terminal` with `outcome=returned`, `valid=true`, `complete=true`. The only session marker is synthetic `synthetic-sink-privacy-probe`; operation cookie is `840199`. No credential, RP ID, client-data, Bluetooth address, or user data is exercised by this synthetic test.

The implementation agent has not decoded the raw Perfetto protobuf. Please inspect it if your disposition relies on async-slice contents; logcat is the direct evidence for the sink-field claim.

## Limitations

One physical ASUS/API 35 run; synthetic context; instrumented `androidDeviceTest` build; untracked test source; dirty checkout with the disclosed unrelated comment edit; no clean-checkout rebuild; no independently verified installed APK digest; raw trace not decoded by the implementation agent. This does not prove exhaustive logging privacy, other device/OEM behavior, a real credential ceremony, heap/native/provider/OS data erasure, production R8/signing, hosted integration, release readiness, or task closure.

## Integrity

`SHA256SUMS.txt` lists every packet file except itself. Verify all entries before review. The ZIP SHA-256 is supplied alongside the packet. `review-response-template.csv` requests separate T181 and T207 outcomes.






The packet verifier checks all manifest entries, seven copied source hashes, passing JUnit counts, a non-empty Perfetto trace, the APK digest record, and expected sink event fields and totals.
