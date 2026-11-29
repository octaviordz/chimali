# Candidate 3b Android credential-provider test owner review — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: `U-APP-CREDENTIAL-PROVIDER-TEST-001`, the app instrumentation test owner for synthetic signing keys and verification inputs.
- Candidate source behavior: `CredentialCryptoProviderTest` verifies that Bouncy Castle is loaded by the target APK class loader, checks KeyFactory service availability for EC, Ed25519 and ML-DSA-65, generates synthetic key pairs, round-trips encoded public keys, signs and verifies a fixed synthetic message, and rejects a changed message.
- Candidate-bound runtime: exact candidate `diagnosticRelease` app and test APK hashes were executed on the isolated AOSP API 35 AVD using an explicit serial-scoped instrumentation command. All three tests passed. Both packages were uninstalled and verified absent after execution; the normal `com.chimali` package and attached phones were not targeted.

| Artifact | SHA-256 |
|---|---|
| `app/src/androidTest/kotlin/com/chimali/CredentialCryptoProviderTest.kt` | `AF3E22DC9400B93DDB2AB57D1CC79B951A9B8329E74CE8C90C78EFDE7B5F10F7` |
| diagnosticRelease app APK | `1E0F00E51089C2FE01B8684115ABFC4505E8EBC7E33436B7757E960B43D9300F` |
| diagnosticRelease instrumentation APK | `0C1F97A033D323E0027737C079EE52EB940E98BFF82E19BAD186D4526BDC5886` |
| retained transcript | `CEEF0FBA8E07A02BF431B61A1BCA892DAD1A0D6CEECAF8CB6683D42A024E85C0` |

- Limits: all inputs are synthetic and the source test does not persist them, but it does not explicitly erase encoded keys, signatures, messages or generated key-pair objects. Provider/native copies, heap retention, cleanup on test interruption, other Android/OEM versions and iOS behavior remain Unverified. The diagnosticRelease variant is release-derived with a test-only seam, not product signing evidence.

T121 remains open for provider/native retention, broader owner outcomes and the residual inventory.
