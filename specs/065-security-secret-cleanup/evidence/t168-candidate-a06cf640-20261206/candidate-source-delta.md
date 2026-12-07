# Candidate Source Delta — `a06cf640`

This candidate follows reviewed candidate `2456a2254ef597ccd63e5e34af9626a04c869720` with two test-source changes:

1. `LeakCanaryMnemonicOwnerTest` now exercises synthetic vault deletion through the actual `VaultViewModel` and production `VaultService` binding. It stores the ViewModel in the isolated host Activity `ViewModelStore`, loads a synthetic item, dispatches the delete intent, waits for state removal, and checks that title, payload, and CRDT buffers have been cleared before the deleted heap checkpoint. The full candidate capture retains the existing test-source hash binding; the dedicated API 29/API 35 supplement records direct test XML and eight heap analyses.
2. `WalletMasterSeedProviderTest` declares its fixture through the public `MasterSeedProvider` interface.

The exact candidate capture completed 305 suites / 1,947 cases (1,943 passed, four expected skips, zero failures/errors), 68.328% repository instruction coverage, and a passing explicit `TransformedTargetComparisonOnly` comparison against published target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`. The `:core:bluetooth` removal proof is rebound to this candidate tree and the same published target inventory.

The independent response for `2456a225` does not transfer. This packet has a new blank 348-row review template. Clipboard lifecycle, force-stop, production release behavior, platform/provider erasure and remaining unmatched source rows are not re-established by the VaultViewModel supplement; T168 remains open.

The two historical paths absent from their former locations are path dispositions, not both functional deletions: `feature/fido2/src/macrobenchmark/kotlin/com/chimali/fido2/performance/CredentialListScrollBenchmark.kt` moved to `macrobenchmark/src/main/kotlin/com/chimali/macrobenchmark/CredentialListScrollBenchmark.kt`; `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/HmacSecretProcessor.kt` was replaced by `CredentialBoundHmacDeriver.kt`. The historical owner paths remain in the response template for traceability. Review the candidate inventory's `candidate_path_relation` and assess whether the new location/replacement supports each row. The render-boundary benchmark claim and HMAC request/signing/cleanup claims remain unresolved absent applicable exact-candidate evidence.
