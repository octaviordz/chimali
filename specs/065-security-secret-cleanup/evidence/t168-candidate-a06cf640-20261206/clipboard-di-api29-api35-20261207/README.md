# Candidate-bound clipboard DI follow-up — a06cf640

Exact candidate `a06cf6400fae57c991cbf2a4be97ded66fce269f` ran `VaultPasskeyWiringTest#productionGraphResolvesQualifiedServicesInEitherRelativeModuleOrder` on physical Mi A2/API 29 and API 35 ATD. Both reports pass 1/1. The test resolves the production `ClipboardManagerService` to `AndroidClipboardManagerService` and checks relative module ordering.

This supports Koin binding and module-order compatibility only. It does not establish clipboard lifecycle or data erasure. The `diagnosticRelease` build is devRelease-signed and uses a diagnostic-only R8 keep seam; it is not production signing/R8 evidence. APKs are not included; local hashes and candidate source bindings are in the manifest. Both isolated diagnostic package IDs were verified absent afterward; the pre-existing `.t122probe` package was not touched.

Run `python verify-clipboard-di-evidence.py` from this directory.
