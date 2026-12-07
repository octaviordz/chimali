# T168 Candidate Evidence — `a06cf640`

This packet binds candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` (tree `aeed8e59a53375f9da513773564584bb4ac2cd26`) to fresh coverage and the focused VaultViewModel deletion heap follow-up. T168 remains open; the packet does not approve integration or release.

## Candidate capture and canonical comparison

Capture `4fb9a9c4-3022-42bf-a643-c39ee818afc4` ran on API 35 ATD under the pinned harness `72d7c2a363a380a006cbf4a086602cdb9892bfe6` / tree `324b3a72d6701e425d8b827b458e393de64abfd4`. Collection completed and the test decision passed: 305 suites, 1,947 test cases, four expected skips, no test failures or errors; repository instruction coverage is 68.328% against the 50% floor. The run records the existing `run-as: unknown package: com.chimali.fido2.test` warning, so temporary test-filter removal was not confirmed. A separate read-only post-capture check later found the exact staged filter absent and the test package not installed; the private path and capture-time cleanup remain Unverified. See sibling evidence `../t168-filter-cleanup-postcheck-a06cf640-20261207/`.

`canonical-comparison/decision.json` was produced by the trusted harness verifier in explicit transformed-target comparison-only mode against accepted target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. The decision reports `Compatible`, regression `Passed`, comparison result `Passed`, no unmet reasons, `promotion_eligible=false`, and integration `Unverified`. The exact removal proof binds the original protected target, published AGP 9.5.1 tested tree, candidate tree, and target inventory for `:core:bluetooth`.

## VaultViewModel deletion follow-up

`heap-vaultviewmodel-delete-a06cf640-20261206/` adds a two-device exact-candidate supplement for `vaultViewModelDeleteClearsSyntheticListedItemOwners`. The test passed 1/1 on API 29 Mi A2 and API 35 ATD. Four HPROFs per device were analyzed. Synthetic values were rooted while active, the positive control remained rooted at all checkpoints, and all three target marker types had zero strongly rooted matches after deletion and at terminal. Unrooted matches remain, with unknown origin. Raw HPROFs and marker dictionaries are restricted outside Git at the path recorded in the supplement manifest.

## Local profile lifecycle device follow-up

`local-profile-device-api29-api35-20261207/` records `LocalProfileLifecycleTest` from exact a06 source on the Mi A2/API 29 and API 35 ATD: seven cases passed on each device. It supplements the canonical coverage capture and verifies selected synthetic encrypted-recovery, encrypted-database, credential-signing, and session-lifecycle behaviors. This is device-test instrumentation, not production app R8/signing or proof of native/provider, database-page/WAL, or physical-media erasure. Run `python local-profile-device-api29-api35-20261207/verify-local-profile-evidence.py`.

`fido-ble-security-api29-20261207/` records all four `FidoBleSecurityDeviceTest` cases passing on the physical Mi A2/API 29. The same class is present in the API 35 candidate capture manifest with four passing cases. The tests inspect the GATT MITM-encryption permissions, generic device-information characteristics, local GATT service registration, and rejection of an unpaired write. This is device-test evidence, not a paired remote authenticator or live FIDO BLE ceremony. Run `python fido-ble-security-api29-20261207/verify-fido-ble-security.py`.

The candidate source inventory and blank response template were reconciled in `inventory-rationale-correction.md`: 25 stale file-rationale/status references were updated against the candidate-bound file map and exact-source LocalProfile evidence. The root historical inventory and prior review response were left intact. Run `python verify-candidate-inventory-rationales.py` to check the refreshed template mapping and audit.

## Candidate-bound reviewer report mappings

An audit found that 76 populated report mappings still referenced reports or test-source hashes from older candidates. `refresh-current-report-mappings.py` now binds these rows to the exact a06 capture or a06 supplemental reports and recalculates each mapped test-source hash from candidate `a06cf640`. It updates only candidate-owned mapping columns and leaves all 348 reviewer-owned rows blank. The removed `HmacSecretProcessorZeroingTest` mapping now points to the candidate's `CredentialBoundHmacDeriverZeroingTest`; the path relation remains explicitly non-equivalent for CTAP `hmac-secret` behavior. The diagnostic vault/R8 row now points to the two exact-candidate `diagnosticRelease` device reports in `clipboard-di-api29-api35-20261207/`. `candidate-review-report-mapping-refresh.json` records the before/after values. Run `python refresh-current-report-mappings.py` to fail closed on stale mappings; `verify-candidate-packet.py` invokes this check.

## Clipboard force-stop follow-up

`clipboard-force-stop-api29-api35-20261206/` records exact-source `clipboardAudit` force-stop observations on the physical Mi A2/API 29 and API 35 ATD. Both runs waited past the 30-second deadline, verified timing, and observed the sensitive synthetic marker still present. The app emitted no terminal cleanup outcome, so automatic cleanup remains `Unverified`; the test observer then ownership-checked and cleared the synthetic marker. The audit packages were removed and absence was verified on both devices. Run `python clipboard-force-stop-api29-api35-20261206/verify-clipboard-force-stop.py` to verify source/build/collector bindings, records, cleanup receipt, hashes, and raw-output ACL. This is not proof of automatic cleanup after force-stop.

## Direct FIDO diagnostic Logcat follow-up

`diagnostic-logcat-api29-api35-20261207/` binds four direct `BaselineMeasurements` sink instrumentation results to this candidate: diagnosticDebug and diagnosticRelease each passed 1/1 on physical Mi A2/API 29 and API 35 ATD. The debug variant verified fixed diagnostic fields while synthetic packet markers were absent; the release-derived variant verified direct Logcat suppression. It uses devRelease signing and diagnostic-only R8 keep rules, so it does not establish production signing or production R8. Raw Logcat was excluded because it contains generated markers. Run `python diagnostic-logcat-api29-api35-20261207/verify-diagnostic-evidence.py` to verify source, build, report, APK and package-cleanup bindings. The results support independent reassessment of direct sink rows and the startup-warning rows; no reviewer disposition is pre-assigned.

## Configured FIDO diagnostic writer follow-up

`configured-writers-api29-api35-20261207/` records `ConfiguredFidoDiagnosticPrivacyTest` in `diagnosticDebug` and `diagnosticRelease`: both tests passed on Mi A2/API 29 and API 35 ATD in each variant (8/8 total). The tests exercise configured local-file and Logcat behavior, synthetic-value redaction, throwable omission, rotation, and filesystem-fallback output. Raw Logcat and APKs are not retained; APK digests are recorded and checked when local files are present. Isolated package removal was checked after the run, preserving the pre-existing `.t122probe` package. `diagnosticRelease` remains devRelease-signed with diagnostic-only R8 seams, not production release evidence. Run `python configured-writers-api29-api35-20261207/verify-configured-writers.py`; the results request reviewer reassessment and assign no row dispositions.

## Wallet session memory-trim callback follow-up

`wallet-trim-api29-api35-20261207/` records the exact-candidate `WalletSessionMemoryPressureCallbackTest` on Mi A2/API 29 and API 35 ATD (1/1 each). It directly invokes the production Application callback for three severe trim constants and observes the session generation advance. This verifies callback wiring/fencing only; it is not OS-delivered memory-pressure or heap-zeroization evidence. Run `python wallet-trim-api29-api35-20261207/verify-wallet-trim-evidence.py`.

## Clipboard dependency-injection follow-up

`clipboard-di-api29-api35-20261207/` records the named production Koin wiring case on API 29 and API 35 (1/1 each), resolving `ClipboardManagerService` to `AndroidClipboardManagerService` and checking relative module order. This is DI-only evidence; it does not establish clipboard lifecycle or erasure. The devRelease signing and diagnostic-only R8 keep seam remain limitations. Run `python clipboard-di-api29-api35-20261207/verify-clipboard-di-evidence.py`.

## Candidate delta and review

Compared with reviewed candidate `2456a225`, this candidate changes test code in `LeakCanaryMnemonicOwnerTest.kt` to exercise deletion through the real `VaultViewModel` and types the master-seed provider test fixture through its public interface. The source inventory remains 731 files / 637 usages. `crosswalk-summary.json` records one changed source mapping and two source paths removed from the candidate; the CSV contains 348 rows with all reviewer-owned fields blank. No prior candidate disposition carries forward.

The two historical paths reported absent from their former locations are not equivalent dispositions: `CredentialListScrollBenchmark.kt` moved from `feature/fido2/src/macrobenchmark/` to `macrobenchmark/src/main/`, while `HmacSecretProcessor.kt` was replaced by `CredentialBoundHmacDeriver.kt`. The historical owner paths remain in the response template for traceability; inspect the candidate inventory's `previous_candidate_path` and `candidate_path_relation` fields. The render-boundary benchmark claim and HMAC request/signing/cleanup claims remain unresolved absent applicable exact-candidate evidence.

`prior-review-crosswalk-2456-to-a06-20261207/` compares all 348 usage IDs from the completed 2456 response to this blank template. After inventory reconciliation, it verifies 25 audited inventory-field corrections and one changed source hash (`U-APP-MNEMONIC-LEAK-TEST-001`); the other 322 rows have no packet-owned field differences. Prior dispositions are shown only as historical context; all 348 rows still require a06-specific independent reassessment. Run `python prior-review-crosswalk-2456-to-a06-20261207/verify-prior-review-crosswalk.py` to verify the comparison.

Optional exact-candidate reviewer navigation aids are linked in `../t168-reviewer-report-name-candidates-a06cf640-20261206/` (54 report-name leads) and `../t168-reviewer-source-reference-candidates-a06cf640-20261206/` (48 source-reference leads plus a 170-row unmapped queue). Their separate manifests and verifiers bind the aids to this candidate and capture. They are not coverage findings or reviewer dispositions; the reviewer must inspect every cited test against the specific assertion and keep unsupported rows unresolved.

## Packet checks

Run these from this directory:

1. `python verify-candidate-packet.py`
2. `python verify-candidate-source-inventory.py`
3. `python heap-vaultviewmodel-delete-a06cf640-20261206/verify-heap-followup.py`
4. `python clipboard-force-stop-api29-api35-20261206/verify-clipboard-force-stop.py`
5. `python diagnostic-logcat-api29-api35-20261207/verify-diagnostic-evidence.py`
6. `python wallet-trim-api29-api35-20261207/verify-wallet-trim-evidence.py`
7. `python clipboard-di-api29-api35-20261207/verify-clipboard-di-evidence.py`
8. `python configured-writers-api29-api35-20261207/verify-configured-writers.py`
9. `python prior-review-crosswalk-2456-to-a06-20261207/verify-prior-review-crosswalk.py`
10. `python verify-candidate-inventory-rationales.py`
11. `python local-profile-device-api29-api35-20261207/verify-local-profile-evidence.py`

The heap verifier requires access to the restricted raw path. `SHA256SUMS.txt` covers every packet file except itself. `t168-candidate-source-inventory-a06cf640.json` binds the source paths and hashes to the exact candidate commit.

## Limits

This remains a transformed-target comparison only. It is not integration or release approval. The API 35 capture does not establish iOS or OEM-wide behavior, production signing/R8, hosted integration, live HID, successful automatic clipboard cleanup after force-stop, or all 348 secret-handling assertions. The exact-candidate force-stop follow-up instead observes the marker still present past 30 seconds on both devices and keeps the app outcome Unverified. Heap evidence is synthetic, two-device, and `heapAudit`-only; it does not establish byte-level zeroization, native/provider/OS erasure, or physical-media erasure. The previous `2456a225` reviewer response remains a separate candidate review and its dispositions are not transferred. T168 stays open.
