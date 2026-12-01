# T168 Independent Review Follow-Up — Candidate `15473c6`

## Review scope

This packet requests an independent, row-specific reassessment of supplemental evidence for the already-reviewed candidate `15473c612ff89c472805f945170854afad6d0bc3`, tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`. It does not replace the original packet, completed 347-row response, or **Do not approve** disposition. The original response records 4 narrow acceptances and 343 unresolved rows.

**Original packet:** `independent-review-packet.md`, SHA-256 `07a4667702c67ae693034a6eeb440227388687a2272cbe2b3bb9f9b39ff720de`  
**Original completed response:** SHA-256 `969cccdc5da4f0db24c8a144f0dfefbe5a40f385e3bd759b2bd9cdc84f6ffffb`  
**Original disposition:** SHA-256 `0fbc8f451055a85e473962853c30014eb1985a1f4f12e977993c2a7dfb42a04a`

### Candidate-bound heap captures

See `t168-candidate-runtime-heap-clipboard-evidence-20261201.md`. Four synthetic lifecycle instrumentation cases passed on the API 35 ATD emulator. The initial analysis used the candidate's `HeapMarkerInspector`; the reference-aware external reanalysis documented below supersedes its reachability results for both API 35 and API 29. No zeroization, physical erasure, or native/provider/database absence is claimed.

Please reassess:

- `U-APP-MNEMONIC-LEAK-TEST-001` — candidate-bound synthetic lifecycle and heap observations; account for 3/4 active marker slots and unrooted terminal matches.
- `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001` — candidate-bound passkey lifecycle and heap observations; account for unrooted terminal matches.

The Vault note and password/card UI cohorts do not exercise repository deletion or SQLCipher writes. `U-VAULT-REPOSITORY-READ-OWNER-001` remains unresolved on this evidence.

Raw HPROFs, expected-marker dictionaries, original and corrected analyzer output, APKs, and summaries are retained outside Git at `D:\SEC065-heap-t168-candidate-15473c6-20261201`. The regenerated 95-entry manifest SHA-256 is `331d7c5a41dcace2151a8d72df99bce7e5d282e34136c83d66553945315cefd7`. Access is restricted to the current operator and SYSTEM. The reviewer needs controlled local access to inspect raw HPROFs; do not copy them into the repository or an unrestricted share.

### Additional candidate-bound physical API 29 heap captures

**Correction (2026-12-01):** The initial API 29 report incorrectly treated `java.lang.ref.Reference.referent` as a strong path and interpreted Cleaner/Keystore paths as rooted provider copies. That interpretation is withdrawn. The reference-aware reanalysis excluded `referent` edges and reran all 16 API 29 and 16 API 35 HPROFs; each analysis passed with rooted positive controls. Both cohorts now have the same marker-slot results: mnemonic 0/4 baseline, 3/4 active, 0/4 disposed and terminal; passkey 0/5 baseline, 5/5 active, 0/5 terminal; Vault note 0/7 baseline, 7/7 active, 0/7 disposed and terminal; Vault password/card 0/21 baseline, 21/21 active, 0/21 disposed and terminal. Exact corrected outputs, methods, hashes and limits are documented in `t168-reference-aware-heap-analysis-correction-20261201.md` and the corrected API 29 addendum. This remains Java heap strong-reachability evidence only; unknown-origin unrooted matches do not establish lifetime or erasure.

Raw API 29 HPROFs, marker dictionaries, original and corrected capture/analyzer output are outside Git at `D:\SEC065-heap-t168-candidate-15473c6-api29-20261201`; the regenerated 97-entry manifest SHA-256 is `e8298f14604bbf6bd5d3b841f896d4032a050d4d24d784b127198cf0c50e9bc9`. ACL inheritance is disabled, with Full Control limited to the current operator and SYSTEM. Please use controlled access for raw review.

Please reassess `U-APP-MNEMONIC-LEAK-TEST-001` in light of the corrected API 29 analysis. Explicitly record that the earlier provider-path rooted-copy interpretation was invalid due to weak-reference traversal, and state whether this correction changes the row's disposition or accepted limitations. The original 347-row response and **Do not approve** disposition remain unchanged pending that focused reassessment.

### Candidate-bound clipboard evidence

The exact candidate's isolated clipboard-observer instrumentation passed 1/1 on API 35 ATD and physical Xiaomi Mi A2/API 29. Both runs check separate observer process, metadata-only results, `EXTRA_IS_SENSITIVE=true`, and ownership-checked cleanup of synthetic markers.

The host-controlled synthetic `scheduled-attempt` procedure passed on both devices. It confirmed a 30-second deadline, a scheduled clear request, and independent observation of an absent marker 290 ms after the deadline on API 35 and 345 ms after the deadline on API 29. In both runs the target remained alive, and the device stayed awake and unlocked. These runs do not establish process-death, app-switch, locked-sleep, OEM background restriction, replacement-race, or production R8/signing behavior. The runner JSON field `executionMode=physical-device` is a generic non-synthetic mode label; the API 35 device is an emulator, as verified by the fingerprint in the evidence addendum.
Separate physical API 29 runs then installed the exact candidate `clipboardAudit` target and observer APKs and exercised ordinary process termination (`am kill` after background confirmation) and force-stop. After a 31-second wait in each case, the metadata-only observer still matched the synthetic sensitive marker. Neither run had a terminal cleanup receipt, so both are recorded **Unverified**; the observer performed an ownership-checked cleanup and then verified absence. The paired reports and hashes are in `clipboard-api29-candidate-process-termination-20261201/` and `clipboard-api29-candidate-force-stop-20261201/`. The installed candidate APK hashes match the restricted artifact manifest; the host controller (`tools/security/run-clipboard-observation.ps1`, SHA-256 `B2EFD4B0C0AC0360ABFA892A851C6BB5D5604544439903A960E3205D7C489A4C`) is from the modified worktree and is explicitly separate from the candidate application/observer identities. These runs show that the clipboard item can remain present after the app is terminated; they do not show automatic cleanup after termination, prove a 30-second cleanup guarantee in this state, or cover locked/sleep/OEM behavior.

Please reassess:

- `U-CLIP-TARGET-AUDIT-ACTIVITY-001` — two API-level scheduled-attempt results and the candidate APK force-stop / ordinary-termination observations above.
- `U-CLIP-OBSERVER-ACTIVITY-001` — observer behavior in controls, scheduled observations, and ownership-checked post-termination cleanup observations.
- `U-CLIP-OBSERVER-ISOLATION-TEST-001` — API 29 and API 35 instrumentation results.

### Inventory correction

The historical canonical inventory and completed reviewer CSV remain untouched. A separate candidate-specific supplemental inventory now records the exact 15473c6 commit/tree, rehashes 731 file entries with zero mismatches, and links 637 usages. It replaces the removed benchmark source path, adds the macrobenchmark build configuration as `Open`, and contains 38 source-specific rationale updates. The three proposals with changed source hashes were reinspected against the exact candidate. No non-initializer record retains the stale `Fido2Initializer` rationale.

Please independently inspect the supplemental inventory and determine whether the path, build-configuration, hash, and rationale corrections are accurate. This is not a self-approved change to the canonical inventory, and no reviewer disposition should be inferred from its existence.

### Test-report display-name correction

The three suites cited in the original findings have 52/52 unique case names in the exact candidate reports. A separate scan found one duplicate `[1] before-created` in `AuditTimestampMappingTest`; a source fix was made in the modified worktree and the focused test passed 5/5 with unique names. That edit and test result are not part of candidate 15473c6. Please correct the factual review note if appropriate, but do not treat the source remediation as candidate-bound until a refreshed candidate and report are supplied.

### Candidate-bound macrobenchmark evidence

The exact candidate `15473c612ff89c472805f945170854afad6d0bc3` / tree `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a` was checked out clean and run on the physical Mi A2/API 29. `:macrobenchmark:connectedBenchmarkAndroidTest` passed 1/1 with five measured iterations; the `@After` package-clear assertion passed and the isolated packages were removed after the run. Retained XML, benchmark metrics, device identity and hashes are in `benchmark-api29-candidate-15473c6-20261201/README.md`. The benchmark uses synthetic credentials and establishes execution plus test-data cleanup only; it supplies no secret-erasure or heap-retention evidence. Please disposition `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` against the source change and this narrow runtime result, preserving those limits.

### Candidate-bound Android wallet recovery and encrypted database

The clean exact-candidate checkout was run on the physical Mi A2/API 29 with `:feature:fido2:connectedAndroidDeviceTest` filtered to `LocalProfileLifecycleTest`. The suite passed **7/7** (zero failures, errors, or skips). `emptyEncryptedRecoveryStoreInitializesAndReconstructsTheSameWalletAndDatabase` exercised production `WalletMasterSeedProvider`, Android Keystore-backed `EncryptionWrapper`, a UUID-isolated DataStore recovery file, and encrypted SQLite3MC database creation/reopen/reconstruction. Test XML, exit code, source hashes, device identity, cleanup details, and instrumentation APK digest are in `wallet-recovery-db-api29-candidate-15473c6-20261201/README.md` and its `SHA256SUMS.txt`.

Please reassess Android-runtime applicability for `U-FIDO-LOCAL-PROFILE-DB-TEST-001`, `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001`, and `U-PREF-SERIALIZER-001` against this candidate-bound evidence. Keep heap/provider/native/media erasure, production signing/R8, other devices/OEMs, and unexercised owners open. The test asserts that shared alias `chimali_datastore_key` exists but does not remove it; its pre-run presence was not recorded, so the packet does not claim that device state was restored byte-for-byte. This supplement does not modify the original 347-row response or its **Do not approve** disposition.

## Reviewer response requested

For each row below, record **Accept**, **Accept with limitation**, **Unresolved**, or **Reject**, with a concise rationale and evidence limit. Where the new evidence does not exercise the owner, retain `Unresolved`.

| Usage ID | Reviewer disposition | Rationale and accepted limitations |
|---|---|---|
| `U-APP-MNEMONIC-LEAK-TEST-001` | Pending | |
| `U-APP-MNEMONIC-LEAK-TEST-001` — physical API 29 reference-aware heap reanalysis correction | Pending | |
| `U-CORE-PASSKEY-CREDENTIAL-MODEL-OWNER-001` | Pending | |
| `U-CLIP-TARGET-AUDIT-ACTIVITY-001` | Pending | |
| `U-CLIP-OBSERVER-ACTIVITY-001` | Pending | |
| `U-CLIP-OBSERVER-ISOLATION-TEST-001` | Pending | |
| `U-VAULT-REPOSITORY-READ-OWNER-001` | Pending | |
| `U-FIDO-CREDENTIAL-LIST-MACROBENCHMARK-RENDER-BOUNDARY-001` | Pending | |
| Inventory rationale/path correction | Pending | |
| Test-report finding correction | Pending | |
| `U-FIDO-LOCAL-PROFILE-DB-TEST-001` | Pending | |
| `U-WALLET-MASTER-SEED-PROVIDER-OWNER-001` | Pending | |
| `U-PREF-SERIALIZER-001` | Pending | |

**Reviewer name / role:** Pending  
**Review date:** Pending  
**Independence statement:** Pending  
**Overall disposition for this addendum:** Pending  
**Does the original Do not approve disposition change?** Pending

Do not modify the original 347-row response or disposition. This addendum cannot approve T168 while the remaining unresolved rows and release gates remain open.
