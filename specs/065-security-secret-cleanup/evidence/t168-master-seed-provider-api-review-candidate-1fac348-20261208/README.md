# T168 master-seed provider API reassessment — candidate `1fac3483`

This focused packet requests independent reassessment of `U-SEC-MASTER-SEED-PROVIDER-API-001` against candidate `1fac3483712ef667bf4623b439304b2e752cfdd8` / tree `68a83e5a9f6fe29a72d5ec8a5c37ad003eb8e9ff`. It is bound to capture `9363d0bf-f473-499f-863a-0114c751d93e` and accepted transformed target run `5826020c-430c-4dc2-82cd-3bee8014a5ae`.

The exact API 35 ATD candidate capture is stored at `D:\temp\t168-candidate-1fac348-20261208-capture\9363d0bf-f473-499f-863a-0114c751d93e`. Run `python -B verify.py` from this folder to verify candidate/tree/run identity, source and report hashes, the removal proof, baseline provenance, comparison decision and packet checksums.

## Requested review

The previous 9972d843 independent review left this row `Unresolved`: its tests exercised only the concrete `WalletMasterSeedProvider`. This candidate adds a reusable abstract test suite typed to the public `MasterSeedProvider` interface. The suite exercises four contracts: distinct mutable getter-owned values; session clear cancellation and generation fencing; cancellation scoped to owner kind; and caller mnemonic-buffer erasure after import. The inherited suite passed 21/21 cases in the exact candidate report.

Please assess whether this materially supports the interface contract and record a disposition only for this row. Bound any acceptance to the executed `WalletMasterSeedProvider` implementation and the listed assertions. Other implementations, persistent/native/provider copies, consumer cleanup, runtime/heap erasure, production R8/signing and unrelated inventory rows remain outside this evidence.

The candidate comparison passed floors, compatibility and regression only in `TransformedTargetComparisonOnly` mode. Promotion is ineligible, publication is Pending, integration is Unverified, and T168 remains open. The known post-capture `run-as: unknown package: com.chimali.fido2.test` cleanup warning remains unconfirmed.
