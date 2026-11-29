# Candidate 3b secure-random owner review — 2026-11-23

- Candidate commit/tree: `3b349c903db7fa495133d29e71d9ebc802980ef0` / `ea09d615a0386bf9ac4aef64b3356173d00e0774`.
- Scope: Android actual, iOS actual and common failure-handler usages `U-SEC065-CORE-033-ANDROID`, `U-SEC065-CORE-033-IOS`, and `U-SEC065-CORE-033-BOUNDARY`.
- Candidate source review: Android actual allocates a result buffer and fills it with `java.security.SecureRandom`; iOS actual allocates a result buffer and fills it through `SecRandomCopyBytes`; both delegate failure handling to the common `fillSecureRandomBytes` routine. That routine returns the same buffer on success and, on nonzero status or caught `Exception`, zeroes the buffer and emits a fixed exception without the provider exception as cause.
- The retained exact-candidate common host XML contains three passing helper tests for successful buffer identity, partial-buffer clearing on nonzero failure, and partial-buffer clearing/cause dropping on provider exception. It does not execute either Android or iOS actual provider. The iOS native build/runtime, Android provider failure behavior, fatal `Error`, consumer cleanup and heap/native copies remain unverified. This is a source-scoped assessment, not cross-platform runtime proof.

## Candidate source hashes

| Source | SHA-256 |
|---|---|
| `core/domain/src/androidMain/kotlin/com/chimali/core/domain/valueobject/SecureRandom.android.kt` | `5B5BFF112DAA01D24290C9B9E47E6B0250BF1A474CDFD0B3A6C5F435068A96E2` |
| `core/domain/src/iosMain/kotlin/com/chimali/core/domain/valueobject/SecureRandom.ios.kt` | `3DCAA65E8A6CE57A87E8B312F56F39E5BFA540F459906336C0C40FB4FBD200E3` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/SecureRandomStatus.kt` | `8B36345ED77DE4DB9967A8E137FC68A52F2CC472CCF542B7835077799340DDA8` |
| `core/domain/src/commonMain/kotlin/com/chimali/core/domain/valueobject/CredentialId.kt` | `28104C28CEC6419127ABC9757AFD54AF9105B9ADB502D1C68CE9FF37B5966108` |
| `core/domain/src/commonTest/kotlin/com/chimali/core/domain/valueobject/SecureRandomStatusTest.kt` | `A0ADD0F1BE634F9B2CADE574B4313802DD4703A32DC850D30C8B2C29CF8E5F0C` |

## Retained common helper report

- XML: `candidate-3b-core-domain-security-results-20261122/domain/TEST-com.chimali.core.domain.valueobject.SecureRandomStatusTest.xml`
- Result: 3 tests, 0 failures, 0 errors.
- SHA-256: `53CE8B7995332ABE77D326940DC84ED6F8A2B0EA6BC6DB16C4ED1489DA91B527`

The `CredentialId.generate` caller remains covered by its separate inventory row. T121 remains open.
