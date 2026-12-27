# T176 — c90 process-interruption build provenance and rerun

This supplement establishes whether the ordinary `am kill` and `am force-stop` Mi A2 observations can be attributed to APKs built from candidate `c90dcff66996510ae0f74a2b2fbf94654fe0fc55` / tree `fac6ddcd75d9f2b6b84023a50e7e010af0a956e2`.

The earlier T170 observations are preserved in their sealed packet. They are not treated as candidate-bound because the retained APK timestamps predate the c90 commit and no matching build receipt was available. This supplement contains newly built APK digests, the Gradle transcript, the exact candidate source/build-input digests, and separate run receipts. APKs remain at their candidate-checkout `app/build/outputs/apk/` locations to avoid duplicating the 124 MB target APK in evidence.

## Scope and safety

- Device cohort: physical Xiaomi Mi A2, Android 10 / API 29 (`2ac6876`) only.
- Cases: ordinary background process termination (`am kill`) and force-stop (`am force-stop`), each observed after its scheduled 30-second deadline.
- Before each test, the independent metadata-only observer must report clipboard `absent`, its window focused, and device unlocked. If not, the runner stops without changing the clipboard.
- After each observation, cleanup uses the observer’s ownership token check and verifies absence of the synthetic marker. No clipboard text or raw ownership token is recorded.
- A retained synthetic marker is an observer result only. Since neither terminated target process can report a terminal cleanup receipt, the evidence does not claim app cleanup after process termination.

## Evidence files

- `build-provenance.json`: exact candidate identity, Gradle/JDK inputs, relevant committed blob hashes, harness hashes, and target/observer APK hashes and sizes.
- `build-gradle.log`: retained build output from `clean` followed by `:app:assembleClipboardAudit` and `:app:assembleClipboardAuditAndroidTest`.
- `process-evidence/run-ordinary-kill.json` and `process-evidence/run-force-stop.json`: build-bound run envelopes containing the raw controller receipts, device identity, empty-clipboard preflight, and installed APK hashes.
- `review-response-template.csv`: corrected blank response template; each CSV data row has exactly the header’s eight fields.
- `review-instructions.md`: focused independent review instructions.
- `verify.py`: wrapper for the fail-closed candidate/build/run verifier.
- `verifier-tests.txt`: positive and adversarial verifier test results.
- `packet-verification.txt`: successful run of the exact-candidate verifier.
- `SHA256SUMS.txt`: hashes for this supplement’s files.

## Captured result

The candidate build completed successfully with Gradle 9.6.0 / Android Studio JBR 25.0.4.1 from c90 commit/tree inputs. The receipt covers 745 tracked product/build files, and each source digest matches its c90 Git blob. The target APK SHA-256 is `1952fb9778f6aac0944a2132968596691d68dddac890a1c112ab9c4c1f20a9bd` (124,549,479 bytes); the observer APK SHA-256 is `69da4bb1c2c960fe97b0f3bac0f5a4ee00e3945b1867879fef2d66adfe9030b8` (4,219,074 bytes). Mi A2 installed-package SHA-256 checks matched both files before teardown.

| Run | Target/observer PIDs | Post-deadline observation | App cleanup receipt | Synthetic test cleanup |
|---|---:|---|---|---|
| Ordinary `am kill` | 8477 / 8427 | `marker-match`, `EXTRA_IS_SENSITIVE=true`, 7,251 ms after deadline | No terminal outcome observed | Ownership checked; clear submitted; observer verified absent |
| `am force-stop` | 8743 / 8696 | `marker-match`, `EXTRA_IS_SENSITIVE=true`, 1,774 ms after deadline | No terminal outcome observed; status remains Unverified | Ownership checked; clear submitted; observer verified absent |

Both preflights reported clipboard absent, observer focused, and device unlocked; neither preflight modified clipboard content. Both package installs were removed afterward and `pm path` confirmed both packages absent. The observed marker retention does not mean app cleanup occurred: these outcomes remain separate observer findings.

The fail-closed bundle verifier passed. Its eight tests passed, including rejection of missing build receipt, mismatched/stale APK digest, source drift, invalid empty-clipboard preflight, incorrect 30-second scheduling, pre-deadline observation, and an extra CSV field. The existing synthetic clipboard-controller regression script also passed all cases.

## Verification

Run `python -B verify.py --repository <candidate-checkout>` from this directory. The verifier checks the c90 commit/tree; candidate input Git blobs; recorded APK hashes against the APK files in the checkout; run-to-build bindings; exact Mi A2/API 29 identity; empty clipboard preflights; publication and process PIDs; deadline ordering; observer metadata; and ownership-checked teardown. It rejects missing build/run receipts, stale APKs, input drift, malformed CSV rows, and pre-deadline observations.

## Interpretation

The two interruption cases are separate and use distinct run IDs and process IDs. If the post-deadline observer sees `marker-match`, that confirms the synthetic marker remained current at observation time with `EXTRA_IS_SENSITIVE=true`; it does not identify clipboard history or establish how another Android process treats it. A later observer cleanup only removes the test marker after checking its ownership token.

This supplement does not close T168 or establish Android API 35, other OEM, OS clipboard history, production signing/R8, or app-controlled cleanup after process death. Preserve any observed limits and failed/partial runs.
