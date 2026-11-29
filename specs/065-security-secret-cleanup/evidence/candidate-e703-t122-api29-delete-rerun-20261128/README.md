# Candidate-e703 synthetic deletion probe — API 29 Mi A2

## Candidate and device

- Production source candidate: `e70363d947cf8245d59dd750fe6294daf93f0a21` / tree `b747e9416aa3f8e4b15e1e7a47862649e86e01f6`.
- Isolated build checkout: temporary worktree at the exact e703 commit. The only source/configuration additions were a copied synthetic instrumentation probe, an isolated package suffix, and temporary R8 keep rules. These were not committed or added to the candidate.
- `CredentialManagementViewModel.kt` SHA-256: `819a8b68650ba10773ddc452fc654b9f693b7208091dd013f36561105a61aa4d`, matching the reviewed e703/6ca source identity.
- Device: physical Xiaomi Mi A2 / Android 10 / API 29, ADB serial `2ac6876`; device facts are in `device-facts.txt`.

## Procedure and result

Built `diagnosticRelease` and its instrumentation APK with the D:-hosted Gradle cache/JDK toolchain. The isolated target application ID was `com.chimali.diagnosticrelease.t122probe` and the test ID was `com.chimali.diagnosticrelease.t122probe.test`; both APKs used the development `devRelease` signing configuration.

The test injected a synthetic `CredentialRepository` that returns fixed synthetic errors, then drove the real candidate `CredentialManagementViewModel` through single-delete, delete-all, and pending-removal commit failures. It checked the expected fixed UI states, repository calls, private diagnostic output, and absence of the synthetic marker from private output and target-process Logcat. No real credentials were used.

After a passing smoke run, **11/11 repeated sequences passed**. The single-delete timeout did not recur. Each invocation used a different synthetic marker. The exact per-run instrumentation output is retained as `attempt-01.txt` through `attempt-11.txt`; `rerun-summary.txt` records the totals. The target APK, instrumentation APK, probe source, temporary build configuration, R8 keep file, and production-source SHA-256 values are pinned in `source-apk-hashes.json`.

Both isolated package IDs were uninstalled after the repeat and `pm path` confirmed both absent. The existing `com.chimali` and `com.chimali.diagnosticrelease` installations were left untouched. No device logs were cleared and no normal app data was accessed.

## Probe setup attempts excluded from deletion results

The initial attempts failed before exercising the ViewModel deletion sequence because R8 changed or removed APIs referenced across the separate target/test APK boundary (`CredentialId.fromEncoded`, an intent constructor, then `DomainError.UnknownError`). Those outputs and the temporary keep-rule progression are preserved under `harness-r8-mismatch/` and are **not counted** as deletion passes or timeout failures. A broad test-only keep seam for `com.chimali.fido2` and `com.chimali.core.common.result` allowed the smoke and repeated runs to execute.

## Limits and disposition

The earlier API 29 observation (one timeout in five attempts) remains unexplained; 11 further passes do not erase it. The diagnostic release is development-signed and uses temporary R8 keep rules, so this is not production R8/signing evidence. It covers only this synthetic ViewModel failure sequence on this Mi A2, not database/runtime credential deletion or other devices. This new supplement has not received an independent reviewer disposition. Keep T122 open pending the original intermittent failure explanation or an explicit accepted disposition and the remaining T122 gates.
