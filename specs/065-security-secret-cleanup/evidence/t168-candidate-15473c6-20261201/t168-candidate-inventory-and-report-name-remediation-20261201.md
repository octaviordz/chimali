# T168 Candidate Inventory and Report-Name Remediation

**Candidate reviewed:** `15473c612ff89c472805f945170854afad6d0bc3`  
**Candidate tree:** `938fdf7a028a9fbd2ab94c31a2a752dc4f13dd7a`  
**Prior reviewer disposition:** Do not approve; 343 unresolved. This addendum does not change that disposition or resolve any owner/security row by itself.

## Inventory correction

The original `specs/065-security-secret-cleanup/source-inventory.json` remains a historical snapshot bound to `e4c64e947bc9d06740c30068d764570d536a2a39` / `a8acf6c59230d2a6e69de89d35aaba65d08acabc`. It is not rewritten. A supplemental candidate-specific inventory was generated at `t168-candidate-source-inventory-refresh-15473c6.json` and records the exact reviewed candidate identity.

The supplemental inventory rehashed all 730 historical file entries from candidate Git blobs; no source path was missing. It replaces the removed `feature/fido2/src/macrobenchmark/.../CredentialListScrollBenchmark.kt` entry with the actual `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt` path, updates its linked usage record, includes `macrobenchmark` in the module list, and adds its previously unlisted `build.gradle.kts` as an explicit `Open` build-configuration entry. The result contains 731 files and 637 usages. It applies 38 file-specific rationale corrections: 35 unchanged source proposals whose recorded SHA-256 matched, plus three rationales manually rechecked against exact candidate blobs for `UserPreferencesSerializer.kt`, `UserPreferencesSerializerTest.kt`, and `AuthenticationConsentStateOwnershipTest.kt`. No non-initializer inventory entry retains a `Fido2Initializer` rationale.

The candidate's historical inventory input SHA-256 is `435481669f795bca0e132b122042b9721c943192b3a013ffc386642d01c43d82`; the remediation-register input SHA-256 is `3772ea3bf3d4882d15106b974cdcd2061d8c29d71452cae7c47ba1e1d6678038`.

The corrected benchmark description is limited to source behavior: synthetic titles, isolated benchmark package, UI Automator handles, aggregate timing, and teardown clearing. Candidate-bound benchmark runtime and Compose/renderer/IME/heap retention remain unverified. The supplemental inventory does not retroactively refresh the completed response CSV's canonical-rationale column and is not an independent reviewer acceptance.

## Test-report attribution correction

The candidate's retained feature:fido2 reports contain 52 unique names across the three suites singled out in the independent findings. The broader XML scan found one distinct duplicate in `AuditTimestampMappingTest`: `[1] before-created` was emitted by two parameterized methods. Those methods now include suite name, method display name, index, and argument in each case name. The targeted `:feature:fido2:testAndroidHostTest --tests com.chimali.fido2.data.mapper.AuditTimestampMappingTest` run passed; the generated XML contains five cases with five unique names.

That test source edit and run are from the modified working tree, not candidate `15473c6`; a refreshed candidate and report capture are still needed before claiming candidate-bound remediation. The three cited suite reports and the reviewer-owned CSV remain unchanged. The report-name correction does not resolve security owner outcomes.

## Remaining review status

The source inventory correction and test-name cleanup address only two findings in the completed review. Candidate-bound runtime and heap evidence remains absent or incomplete for the rows identified by the reviewer, and 343 rows remain unresolved. T168 stays open; the original candidate packet and reviewer artifacts are preserved.
