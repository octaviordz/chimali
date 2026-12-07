# T168 working-source reconciliation before candidate refresh

All 731 files in the sealed candidate 237200aa inventory are present. 729 retain their recorded SHA-256; two differ: `user_preferences.proto` adds the authorized Bluetooth tags 9/10, and `GetUserConsentUseCase.kt` corrects comments to explain intentional omission of optional request context. No runtime expression changed in the consent source.

`source-reconciliation.json` binds the sealed inventory and old/current file hashes with affected usage IDs. Run `python verify-reconciliation.py` from this directory before freezing; it fails if the inventory, files, expected difference set, or recorded current hashes change. This check does not inventory new untracked sources or replace configured source-root discovery in a fresh canonical capture.

The current source is not a refreshed candidate. Capture, comparison, updated inventory and independent reassessment remain required after committing. Original review packet/response and historical inventory are preserved. T168 remains open.
