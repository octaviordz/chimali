# API 35 clipboard minified run failure analysis

Date: 2026-12-19

## Binding

- Candidate: `6bc58586fa92ef65ca798495268f2421deab24a5` / tree `eee83212ac76b1727cfa003a169216c8b679cfe0`.
- Device: AOSP Android Test ATD, `emulator-5556`, API 35, `x86_64`.
- Exact installed target APK SHA-256: `f6e72d6ac402beba9ab66ea7c27de1fb57570a2da65492b3d144deb9fc4c09c4`.
- Exact installed instrumentation APK SHA-256: `ddb1da480006f06db504f31cb2b0621529bb7a823667ccb6b6039891f4dba702`.
- Source transcripts/logs: `retry-exact-apks-20261219/` and `retry-both-exact-apks-20261219/`.

## Observed results

An earlier retained transcript, `instrumentation-api35-transcript.txt` (SHA-256 recorded in its sidecar), failed before launching the target activity: its metadata-only preflight timed out waiting for the observer result for run `minified-2c3e2106-95b5-432b-9d3a-2ad5c01c2e3b-preflight`. It contains no corresponding run-specific APK provenance, clipboard-sharing state, or observer receipt, so do not attribute this attempt to the exact-candidate build or claim the clipboard was absent. The attempt did not reach the copy operation.

The two later retries first observed an empty clipboard through the metadata-only observer, and their installed APK hashes matched the local APKs.

1. Run `minified-bc49d629-77be-46fd-bd98-4e272145a877` failed the target publication assertion with `CopyUnavailable` and `failureClass=FileNotFoundException`. The final cleanup observer classified the clipboard `absent`. The specific source of the exception was not captured.
2. Run `minified-8048f188-f0dd-4abd-adce-9e495da46db6` failed the target publication assertion with `CopyUnavailable` and `failureClass=IllegalStateException`. The final cleanup observer classified the current clip as `replaced`, so it correctly refused to clear it using the preflight token. The sanitized receipt does not establish which metadata check failed or who replaced the clip.

The two provenance-bound retry runs each report one failed test. The earlier unbound transcript also reports one failed test. A shell process exit code of zero is not a passing JUnit result. No passing API 35 minified result is claimed.

## Interpretation and limits

The `replaced` observation is consistent with clipboard content changing after preflight, including possible emulator host-sharing synchronization, but the sharing state was not recorded and causation is unproven. The `IllegalStateException` alone does not identify whether the sensitive flag, ownership token, or an earlier operation caused failure. The first run's `FileNotFoundException` remains unexplained. The exact APK checks rule out the earlier stale-APK mismatch but do not identify the cause.

The emulator process and ADB listener on port 5038 were absent at the 2026-12-19 follow-up check, so current emulator clipboard state is unobservable. The second attempt's ownership-checked cleanup reported `replaced`; do not claim that it removed the item or that the current clipboard is empty. Do not clear an unowned clip while host clipboard-sharing state is unknown.

## Next safe device step

Before another run, set **Extended Controls → Settings → General → Enable clipboard sharing** to **Off** for this AVD only. Then boot `sec065_candidate3b_aosp35` and perform a metadata-only preflight. If the preflight is `absent`, rerun the exact-candidate instrumentation. If an item is present, preserve the observed metadata-only receipt and use ownership-checked cleanup when ownership is known. Restore clipboard sharing after the run and record its state before and after. Keep any failure separate from release, R8-signing, or overall T181 acceptance.
