# Candidate-bound T207 mapping correction

Candidate `6bc58586fa92ef65ca798495268f2421deab24a5`, tree `eee83212ac76b1727cfa003a169216c8b679cfe0`, parent `04afa4ca0975e0b218744989d800b4b2d386498a`.

Canonical row: `USAGE-U-FIDO-PROGUARD-SECURITY-RELEASE-001`.

## Corrected mapping

The candidate's `feature/fido2/proguard-rules.pro` blob `5c8fca0f619e49328e0a6021c931e0b7ed4a909c` contains 17 targeted Bouncy Castle keep rules. The retained selected R8 mapping excerpt lists those 17 names as identity mappings. The sealed R8 packet contains three release DEX inputs with hashes:

- `classes.dex`: `61c8c64ffc6fbc359517cf7dda984b3faec1fa0328d40486cd0449c9c7650fe9`
- `classes2.dex`: `d106ddfd5b7933a23d6442b8b2466cbafa2d32f2c2bb9ae60f535b8a2872a3c0`
- `classes3.dex`: `0a5ce57a79e16ff668204cbe6252d174338575286e744c6480a58e53a9ee5b56`

The original packet's summary lists 17 configured descriptors in `classes3.dex` and reports zero direct `android.util.Log` invokes in each DEX. The supplemental parser report lists the same 17 descriptor names in `classes3.dex` and reports zero direct invokes within that configured subset. The exact name-set comparison is in `provider-service-set-reconciliation.csv`.

The all-DEX count is **DISPUTED**: original summary `0`; supplemental parser report `26` (3 in `classes.dex`, 23 in `classes2.dex`, 0 in `classes3.dex`). The original filter has a documented false-negative mechanism and suppressed diagnostic information. The supplemental count has not been independently validated. Preserve both original reports; do not map either count as a verified result. The provider-subset zero is also retained as a tool-reported observation, not an independently verified count.

The R8 packet records a successful minification/build and selected rule/configuration/usage/mapping artifacts, but was collected from a dirty worktree. Only the enumerated Gradle/ProGuard inputs were verified against this candidate. Do not describe the entire build as a clean exact-candidate build.

`CredentialCryptoProviderTest.kt` at candidate blob `3d081bcffc2985f4e6b220f14b908a3dc4768f6a` is test-source presence, not execution. It has three test methods: ES256, Ed25519, and ML-DSA-65 synthetic key/signature round trips. It directly constructs a `BouncyCastleProvider` and invokes named services through that object. It checks the provider classloader against the target APK, but does not invoke the production registration loader or verify global provider identity/priority/restoration. No candidate-bound production-signed release test was run.

The `47361726` provider-state runtime is not transferable: it is a different candidate, different test, temporary local signing identity, and synthetic sentinel branch. Keep it separate.

## T207 disposition state

T207 remains `Unresolved`. Correct this row's evidence map to show: (a) keep-rule and R8 excerpts are static evidence; (b) the original all-DEX zero is disputed and unreliable; (c) the parser's 26 is unverified; (d) test source exists but was not run against a production-signed release target; and (e) provider registration/runtime and sensitive-log behavior are not established. The current focused reviewer response also says `Unresolved`; its CSV must be corrected for an extra unnamed field before formal response overlay. This mapping correction is additive and does not overwrite the original packet, response, or row history.
