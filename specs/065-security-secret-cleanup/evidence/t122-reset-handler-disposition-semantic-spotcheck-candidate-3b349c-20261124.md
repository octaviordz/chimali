# T122 reset-handler disposition semantic spot-check — candidate 3b

## Candidate and evidence

- Frozen candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Source `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/ctap2/Ctap2ResetAuthenticatorHandler.kt` has candidate SHA-256 `e28f5881b3b4feaff7eba24a7f2aff60e6823f16c391f1b3bb6691961c2b0b30` and emits only the fixed labels `Handling authenticatorReset` and `Authenticator reset failed with a FIDO2 error`.
- Its linked `SEC065-DB-010` concerns authenticator-reset reachability and residual identifying projections. The candidate-wide tracked reference census reports only the handler declaration, synthetic performance fixture construction, and an assessment label; no production dispatcher, transport, or app source invokes it. See `t122-ctap2-reset-handler-unreachable-candidate-3b349c-20261123.md`.

## Disposition review

KSP generates a Koin `single` provider for the handler, and `ChimaliApplication.onCreate()` includes the generated Fido2 module. The handler is therefore registered and resolvable through Koin. However, the candidate-wide tracked reference census finds no production consumer that resolves the handler or calls `handle()`; the remaining references are the declaration, a synthetic performance fixture and an assessment label. The source comment also states that the handler is not connected to the CTAPHID command switch. The per-source disposition “Not applicable to current production destinations” is justified only for diagnostic execution: DI registration is class/provider reachability, not evidence that the handler method runs or emits output. The generated registration and call-site census are preserved in `candidate-3b-t122-reset-koin-registration-review-20261124/generated-registration-excerpt.txt`.

This is an implementation-side spot-check of one row, not independent acceptance. It does not close reset persistence, historical event deletion, SQLite page/WAL lifetime, physical erasure or the remaining T122 rows. T122 remains open.
