# Candidate behavioral follow-up evidence — 2cf0a99

This supplement records existing tests from the exact candidate capture for the prior review questions about CTAP `hmac-secret`/assertion signing and vault deletion. It adds technical evidence for reviewer assessment; it does not add reviewer dispositions or close any inventory row.

The companion `test-report-attribution-audit.json` scans every JUnit XML report in the candidate run. It reports 269 XML files, 304 suites, 1,937 cases, zero failures/errors, four skips, zero malformed reports, and zero repeated `(classname, name)` pairs within any report. The verifier recomputes these counts from the retained XML files.

## Candidate binding

- Candidate commit: `2cf0a99fd0a6cd834fa78d54af3f46afd49a9fce`
- Candidate tree: `e31e5db2b5642527429d2e9aa5380389d98a961f`
- Capture run: `d7160b74-d02b-4149-8a40-a119394ddae7`
- The reports below are retained under `candidate-run/<run-id>/reports/` and the packet checksum manifest covers them.
- The source files below match the exact candidate Git tree. Both the Git blob IDs and SHA-256 digests are recorded for independent verification.

## CTAP `hmac-secret` and signed assertion

The current implementation deliberately does not claim CTAP `hmac-secret` support. It omits the extension from GetInfo and returns no authenticator extension output because CTAP key agreement, salt authentication, and encrypted output are not implemented. Requests that include the unsupported extension still produce a normal assertion without extension data. The host tests validate the narrow fail-closed behavior and assertion signing path:

| Source | Candidate Git blob | Source SHA-256 | Exact-candidate report SHA-256 | Verified case |
| --- | --- | --- | --- | --- |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/ctap2/Ctap2Fido21FlagsTest.kt` | `f2cc882c0320c556ea1505c7e8207e34d0f46088` | `983060758ac4179f327f45f7f661bb2e92f4f0da7265c7d9f72a7f666c17c422` | `81caa6477615d11966ae514400966439f6e8fb046a4bc2865d316f54ee5787ba` | `t056b getInfoResponse advertises implemented FIDO2_1 extensions only()` — implemented extensions are advertised and `hmac-secret` is absent; 6 tests, 0 failures/errors/skips. |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/data/crypto/AssertionExtensionOutputProviderTest.kt` | `9fe49e2b6b56d7022f1a80c1fc4815d1f0711994` | `7cbe6779b458539c55c8fb8cb6599ac5b75efb9638f0429594bf7a6c7d0974e9` | `812fb3878e01e5be2ccf3ac65b25702d5c73d19a2dd00ae3c9e5a8d3669d711b` | `unsupported hmac-secret request produces no authenticator extension output()` — 2 tests, 0 failures/errors/skips. |
| `feature/fido2/src/androidHostTest/kotlin/com/chimali/fido2/domain/usecase/GetAssertionSignedAuthenticatorDataTest.kt` | `39f67590fb26083c462a403daaba878533e6ee7f` | `400c730f49e5843c2ecaffdd1901e91a71577869e088a79d96d7f9c8a73476b7` | `3a10adbfd6eb2adde807799f0e06e531cd7798c4c7b3e24a51bc92788249fa6c` | `unsupported hmac-secret request signs an assertion without extension output()` — 3 tests, 0 failures/errors/skips. The case checks a 37-byte authenticator data value with the extension flag clear, sign counter `7`, a valid ECDSA signature over authenticator data plus client-data hash, rejection after changing the signed input, and cleanup of test-owned arrays. |
| `feature/fido2/src/androidMain/kotlin/com/chimali/fido2/data/crypto/AssertionExtensionOutputProvider.kt` | `ebfa5961ebafd747834d039fcd9f8707ece60a96` | `657107fb3ad0b14099495d1e632d2a735e2900c4fad58840d03255cbb2caa2f0` | — | Production seam returns `null` until the complete CTAP protocol is implemented; its source comment states the omitted protocol steps. |

These host tests do not establish CTAP interoperability, authenticator behavior on a live client, Bluetooth HID ceremony behavior, or production R8/signing behavior. `hmac-secret` remains unsupported; no support claim is made.

## Synthetic vault deletion

The exact-candidate Android test `VaultPasskeyWiringTest.productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed in the candidate `shrunkDebug` connected report on API 35 ATD. It inserts a UUID-scoped synthetic password item through the production `VaultService`, confirms that the input title/payload/CRDT arrays are cleared after save, confirms the item is readable, deletes that exact item, verifies it is no longer returned, and verifies the corresponding aggregate state is a tombstone. Returned item/state buffers and the test input are cleared in cleanup.

- Source: `app/src/androidTest/kotlin/com/chimali/di/VaultPasskeyWiringTest.kt`
- Candidate Git blob: `62dfa8d6546c798a74a8885ad2197d58b0122ad4`
- Source SHA-256: `796f80f1cb49ecba98a0d4d1a24c5b3861e40892bb910837fa7601b023a8ed02`
- Exact-candidate report: `candidate-run/d7160b74-d02b-4149-8a40-a119394ddae7/reports/tests/app/build/outputs/androidTest-results/connected/shrunkDebug/TEST-dev35_aosp_atd_x86_64_Pixel_2(AVD) - 15.xml`
- Report SHA-256: `4ee9755ab9061a63e04f78779f6f8417816309ef6da13f78f5489928984f7cc6`
- Report suite: 24 cases, 0 failures, 0 errors, 4 unrelated skips; the named deletion case is present and neither failed, errored, nor skipped.

This is a synthetic repository behavior test on one API 35 ATD `shrunkDebug` run. It does not establish production signing/R8 behavior, secure deletion or zeroization of database pages/WAL, native/provider erasure, OS or backup copies, or physical media erasure. The report is not evidence of deletion for real user data.

## Reviewer action

Assess these results against the relevant candidate rows and the prior concerns. Record acceptance only within the limits above; leave unsupported runtime, heap, release, interoperability, and storage-erasure claims unresolved unless separate evidence supports them. The 348-row reviewer response template remains blank and T168 remains open.
