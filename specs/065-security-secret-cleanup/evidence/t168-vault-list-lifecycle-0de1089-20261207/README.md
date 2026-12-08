# Candidate-bound vault list lifecycle test — 0de1089

This supplement is tied to candidate `0de10891578078bb1f527f825dcfa5c97d3b78af` / tree `1a6f7faf618622be1eddb57a4f1a0a307ff0ef37`. The original candidate review packet and blank CSV remain unchanged.

## Result

On the physical Xiaomi Mi A2 / Android 10 (API 29), the candidate worktree ran `VaultOwnershipNavigationTest` on the connected instrumentation runner. The parameterized class completed 21 cases across password, credit-card, and note entries with 0 failures and 0 ignored. The exact target method `backgroundingErasesListBuffersAndForegroundReloadsActiveItems` started and finished successfully for all three entry types. The filtered `TestRunner` event log and Gradle task receipt are included. This Android Gradle Plugin connected library-test task did not produce standalone JUnit XML.

The target test retains references to the loaded item's title `CharArray`, payload and CRDT `ByteArray`s. It moves the Activity lifecycle to `CREATED`, verifies those old buffers are zeroed and ViewModel list/labels are cleared, then moves back to `RESUMED` and verifies a newly loaded title owner is distinct. The test source uses in-memory synthetic storage, deterministic synthetic key material and a fake clipboard service. No physical clipboard read or write occurred.

## Scope and review request

This is candidate-bound Android evidence for `U-VAULT-LIST-LIFECYCLE-ANDROID-TEST-001`, `U-VAULT-LIST-LIFECYCLE-001`, and the broader `U-VAULT-NAV-OWNER-TEST-001`. The full 21-case class covers background list cleanup/reload, editor draft discard, discard/reload details, failed-save retry, system-back discard, graph disposal during save, and saved-state restoration for each synthetic entry type. Please reassess these rows with the limitations below. This supplement records no reviewer disposition.

The result covers one physical API 29 device. It does not establish production database persistence, API 35/OEM behavior, process-death or force-stop cleanup, heap retention, production R8/signing, clipboard behavior, native/provider/OS storage erasure, or WAL/physical-media erasure.

## Verification

Run `python verify-vault-list-lifecycle.py` from the repository root. It checks the exact candidate/source binding, runner start/finish records for all three parameter variants, 21/0/0 suite result, device and package-cleanup receipts, and the checksum manifest.
