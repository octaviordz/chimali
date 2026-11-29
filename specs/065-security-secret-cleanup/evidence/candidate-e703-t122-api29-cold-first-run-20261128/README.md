# Candidate-e703 API 29 first-after-install deletion probe

## Candidate and setup

- Candidate commit/tree: `e70363d947cf8245d59dd750fe6294daf93f0a21` / `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Physical Xiaomi Mi A2 / Android 10 / API 29; see `device-facts.txt`.
- Production `CredentialManagementViewModel.kt` SHA-256: `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`.
- Diagnostic target package: `com.chimali.diagnosticrelease.t122probe`; test package: `com.chimali.diagnosticrelease.t122probe.test`. The APKs were development-signed and used temporary broad R8 keeps for the synthetic test seam; exact APK/config/source hashes are in `apk-source-hashes.json`.

## Procedure and outcome

For each of attempts 01–05, both isolated APKs were installed anew, then the deletion probe was invoked immediately as the first instrumentation call after install. Each probe used a unique synthetic marker and a synthetic repository; it exercised single-delete, delete-all, and pending-removal failure cases while checking fixed UI state, repository calls, private diagnostics and marker absence. **All five first-after-install invocations passed.** Each isolated package was removed and verified absent between attempts.

Attempt 06 did not reach instrumentation: installing the target APK stalled for more than five minutes. The connected device remained responsive to ADB shell queries and had 7.8 GB free on `/data`, but the install process showed near-zero CPU, PackageManager produced no install event, and `pm path` showed no package. The stuck install client was stopped. This setup stall is recorded in `attempt-06-install-stalled.txt` and is not counted as a product or deletion-probe failure.

The five passes provide additional evidence that the earlier failure (which also occurred on the first direct invocation after installation) was not reproduced under this setup. They do not explain or negate the prior one-in-five 10-second ViewModel state assertion timeout (`error == null`). The successful runs remain synthetic, single-device, development-signed, and temporary-R8-seam evidence; they do not establish production signing/R8 behavior or real credential deletion.

No normal Chimali package or data was modified. After stopping the stalled install, both isolated package IDs were confirmed absent. The temporary worktree was removed after artifact hashes were captured.