# T121 candidate source-inventory refresh — `b41c8387`

## Candidate identity

- Commit: `b41c83873dc8d0757b7c63cdc245e6c86aa46e50`
- Tree: `ee52684caf24655f8609de90aecf211e3bad02a4`
- Clean candidate checkout: `D:\temp\chimali-sec065-5148c8`
- This is a local source freeze; the reviewer worklist has no reviewer dispositions yet.

## Structural reconciliation

The candidate removes the legacy `BluetoothHidAuthenticator` API, Koin module, implementation, and obsolete unit test. The inventory drops their four file records and four corresponding usage rows. The remaining source records and independent review worklist were refreshed against the exact candidate bytes.

- Configured Gradle modules: **14/14** match `settings.gradle.kts`.
- Inventory: **733 files**, **637 usages**, **0** missing files, hash mismatches, duplicate paths, broken reciprocal links, missing owners/classifications, or invalid classification/boundary references.
- Independent review worklist: **637 rows**, all IDs unique, no missing/extra rows or metadata/hash mismatches.
- Boundary applicability subset: **497** rows, exact match for all inventory usages with no boundary IDs.
- Reviewer fields populated: **0**; independent semantic review remains pending.
- Candidate-revision usages: **0**; 637 usage assessments retain prior provenance and are presented for candidate-specific review with refreshed source hashes.
- The prior 3b owner-outcome gap register still has **348** historical rows; this inventory refresh does not resolve them. `CLS-VAULT-004` and `BND-UI-004` remain unused classifications/boundaries pending their documented dispositions.

## Artifact hashes

- `source-inventory.json`: SHA-256 `0bf7b7ae24fb5f769a1ad410c0ea144ba72b6bc9a2d36e845789bbb60c0f48b8`.
- `t121-independent-review-worklist-candidate-b41c8387-20261126.csv`: SHA-256 `861f6bea4fb2510773149a6e6d109fbb4afb6a0559e81f15e855e0554f355991`.
- `t121-boundary-applicability-review-candidate-b41c8387-20261126.csv`: SHA-256 `02b73e4041a60ca962b1b984bf14a0a6a00ccb6b38f992fce6a885c3d8711140`.
- Inventory verifier output: `evidence/candidate-b41c8387-t121-inventory-refresh-20261126/inventory-verification-output.txt`.
- Worklist and boundary subset verifier output: `evidence/candidate-b41c8387-t121-inventory-refresh-20261126/worklist-verification-output.txt`.

This proves structural/source-hash binding only. Per-owner terminal-outcome assertions, semantic review of the 637 rows, unresolved retention findings, and the pending independent reviewer remain open; **T121 stays unchecked**.
