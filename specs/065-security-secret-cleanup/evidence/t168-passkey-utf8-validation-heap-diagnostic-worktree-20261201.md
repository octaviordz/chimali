# T168 Passkey UTF-8 Validation Heap Diagnostic — Modified Worktree

**Purpose:** Investigate the API 35 terminal passkey marker previously rooted through `sun.misc.Cleaner` / Android ICU `CharsetEncoderICU.allocatedInput` in candidate `0fef38a`.

**Base commit/tree:** `0fef38a219f01d17fe438899b45caf523c5b033f` / `eef13cad10e47524ed318f00be5c1036ead71a09`
**State:** Diagnostic against a modified, uncommitted worktree. This is **not** a refreshed candidate and must not replace or revise the review of commit `0fef38a`.

## Finding and code change

The candidate's `PasskeyCredential.utf8Size` validated sensitive names by creating a UTF-8 `CharsetEncoder` over `SensitiveCredentialText`. The previous terminal root was an ICU encoder-owned `char[]`. Changing only the heap test's marker-file writer from `OutputStreamWriter` to direct ASCII-byte writes did not remove the terminal match. After replacing `utf8Size` with a scalar-by-scalar UTF-8 byte counter that reads the sensitive owner directly, terminal exact-marker matches were absent in both API 29 and API 35 diagnostics.

The counter preserves one-, two-, three-, and four-byte UTF-8 sizing; accepts valid surrogate pairs; rejects unpaired surrogates; uses checked addition; and creates no encoder or encoded plaintext buffer. The constructor's existing failure cleanup erases owned fields when validation rejects malformed text. The test helper also writes its known-ASCII marker dictionary directly to bytes to avoid adding encoder buffers to the measured heap.

The change is consistent with the original ICU root being produced by name validation rather than a retained `CredentialManagementViewModel` owner. This diagnostic does not establish the source or lifetime of unrelated provider/native buffers.

## Validation

- `PasskeyCredentialTest`: 28 tests passed, zero failures/errors/skips. Added checks cover malformed high/low surrogates with owner erasure and four-byte UTF-8 boundary sizes.
- Full `tools/local-ci.ps1 -NoFix -NoConfigurationCache`: passed, including Ktlint, Detekt, release lint, compile-all, and Android Host tests (241.72 seconds).
- Heap-audit target and instrumentation APK installation succeeded on the API 35 emulator and physical API 29 Mi A2.
- `LeakCanaryMnemonicOwnerTest#credentialManagementDisposalClearsSyntheticPasskeyIdentityOwners`: `OK (1 test)` on each device.

| Runtime | Baseline | Active | Terminal | Positive control |
|---|---:|---:|---:|---:|
| API 29 physical Xiaomi Mi A2 (`2ac6876`) | 0/5 rooted | 5/5 markers rooted (8 matching objects) | 0/5 rooted | 2 rooted objects at each checkpoint |
| API 35 Android Test Device x86_64 emulator (`emulator-5554`) | 0/5 rooted | 5/5 markers rooted (8 matching objects) | 0/5 rooted | 2 rooted objects at each checkpoint |

Active roots pass through `CredentialManagementViewModel.fullCredentialList`, as expected while the list is alive. At terminal, the inspector found zero rooted expected marker objects on both devices. The positive control remained detectable in every dump. This is exact-marker reachability evidence for these synthetic tests; it does not establish byte zeroization, physical erasure, production behavior, or absence from native/provider storage.

## Integrity and tool identity

Each restricted raw manifest covers the three HPROFs, marker dictionary, and capture summary for that run. All five entries in each manifest verified; recursive ACL checks found only the current operator and SYSTEM after tightening the generated-file ACLs.

- API 29 raw files: `D:\SEC065-heap-t168-passkey-fix-api29-20261201`, run `pfix29b`; raw manifest SHA-256 `6eddcbce0a88b5171774f26a26dfb8fd9319c777f94edb3be6f8fff91917cf9b`.
- API 35 raw files: `D:\SEC065-heap-t168-api35-harness-fix-20261201`, run `pfix35c`; raw manifest SHA-256 `da817a2f381972e04a5a11cdee1886220b923cbb666e9d4fb1d812d60245baa3`.
- Capture harness `tools/security/run-heap-capture.ps1`: SHA-256 `534e1a4f73c0555e63a548415fa5ab3f0ec6fb8c39445285fb1a81cf2515abc2`.
- Inspector `tools/security/HeapMarkerInspector.java`: SHA-256 `d5f4ba6dc3b1798a3d1b9345cfc1ede50de23c4b0301d98266c36d896ab10036`.
- Installed `heapAudit` app APK: SHA-256 `83a9b79e117ac472242e4527299e405d087bcdfeaac511b35eec4c1ffeb5b5f7`.
- Installed `heapAudit` instrumentation APK: SHA-256 `c64cb6260fcb867b18602f826891a7a2a4c81b158205bad2d28cc002604de2d5`.

Modified source-file SHA-256 values identify the tested worktree inputs:

- `app/src/androidTest/kotlin/com/chimali/LeakCanaryMnemonicOwnerTest.kt`: `b8ba270b3278823b96d1592b7af74a06ec8dda5ed2638fb9cc6d2e7474745ace`
- `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/domain/model/PasskeyCredential.kt`: `6f2839f0b87401d2a0ae2b04c263d5d66ca15fd94a22235771b4bed4bb3c6d04`
- `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/model/PasskeyCredentialTest.kt`: `f8ee8e4e6c98d7e978589043839e6584175a51ca962414592305e7d7d3cfe117`

## Scope and next gate

Both runs use synthetic identity markers and the debug-enabled `heapAudit` variant, not production signing/R8 or a release app flow. They cover one physical API 29 device and one API 35 emulator only. Provider/native storage, other OEM/API versions, database/IME paths, and full T168 review remain open.

The reviewer’s prior disposition remains bound to candidate `0fef38a`. These changes require a refreshed candidate and new candidate-bound capture/review after the owner commits the source changes. T168 remains open; the original 347-row review and its 343 unresolved outcomes are unchanged.
