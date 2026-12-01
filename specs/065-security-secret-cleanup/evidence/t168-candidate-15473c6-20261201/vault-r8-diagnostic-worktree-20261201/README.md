# T168 Vault deletion release-derived diagnostic run (modified worktree)

- **Date:** 2026-12-01
- **Worktree HEAD:** `cc47ffebca82b082fb5a71511a72de6e22ce0c52`
- **Worktree tree at capture:** `f3c59769b4a0892d8715ebdda6964f403516b935` (working tree contained uncommitted changes)
- **Candidate relation:** Supplemental modified-worktree run only; not candidate-bound to `15473c6` and not a refreshed-candidate result.
- **Device:** Physical Xiaomi Mi A2, API 29, ADB serial `2ac6876`.
- **Build:** `diagnosticRelease`, non-debuggable and R8/resource-shrunk, isolated package `com.chimali.diagnosticrelease`, signed with the Android development/debug key. It is not production-signed.
- **Instrumentation seam:** `app/proguard-rules-diagnostic-vault.pro` retains the `VaultService`, `VaultRepositoryImpl`, `Outcome.Success`, and `VaultItem` API members needed by the external test APK. This diagnostic-only keep seam is absent from ordinary release; the run does not establish that ordinary production R8 retains this direct test API.

## Result

`VaultPasskeyWiringTest#productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection` passed **1/1** on the Mi A2/API 29. It checked that a unique synthetic item was absent before creation, present after `VaultService.saveItem`, then absent from `VaultService.getItems(null)` after `VaultService.deleteItem`. It also checked that save consumed and zeroed the submitted title, payload, and CRDT buffers, and that the resulting aggregate tombstone was marked deleted and cleared in `finally`. Items returned by each public-service read were cleared in the test.

The synthetic item uses only test marker text and byte arrays. It does not establish SQLCipher file/WAL/page-cache erasure, provider/native/heap erasure, live user-data deletion, automatic deletion outside the tested repository path, or production signing/R8 behavior.

## Cleanup

The test completed with the synthetic entry deleted. Gradle removed the isolated `com.chimali.diagnosticrelease` package after instrumentation; a package inventory found only the pre-existing `com.chimali.diagnosticrelease.t122probe` package, which was not touched. The package identity is separate from the user's normal `com.chimali` installation.

## Reproduction

```powershell
$env:ANDROID_SERIAL='2ac6876'
.\gradlew :app:connectedDiagnosticReleaseAndroidTest -PchimaliTestBuildType=diagnosticRelease '-Pandroid.testInstrumentationRunnerArguments.class=com.chimali.di.VaultPasskeyWiringTest#productionVaultRepositoryDeletesOnlySyntheticEntryFromEncryptedProjection'
```

## Digests

See `SHA256SUMS.txt` for the XML report and source/build inputs.
